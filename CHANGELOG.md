# Changelog

本项目使用语义化版本。Git tag 是发布版本的唯一版本号来源；迁移清单和历史证据保持快照语义。

## [1.2.0] - 2026-08-10

向后兼容升级：保留 Skill 名称、调用方式、既有 CLI 参数、状态枚举和历史 V2 报告，同时增加 V3 语义能力合同。

### Added

- 内部能力/模式、真实混淆组、核心价值机制和逐场景边界字段。
- `01` 的内部能力选择、`02` 的使用者—过程—效果核心机制和 `03` 的能力前沿边界校验。
- 可参数化报告可用性矩阵与 V3 语义反例回归。
- `docs/define-product-and-roadmap-audit-v3/` 修复样例及其 accepted 证据。
- 高信号 Codex/Claude 入口描述、跨客户端详细 README、可重复 ZIP、SHA-256 manifest、安全 dry-run installer 和发布版本校验器。
- 面向落地页的三平台安装说明：一行复制到 `~/.codex/skills/`、`~/.claude/skills/` 或 WorkBuddy，叠加可校验的 ZIP 安装器双路径；并标注 Codex 用户级目录在新版与官方文档间的差异。
- 独立 Codex/Claude fresh-context release run；Codex 审计流程已验收，Claude 宿主 blocker 原样保留且未晋级为发布成功。

### Changed

- `package_skill.py` 打包时静默跳过本地 `__pycache__`/`*.pyc`，测试后构建不再硬失败。
- `validate_report.py` 支持 `--report-contract-version auto|2|3`；V2 历史合同继续兼容，V3 新运行显式校验内部语义一致性。
- 外部 Skill、翻译、普通写作和后续工程阶段不得填充 `01` 的内部相似能力表，只能作为边界交接路线。
- “不能做”必须绑定具体 unsupported 场景边界，不能只用泛化的非触发任务满足合同。

## [1.1.0] - 2026-08-09

向后兼容升级：保留 `audit-installed-skill` 名称、Codex 调用方式、既有 CLI 参数、三份报告合同和状态枚举。

### Added

- Claude Code 项目入口复用 canonical `.agents/skills` 包，避免双份维护。
- 一条可重复的 Claude Code 合成 smoke 案例。
- `accepted` 证据合同、独立复核账本和验收字段检查。
- 针对声明迁移提交的不可变 SHA-256 快照验证器。

### Changed

- 原始进程退出成功不再直接标为 `live_pass`；先记录 `process_status=completed` 和 `live_conditional`。
- 超时归为有实际证据的 `blocked`；失败退出仍为 `failed`，两者都会让矩阵 runner 返回非零。
- full 校验可核对入口身份、来源、route、最高 attempt 和已验收产物。
- Claude 非交互矩阵保留权限门并禁止通用 runner 绕过全部权限。

### Compatibility

- `--evidence-contract legacy` 仍是默认值，保证已提交的历史快照可复核。
- 新审计应显式使用 `--evidence-contract accepted`。
