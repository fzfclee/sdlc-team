# Installation, Update, Rollback, And Uninstall

## Open Skills CLI

Install the repository's skills:

```bash
npx skills add fzfclee/sdlc-team
```

Use the CLI's normal update and removal commands for installations managed by that tool.

## Windows-First Codex Sync

Clone:

```powershell
git clone https://github.com/fzfclee/sdlc-team.git
cd sdlc-team
```

Preview:

```powershell
.\scripts\sync-sdlc-team.ps1 -DryRun
```

Install or update:

```powershell
.\scripts\sync-sdlc-team.ps1
```

Default destination:

```text
%USERPROFILE%\.codex\skills
```

The script:

- copies only the seven public skill folders;
- verifies source skill names before copying;
- skips identical installed skills;
- refuses to overwrite changed targets unless `-Force` is supplied;
- creates a timestamped backup before a forced overwrite;
- writes a source marker with version, repository, commit SHA, and installation time.

Force an update after reviewing differences:

```powershell
.\scripts\sync-sdlc-team.ps1 -Force
```

Use another destination:

```powershell
.\scripts\sync-sdlc-team.ps1 -DestinationRoot "D:\agent-skills"
```

## Rollback

Backups are stored under:

```text
<DestinationRoot>\.sdlc-team-backups\<timestamp>\
```

Restore by copying the desired skill folder from the selected backup over the installed skill after reviewing both paths.

## Uninstall

Preview:

```powershell
.\scripts\sync-sdlc-team.ps1 -Uninstall -DryRun
```

Uninstall only skills whose marker identifies this repository:

```powershell
.\scripts\sync-sdlc-team.ps1 -Uninstall
```

The script refuses to remove an unmarked or differently sourced skill.

## Manual Installation

Copy one or more directories from `skills/` into a supported skills directory. Keep each folder name identical to the `name` in its `SKILL.md`.

Common locations include:

- Codex user skills: `~/.codex/skills/`
- Codex project skills: `<project>/.agents/skills/`
- Claude Code user skills: `~/.claude/skills/`
- OpenCode user skills: `~/.config/opencode/skills/`

Check current tool documentation because discovery paths can change.
