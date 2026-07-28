# SDLC Team

**面向 AI 辅助软件交付的七个可执行 Skill。**

SDLC Team 把一个产品目标转化为可追踪的交付流程，由唯一的 Project Manager 统一协调 Product Owner、Architect、Developer、Tester 和 Operations。

## 30 秒开始

安装全部七个 Skill：

```bash
npx skills add fzfclee/sdlc-team
```

Windows 也可以克隆后同步：

```powershell
git clone https://github.com/fzfclee/sdlc-team.git
cd sdlc-team
.\scripts\sync-sdlc-team.ps1 -DryRun
.\scripts\sync-sdlc-team.ps1
```

示例提示：

```text
使用 sdlc-team 把这个产品目标转成 Stage-Gated 交付计划。
项目中只保留一个 Project Manager，选择最少必要角色，为每个 Gate 定义证据，
并且不要把未运行的检查写成通过。
```

## 核心治理

```text
Human owner
    ↕
Project Manager — 唯一项目接口和总协调者
    ├─ Product Owner
    ├─ Architect
    ├─ Developer
    ├─ Tester
    └─ Operations
```

- Product Owner 负责产品价值、范围、优先级和验收意图，不是第二个 PM。
- 下一阶段的 Owner 审核上一阶段。
- 任何角色都不能自我批准。
- Gate 结论只有 `PASS`、`PASS WITH CONDITIONS`、`REWORK`、`BLOCKED`。
- 未执行的测试、部署或验证不能记为通过。
- 实现一项流程改进，不代表已经证明它有效。

## 七个 Skill

| Skill | 主要用途 |
|---|---|
| [`sdlc-team`](skills/sdlc-team/SKILL.md) | 全生命周期编排 |
| [`sdlc-project-manager`](skills/sdlc-project-manager/SKILL.md) | Sprint、依赖、风险、Gate 和决策整合 |
| [`sdlc-product-owner`](skills/sdlc-product-owner/SKILL.md) | 用户问题、产品价值、范围和验收证据 |
| [`sdlc-architect`](skills/sdlc-architect/SKILL.md) | 架构、接口、数据、NFR 和技术风险 |
| [`sdlc-developer`](skills/sdlc-developer/SKILL.md) | 最小安全实现、测试和偏差记录 |
| [`sdlc-tester`](skills/sdlc-tester/SKILL.md) | 独立验证、缺陷证据和就绪建议 |
| [`sdlc-operations`](skills/sdlc-operations/SKILL.md) | 环境、部署、回滚、可观测性和运行准备 |

## 质量标准

每个 Skill 都包含：

1. `Required Inputs`
2. `When Not To Use`
3. `Step-by-Step Execution`
4. `Output Template`
5. `Quality Gate`

仓库同时提供八个 YAML 合同、十四个代表性评测提示、五个固定端到端示例、确定性验证脚本和 GitHub Actions。

运行：

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

## 知识产权

本仓库原创的 Skill 文本、合同、示例、评测材料和验证代码采用 Apache License 2.0。

SDLC Team 属于更广泛的 O2V Framework 知识生态。O2V Framework 及其原创方法论表达是李智的独立作品，不包含在本仓库的 Apache-2.0 授权中。本仓库不提供 O2V 官网链接。
