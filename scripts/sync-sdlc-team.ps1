[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$DestinationRoot = (Join-Path ([Environment]::GetFolderPath('UserProfile')) '.codex\skills'),
    [switch]$DryRun,
    [switch]$Force,
    [switch]$Uninstall
)

$ErrorActionPreference = 'Stop'

$Repository = 'fzfclee/sdlc-team'
$Version = 'v0.6.0'
$SkillNames = @(
    'sdlc-team',
    'sdlc-project-manager',
    'sdlc-product-owner',
    'sdlc-architect',
    'sdlc-developer',
    'sdlc-tester',
    'sdlc-operations'
)

$ScriptDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepositoryRoot = [System.IO.Path]::GetFullPath((Join-Path $ScriptDirectory '..'))
$SourceSkillsRoot = Join-Path $RepositoryRoot 'skills'
$ResolvedDestinationRoot = [System.IO.Path]::GetFullPath($DestinationRoot)
$DestinationPrefix = $ResolvedDestinationRoot.TrimEnd('\') + '\'
$Timestamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$BackupRoot = Join-Path $ResolvedDestinationRoot ".sdlc-team-backups\$Timestamp"

function Assert-PathInsideDestination {
    param([Parameter(Mandatory)][string]$Path)

    $resolved = [System.IO.Path]::GetFullPath($Path)
    if (-not $resolved.StartsWith($DestinationPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Refusing operation outside destination root: $resolved"
    }
    return $resolved
}

function Get-DirectoryFingerprint {
    param(
        [Parameter(Mandatory)][string]$Path,
        [switch]$IgnoreMarker
    )

    if (-not (Test-Path -LiteralPath $Path -PathType Container)) {
        return $null
    }

    $lines = Get-ChildItem -LiteralPath $Path -Recurse -File |
        Where-Object { -not ($IgnoreMarker -and $_.Name -eq '.sdlc-team-source.json') } |
        Sort-Object FullName |
        ForEach-Object {
            $relative = $_.FullName.Substring($Path.TrimEnd('\').Length + 1).Replace('\', '/')
            $hash = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
            "$relative`t$hash"
        }

    $joined = [string]::Join("`n", $lines)
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($joined)
    $stream = [System.IO.MemoryStream]::new($bytes)
    try {
        return (Get-FileHash -InputStream $stream -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    finally {
        $stream.Dispose()
    }
}

function Get-SourceCommit {
    $git = Get-Command git -ErrorAction SilentlyContinue
    if (-not $git) {
        return 'unknown'
    }

    try {
        $commit = & git -C $RepositoryRoot rev-parse --verify HEAD 2>$null
    }
    catch {
        return 'unknown'
    }
    if ($LASTEXITCODE -ne 0 -or -not $commit) {
        return 'unknown'
    }
    return $commit.Trim()
}

function Read-SourceMarker {
    param([Parameter(Mandatory)][string]$TargetPath)

    $markerPath = Join-Path $TargetPath '.sdlc-team-source.json'
    if (-not (Test-Path -LiteralPath $markerPath -PathType Leaf)) {
        return $null
    }
    return Get-Content -LiteralPath $markerPath -Raw -Encoding UTF8 | ConvertFrom-Json
}

function Write-SourceMarker {
    param(
        [Parameter(Mandatory)][string]$TargetPath,
        [Parameter(Mandatory)][string]$SkillName,
        [Parameter(Mandatory)][string]$SourceFingerprint
    )

    $marker = [ordered]@{
        repository = $Repository
        version = $Version
        commit = Get-SourceCommit
        skill = $SkillName
        source_fingerprint = $SourceFingerprint
        installed_at = (Get-Date).ToUniversalTime().ToString('o')
    }
    $json = $marker | ConvertTo-Json
    $encoding = [System.Text.UTF8Encoding]::new($false)
    [System.IO.File]::WriteAllText((Join-Path $TargetPath '.sdlc-team-source.json'), "$json`r`n", $encoding)
}

if (-not (Test-Path -LiteralPath $SourceSkillsRoot -PathType Container)) {
    throw "Source skills directory not found: $SourceSkillsRoot"
}

if (-not $DryRun -and -not (Test-Path -LiteralPath $ResolvedDestinationRoot)) {
    New-Item -ItemType Directory -Path $ResolvedDestinationRoot -Force | Out-Null
}

foreach ($skillName in $SkillNames) {
    $sourcePath = Join-Path $SourceSkillsRoot $skillName
    $skillFile = Join-Path $sourcePath 'SKILL.md'
    if (-not (Test-Path -LiteralPath $skillFile -PathType Leaf)) {
        throw "Required source skill is missing: $skillFile"
    }

    $declaredName = Select-String -LiteralPath $skillFile -Pattern '^name:\s*(.+?)\s*$' |
        Select-Object -First 1 |
        ForEach-Object { $_.Matches[0].Groups[1].Value.Trim() }
    if ($declaredName -ne $skillName) {
        throw "Skill name mismatch in $skillFile. Expected '$skillName', found '$declaredName'."
    }

    $targetPath = Assert-PathInsideDestination (Join-Path $ResolvedDestinationRoot $skillName)

    if ($Uninstall) {
        if (-not (Test-Path -LiteralPath $targetPath -PathType Container)) {
            Write-Output "SKIP absent: $skillName"
            continue
        }

        $marker = Read-SourceMarker -TargetPath $targetPath
        if (-not $marker -or $marker.repository -ne $Repository) {
            throw "Refusing to uninstall unmarked or differently sourced skill: $targetPath"
        }

        if ($DryRun) {
            Write-Output "DRY-RUN uninstall: $targetPath"
        }
        elseif ($PSCmdlet.ShouldProcess($targetPath, 'Uninstall SDLC Team skill')) {
            Remove-Item -LiteralPath $targetPath -Recurse -Force
            Write-Output "UNINSTALLED: $skillName"
        }
        continue
    }

    $sourceFingerprint = Get-DirectoryFingerprint -Path $sourcePath
    $targetFingerprint = Get-DirectoryFingerprint -Path $targetPath -IgnoreMarker

    if ($targetFingerprint -and $targetFingerprint -eq $sourceFingerprint) {
        Write-Output "UNCHANGED: $skillName"
        continue
    }

    if ($targetFingerprint -and -not $Force) {
        throw "Target differs: $targetPath. Review it, then rerun with -Force to back up and replace it."
    }

    if ($DryRun) {
        $action = if ($targetFingerprint) { 'replace with backup' } else { 'install' }
        Write-Output "DRY-RUN $action`: $skillName -> $targetPath"
        continue
    }

    if ($targetFingerprint) {
        $backupPath = Join-Path $BackupRoot $skillName
        Assert-PathInsideDestination $backupPath | Out-Null
        New-Item -ItemType Directory -Path (Split-Path -Parent $backupPath) -Force | Out-Null
        Copy-Item -LiteralPath $targetPath -Destination $backupPath -Recurse -Force
        Remove-Item -LiteralPath $targetPath -Recurse -Force
        Write-Output "BACKUP: $targetPath -> $backupPath"
    }

    Copy-Item -LiteralPath $sourcePath -Destination $targetPath -Recurse
    Write-SourceMarker -TargetPath $targetPath -SkillName $skillName -SourceFingerprint $sourceFingerprint
    Write-Output "INSTALLED: $skillName -> $targetPath"
}

if ($Uninstall) {
    Write-Output 'SDLC Team uninstall completed.'
}
else {
    Write-Output "SDLC Team $Version synchronization completed."
}
