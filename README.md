# audit-installed-skill

这是 `$audit-installed-skill` 的独立维护项目，也是该 Skill 唯一的活跃来源。它用于只读审计标准 Skill、项目级 Skill、非标准专家包和 Skill 合集，交付使用手册、工作原理、能力边界、用户用例及分层运行证据。

## 项目结构

- `.agents/skills/audit-installed-skill/`：Codex 可发现的正式 Skill 包；包含入口、界面元数据、渐进加载参考、运行脚本和内置单元测试。
- `.claude/skills/audit-installed-skill`：Claude Code 项目入口；符号链接到同一 canonical Skill，不复制实现。
- `tests/`：项目级包合同、集成门和 AI Berkshire 证据判定测试。
- `evals/audit-installed-skill/`：100 条路由矩阵、24 条报告可用性矩阵、隔离运行夹具及最新已验收证据。
- `docs/ai-berkshire-audit/`：历史案例报告；它证明 2026-08-07 的那次运行结论，不代表当前重新执行。
- `migration/`：迁移范围、源文件 SHA-256 和源项目退役记录。

## 最短使用方式

在本目录打开新的 Codex 任务，然后输入：

```text
$audit-installed-skill 请审计一个明确的本地 Skill 绝对路径，先给 30 秒决策表，再输出使用手册、工作原理、边界与用例；只读执行，并把 mentioned / declared / available / executed 分开。
```

本次在 Claude Code 2.1.226 中验证了同一项目 Skill 的发现与直接调用：

```text
/audit-installed-skill 请只读审计 /absolute/path/to/target-skill，并把进程、语义和产物验收证据分开。
```

其他兼容 Agent Skills 开放规范的客户端可直接指向 `.agents/skills/audit-installed-skill/`。仓库内只维护这一份 canonical 包；若目标客户端使用自己的发现目录，优先建立到该目录的项目级链接，而不是复制后分叉维护。

默认不读取秘密、不跟随越界符号链接、不执行未知代码，也不把静态结构校验写成运行成功。

## 环境与验证

当前迁移基线为 Python 3.9 和 PyYAML 6.0.2：

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m unittest discover -s .agents/skills/audit-installed-skill/tests -p 'test_*.py' -v
python3 -m unittest tests.test_audit_installed_skill_package tests.test_audit_installed_skill_integration tests.test_ai_berkshire_evidence_assessment -v
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" .agents/skills/audit-installed-skill
python3 .agents/skills/audit-installed-skill/scripts/inspect_skill.py .agents/skills/audit-installed-skill --format json
python3 migration/verify_snapshot.py
```

AI Berkshire 的 full 证据门依赖本机仍存在 `/Users/helloban/Documents/AI native/AI投研-ai-berkshire/ai-berkshire`。目标不存在时只能记录外部依赖缺失，不能把结构验证升级成 `live_external`。

## 评测与证据

受控运行使用固定命令模板；用例文件不能携带任意 shell 命令：

```bash
python3 .agents/skills/audit-installed-skill/scripts/build_eval_matrices.py \
  --target /absolute/path/to/target-skill \
  --audit-skill-root .agents/skills/audit-installed-skill \
  --self-cases evals/audit-installed-skill/cases.csv \
  --self-output evals/audit-installed-skill/self-live-cases.csv \
  --target-output /tmp/target-cases.csv \
  --self-fixture /tmp/audit-installed-skill-fixture
```

原始运行的成功退出只记为 `process_status=completed / status=live_conditional`；矩阵中存在失败或超时阻塞时 runner 返回非零。用独立复核账本与 `assess_live_results.py --adjudications <review.jsonl>` 合并验收，再以 `validate_report.py ... --evidence-contract accepted` 做最终一致性门。

Claude 非交互运行保留权限门且不自动授权 Bash；若本机策略拒绝检查器，应记录为 `blocked`。需要脚本执行时，在交互会话逐项批准，或使用另行配置的受控沙箱；通用运行器不会提供绕过全部权限的开关。

将运行工作区和新结果写入 `evals/audit-installed-skill/runs/<run-id>/`；该目录默认被 Git 忽略。只有经过判定、仍可复核且明确加入 `.gitignore` 例外的运行证据才进入版本库。当前保留：

- `self-final-v4-20260808`：100 条 self 路由的最新接受证据。
- `report-usability-v2-20260808`：24 条报告可用性证据。
- `ai-berkshire-final-v2-20260807`：AI Berkshire 61 个入口的历史接受证据。
- `migration-smoke-20260808`：迁移后在新项目根目录完成的 fresh-context 验证。

## 升级流程

1. 只在本项目修改正式 Skill；不得从旧 `user-experience-architect` 项目复制回旧版本。
2. 保持 `name: audit-installed-skill`、`$audit-installed-skill` 调用方式、CLI 参数和证据枚举兼容；若必须破坏兼容性，先单独设计迁移方案。
3. 修改入口、参考或脚本后，同步更新直接测试和运行夹具；敏感 `.env` 只允许由受控脚本在隔离工作区临时生成，绝不提交。
4. 运行全部自动测试和结构校验，再执行至少一个 Codex 与一个 Claude Code fresh-context 用例；退出码为 0 仍需检查产物和语义判定。
5. 新证据必须使用新 `run_id` 追加，保留失败尝试，明确区分历史证据、结构证明、本地运行和真实外部运行。
6. 提交前检查 diff、敏感信息、迁移清单和工作树状态；不要提交缓存、临时工作区或未判定的运行记录。

## 版本管理

- 使用语义化 Git tag；本次兼容升级为 `v1.1.0`。
- 每次发布先更新 `CHANGELOG.md`，再跑完整门禁、创建提交和 annotated tag；不自动推送远端。
- `migration/manifest.json` 与 `migration/source-sha256.txt` 是 2026-08-08 迁移快照，不随 Skill 日常升级重写；`migration/verify_snapshot.py` 针对清单声明的提交验证它们。

## 设计依据

入口保持短小、渐进加载参考，并覆盖直接、间接、缺失信息和负向触发测试。项目同时遵循 [OpenAI Build skills](https://developers.openai.com/plugins/build/skills)、[Claude Code Skills](https://code.claude.com/docs/en/skills)、[Anthropic Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) 与 [Agent Skills specification](https://agentskills.io/specification)。附件中的表达技巧只在不冲突时采用；项目专属 IO 约束和互相矛盾的图表偏好没有被机械照搬。
