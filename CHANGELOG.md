# Changelog

本项目使用语义化版本。Git tag 是发布版本的唯一版本号来源；迁移清单和历史证据保持快照语义。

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
