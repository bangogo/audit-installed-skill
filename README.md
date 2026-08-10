# audit-installed-skill

`audit-installed-skill` 是一个只读的 Agent Skill 审计器：它把一个已安装、项目级或本地 Skill（包括 `SKILL.md`、Skill 合集和非标准专家包）还原成可选择、可调用、可验收的能力说明。最终交付不是“目录扫描结果”，而是让使用者知道这项能力帮谁解决什么问题、什么时候该用、看见什么结果，以及哪些结论仍然不能声称。

当前候选版本：`v1.2.0`（正式版本以 Git annotated tag 为权威；双客户端 fresh-context 门未全部通过前不会宣称已发布）。本版本在保留 V1.1.0 的名称、入口、CLI 参数、状态/证据枚举和 V2 兼容性的基础上，加入 V3 内部能力、核心工作原理和逐场景边界合同。

## 适用场景

适合以下问题：

- “这个已经安装的 Skill 到底解决什么业务问题，应该交给谁使用？”
- “一个专家包是一个 Agent 还是一个 Agent 加多个内部模块？”
- “两个看起来相似的模式如何选，输入状态、代价和停止条件有什么不同？”
- “它真的执行过了吗？报告、语义判断和用户效果分别有多强的证据？”
- “这个 Skill 能否迁移到项目、Claude Code、WorkBuddy 或其他 Agent Skills 客户端？”

不适合普通软件使用手册、一般代码修复、翻译、普通写作、内容创作，或用户没有给出明确 Skill 目标的任务。遇到多个候选时会先列出候选并询问，不会擅自选择一个目录。

## 30 秒开始

在目标项目根目录启动一个新上下文，明确给出唯一目标路径：

```text
$audit-installed-skill 只读审计 /absolute/path/to/target-skill。
先给不超过八行的 30 秒决策表，再输出 01-使用手册、02-工作原理、03-边界与用例。
请区分 mentioned / declared / available / executed，并说明本次运行、产物验收和证据上限。
```

Claude Code 使用同一目标：

```text
/audit-installed-skill 只读审计 /absolute/path/to/target-skill，生成三份报告并分开说明进程、语义、产物和证据上限。
```

如果客户端不支持 `$` 或 `/` 形式的入口，直接把 `.agents/skills/audit-installed-skill/` 作为标准 Agent Skill 目录安装，并让客户端读取其中的 `SKILL.md`。

## 交付能力与处理流程

审计按七道门顺序推进，上一门证据不足时会降级、暂停或交接：

1. **目标定位**：确认唯一名称或绝对路径，识别标准 Skill、合集、非标准专家包和缺失 `SKILL.md` 的不完整包。
2. **静态盘点**：安全读取 `SKILL.md`、入口元数据、references、scripts 和测试，冻结 `logical_capabilities` 与 `entrypoints`。
3. **受众与任务重建**：从使用者问题出发，把每项能力写成目标、场景、输入、过程、产物和验收。
4. **能力分析**：生成 V3 `capability-contracts.jsonl`，分开逻辑能力、内部能力/模式、真实混淆组、支持机制和外部交接路线。
5. **边界与测试**：为每项内部能力记录 `supported / conditional / unsupported` 场景、条件、证据、停止条件和合法交接。
6. **分层报告**：交付三份中文报告；`01` 解决内部选择，`02` 解释使用者—过程—效果的核心机制，`03` 保存边界、测试和证据。
7. **验收与校验**：原始进程由受控 runner 记录，语义和产物由独立复核账本验收，最后用确定性 validator 检查合同一致性。

核心价值转换链是：

```text
目标 Skill → 可读证据 → 内部能力选择 → 输入/过程/效果机制 → 场景边界 → 可验收产物
```

## 证据分层

报告会严格区分以下声明：

| 层级 | 可以说什么 |
|---|---|
| `mentioned` | 文本提到了某模型、工具、服务或入口 |
| `declared` | 指令或元数据要求它 |
| `available` | 当前环境暴露且被授权 |
| `executed` | 本次审计实际调用并观察到结果 |

执行深度使用 `static / smoke / e2e`，证据等级使用 `static / structural / local_runtime / live_external / production / real_user`。退出码为 0、Skill 被发现、或结构校验通过，都不能单独晋级为产品成功；`live_pass` 必须同时具备实际调用、独立语义复核和已验收产物。

## 目录与文件职责

| 路径 | 关键作用 |
|---|---|
| `.agents/skills/audit-installed-skill/SKILL.md` | 唯一运行入口、七道门、输出合同和安全边界 |
| `.agents/skills/audit-installed-skill/agents/openai.yaml` | Codex UI 展示、默认提示词和隐式触发策略 |
| `.agents/skills/audit-installed-skill/references/inspection-workflow.md` | 只读盘点、路径和符号链接安全流程 |
| `.agents/skills/audit-installed-skill/references/audience-language.md` | 从用户目标、效果和验收重建业务语言 |
| `.agents/skills/audit-installed-skill/references/analysis-method.md` | MECE 能力拆解、内部模式选择和二维矩阵规则 |
| `.agents/skills/audit-installed-skill/references/report-contracts.md` | 三份报告字段、单一归属和 V2/V3 合同 |
| `.agents/skills/audit-installed-skill/references/capability-boundaries.md` | 能力前沿、条件路线、拒绝和交接边界 |
| `.agents/skills/audit-installed-skill/references/user-test-method.md` | 用户用例、语义验收和证据上限 |
| `.agents/skills/audit-installed-skill/references/evidence-acceptance.md` | 原始运行、独立复核、accepted evidence 和阻塞规则 |
| `.agents/skills/audit-installed-skill/scripts/inspect_skill.py` | 安全静态盘点和入口/文件清单 |
| `.agents/skills/audit-installed-skill/scripts/run_audit_matrix.py` | 固定 Codex/Claude 模板的受控运行器 |
| `.agents/skills/audit-installed-skill/scripts/assess_live_results.py` | 进程结果筛选与独立复核账本合并 |
| `.agents/skills/audit-installed-skill/scripts/validate_report.py` | V2/V3 报告、能力合同、边界和证据一致性校验 |
| `scripts/package_skill.py` | 生成无符号链接、可重复的跨客户端 ZIP |
| `scripts/install_skill.py` | 默认 dry-run、显式 `--apply` 的安全安装适配器 |
| `scripts/verify_release.py` | 检查 CHANGELOG、manifest、Git tag 和发布工作树 |
| `docs/` | 可读审计报告；不属于运行时 Skill 目录 |
| `evals/` | 用例、夹具和已判定运行证据；未判定 run 默认忽略 |
| `migration/` | 不随日常版本改写的历史迁移快照 |

## 安装矩阵

发布包位于 `dist/audit-installed-skill-v1.2.0.zip`，旁边有 SHA-256 和 manifest。安装器默认只打印计划，只有显式 `--apply` 才写入。

| 客户端 | 推荐路径 | 方式 |
|---|---|---|
| Codex | `<project>/.agents/skills/audit-installed-skill` 或用户级 `.agents/skills` | 解压复制，重启/新建上下文后使用 `$audit-installed-skill` |
| Claude Code | canonical `.agents/skills`；`.claude/skills/audit-installed-skill` 仅为相对链接 | 使用 `/audit-installed-skill`；不要复制第二份实现 |
| WorkBuddy | 项目支持的 `.agents/skills` 目录 | 以 `SKILL.md` 为核心；若忽略 `agents/openai.yaml`，仍可标准目录发现 |
| 其他 Agent Skills | 客户端的标准 Skill 目录 | 保留相同目录和相对 references；不依赖厂商插件 |

示例：

```bash
python3 scripts/install_skill.py \
  --package dist/audit-installed-skill-v1.2.0.zip \
  --client codex --destination /absolute/path/to/project

python3 scripts/install_skill.py \
  --package dist/audit-installed-skill-v1.2.0.zip \
  --client claude --destination /absolute/path/to/project --apply
```

安装前可只做检查：

```bash
python3 scripts/install_skill.py --package dist/audit-installed-skill-v1.2.0.zip \
  --client workbuddy --destination /absolute/path/to/project
```

从解压后的 ZIP 外层目录执行时，安装器文件名是 `install_skill.py`（不带 `scripts/` 前缀）；两种方式使用同一安全逻辑。

安装器会拒绝相对或越界目标、路径穿越、ZIP 符号链接、已有非 Skill 文件和未明确授权的覆盖。

## 版本、兼容性与升级

- Git annotated tag 是版本唯一权威；`CHANGELOG.md` 和 ZIP manifest 必须与 tag 同为 `1.2.0`。
- V1.2.0 保留 `audit-installed-skill`、`$audit-installed-skill`、`/audit-installed-skill`、既有 CLI 参数、`route/status/evidence` 枚举和 V2 报告。
- `validate_report.py --report-contract-version auto|2|3` 自动或显式选择合同；V2 缺少 V3 字段时按历史规则验证，V2/V3 混用失败。
- `migration/manifest.json` 与 `migration/source-sha256.txt` 是固定迁移快照，不因日常升级重写。
- 升级顺序：安装新包 → 校验 SHA/manifest → 新建上下文确认发现 → 再删除旧副本。Claude 只维护 canonical 目录和一个链接。

## 校验、恢复与排障

开发者门禁：

```bash
python3 -m unittest discover -s .agents/skills/audit-installed-skill/tests -p 'test_*.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 /Users/helloban/.codex/skills/.system/skill-creator/scripts/quick_validate.py .agents/skills/audit-installed-skill
python3 .agents/skills/audit-installed-skill/scripts/inspect_skill.py .agents/skills/audit-installed-skill --format json
python3 migration/verify_snapshot.py
python3 scripts/verify_release.py --version 1.2.0 \
  --manifest dist/audit-installed-skill-v1.2.0.manifest.json
```

报告校验示例：

```bash
python3 .agents/skills/audit-installed-skill/scripts/validate_report.py package \
  docs/define-product-and-roadmap-audit-v3 \
  --target /absolute/path/to/target-skill --coverage full \
  --evidence /absolute/path/to/accepted.jsonl \
  --contracts /absolute/path/to/capability-contracts.jsonl \
  --evidence-contract accepted --report-contract-version 3 --json
```

常见 blocker：目标不是唯一 Skill、越界符号链接、敏感文件、缺少必要证据、Claude 权限门拒绝 Bash、旧客户端不识别 metadata、或安装目标已有文件。修复后必须新建 attempt/run 重新验收；不要把静态发现或历史结果改写成当前运行成功。失败的运行记录保留在被忽略的 run workspace，只有独立复核后才允许加入版本库。

## 能做与不能做

能做：解释用途和受众、冻结逻辑/内部能力、生成使用手册和机制说明、逐场景给出 supported/conditional/unsupported、记录执行轨迹和证据上限、验证 V2/V3 合同、打包并适配标准 Skill 目录。

不能做：不读取或展示秘密，不执行未知目标代码，不越界跟随链接，不把退出码当成用户效果，不虚构工程工期、用户原话、因果指标、真实可用性或生产证明，不未经授权发送/部署/删除，也不替代像素级设计、真实用户研究和独立工程可行性评估。需要这些结果时，报告会明确停止并给出合法交接路线。

## 测试与证据上限

发布前同时验收 Skill 内部测试、项目测试、quick validation、严格 inspector、V2/V3 报告、迁移快照、可重复 ZIP、安装 smoke，以及 Codex 和 Claude fresh-context `live_pass`。这些证据证明的是本次目标、样本、主机和产物；它们不能单独证明所有项目、所有用户或生产环境中的真实效果。

## 贡献与发布

只修改本仓库的 canonical Skill；不要从已退役项目复制实现。行为变化必须同时更新 references、测试和 CHANGELOG。发布流程是：通过全部门禁 → 创建提交 → 创建 annotated tag → 从 tag 生成 ZIP/SHA/manifest → 用 `scripts/verify_release.py --require-tag --require-clean` 和解压包回归。`--require-clean` 检查 tracked worktree；被明确保留且默认忽略的运行证据仍会列在 `untracked_paths`。默认不推送远端。

README 的信息组织借鉴了 Agent Skills 社区常见的“定位—安装—验证—兼容性—更新”路径：
[OpenAI skills](https://github.com/openai/skills/blob/main/README.md)、[Anthropic skills](https://github.com/anthropics/skills)、[Hugging Face skills](https://github.com/huggingface/skills)、[Claude Skills](https://github.com/alirezarezvani/claude-skills/blob/main/README.md)。这里只借鉴信息架构，不复制其内容。
