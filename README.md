# audit-installed-skill

> 把一个已经装在本地或项目里的 Skill，还原成“谁该用、什么时候用、能得到什么、哪些结论不能信”的可验收能力说明。

装了却看不懂的 Skill，就是用不好的 Skill。`audit-installed-skill` 只读审计一个明确的 Skill 目标（`SKILL.md`、Skill 合集或非标准专家包），交付的不是一份目录扫描结果，而是让你“能选、能调、能验收”的能力说明书。

当前版本：**v1.2.0**（Git annotated tag 为权威）。

## 它解决什么问题

如果你遇到过下面任意一条，这个技能就是为你做的：

- 装了一堆 Skill / 专家包，却说不清某一个**到底能干什么、该交给谁用**。
- 一个 Skill 的文档说自己“支持 X、Y、Z”，但你**分不清哪些只是文字提到、哪些真的能跑**。
- 看着两个相似的模式，**不知道该选哪个**，代价和停止条件是什么。
- 想把一个 Skill 从 Codex 搬到 Claude Code / WorkBuddy，**不知道兼容性**。

它最终回答的是：“这项能力帮谁解决什么问题、什么时候该用、看见什么结果，以及哪些结论仍然不能声称。”

## 30 秒安装

克隆后复制到对应客户端目录，重启或新建上下文即可用：

```bash
git clone https://github.com/bangogo/audit-installed-skill
cd audit-installed-skill

# Codex（新版优先 ~/.codex/skills/）
cp -R .agents/skills/audit-installed-skill ~/.codex/skills/

# Claude Code（个人级；支持符号链接，无需复制第二份）
cp -R .agents/skills/audit-installed-skill ~/.claude/skills/

# WorkBuddy：放进其 Skill 目录，或通过应用内 Marketplace 安装
```

| 客户端 | 调用方式 |
|---|---|
| Codex | `$audit-installed-skill` |
| Claude Code | `/audit-installed-skill` |
| WorkBuddy / 其他 Agent Skills | 以 `SKILL.md` 为核心的标准目录发现 |

> **Codex 用户级目录说明**：新版 Codex 常用 `~/.codex/skills/`（OpenAI 系统技能也在此），官方文档另有 `~/.agents/skills/` 路径；二者任一可用。项目级统一是 `.agents/skills/`。
> **想要可校验、可回滚的安全安装？** 用发布包 + 安装器（默认只打印计划，显式 `--apply` 才写入），见下文[安全安装](#安全安装可选)。

## 30 秒上手

在目标项目根目录开一个**新上下文**，给出**唯一**目标路径：

```text
$audit-installed-skill 只读审计 /absolute/path/to/target-skill。
先给不超过八行的 30 秒决策表，再输出 01-使用手册、02-工作原理、03-边界与用例。
请区分 mentioned / declared / available / executed。
```

Claude Code 把 `$` 换成 `/` 即可：`/audit-installed-skill 只读审计 /absolute/path/to/target-skill …`。

你会依次得到：

1. **30 秒决策表**（不超过八行）：这是什么、适合谁、解决什么、怎么开始、本次验证到什么程度。
2. **`01-使用手册`**：每项能力写给谁、什么场景、输入、过程、产物、验收、代价与替代路线。
3. **`02-工作原理`**：使用者—过程—效果的核心机制，配 3–6 步价值转换链。
4. **`03-边界与用例`**：逐能力 `supported / conditional / unsupported`，条件、证据、停止条件与合法交接。

## 你会得到什么

| 交付物 | 解决的问题 |
|---|---|
| 30 秒决策表 | 快速判断“这个 Skill 值不值得用、谁来用” |
| `01-使用手册` | 内部能力怎么选、相似模式怎么区分 |
| `02-工作原理` | 每项能力的本质机制与可见效果 |
| `03-边界与用例` | 能做什么、不能做什么、条件与交接路线 |
| `capability-contracts.jsonl` | V3 机器合同：逻辑能力 / 内部模式 / 真实混淆组 / 逐场景边界 |

审计按七道门顺序推进，上一门证据不足时会降级、暂停或交接：

```text
目标定位 → 静态盘点 → 受众与任务重建 → 能力分析(V3合同) → 边界与测试 → 分层报告 → 验收与校验
```

## 为什么可信

这个审计器对自己的结论同样较真。它把每一条能力声明按证据分层，**绝不在证据不足时往上抬**：

| 层级 | 允许的结论 |
|---|---|
| `mentioned` | 文本提到了某个模型 / 工具 / 入口 |
| `declared` | 指令或元数据要求它 |
| `available` | 当前环境暴露且已授权 |
| `executed` | 本次审计实际调用并观察到结果 |

并且默认**只读**：遇到 `.env`、凭证、Cookie、token、私钥或个人数据，只记录已跳过，不打开、不摘录、不展示；不越界跟随符号链接；不执行未知代码、安装器、hook 或二进制；**退出码为 0 ≠ 产品成功**——`live_pass` 必须同时具备实际调用、独立语义复核和已验收产物。它不虚构工程工期、用户原话、因果指标、真实可用性或生产证明；需要这些时会明确停止并给出合法交接路线。

## 适用 / 不适用

**适合**：审计一个明确的本地 / 项目级 Skill、`SKILL.md`、Skill 合集或非标准专家包；判断用途、内部能力、相似模式、边界、证据、版本与跨客户端兼容性。

**不适合**：普通软件使用手册、一般代码修复、翻译、普通写作、内容创作，或没有明确 Skill 目标的任务。遇到多个候选会先列出并询问，绝不擅自选一个目录。

## 版本与兼容

- **v1.2.0**，向后兼容：保留 `audit-installed-skill` 名称、`$` / `/` 调用、既有 CLI 参数、`route/status/evidence` 枚举与历史 V2 报告；新增 V3 内部能力 / 边界合同。
- `validate_report.py --report-contract-version auto|2|3` 自动或显式选择合同；V2 缺 V3 字段时按历史规则验证，V2 / V3 混用会失败。
- 升级顺序：装新包 → 校验 SHA / manifest → 新建上下文确认发现 → 再删旧副本。Claude Code 只维护 canonical `.agents/skills/` 目录 + 一个 `.claude/skills/` 链接。

## 安全安装（可选）

从 [GitHub Release](https://github.com/bangogo/audit-installed-skill/releases) 下载 `audit-installed-skill-v1.2.0.zip`、`.sha256`、`.manifest.json`，在解压后的外层目录执行：

```bash
# 1. 先校验完整性
shasum -a 256 audit-installed-skill-v1.2.0.zip      # 与同目录 .sha256 比对

# 2. 先看计划，确认后再加 --apply（--client 可选 codex | claude | workbuddy | generic）
python3 install_skill.py --package audit-installed-skill-v1.2.0.zip \
  --client codex --destination /absolute/path/to/project
python3 install_skill.py --package audit-installed-skill-v1.2.0.zip \
  --client claude --destination /absolute/path/to/project --apply
```

安装器统一把 Skill 装到项目的 `.agents/skills/audit-installed-skill`；Claude 额外建立 `.claude/skills/audit-installed-skill` → `.agents/skills/audit-installed-skill` 的相对链接。它会拒绝相对 / 越界目标、路径穿越、ZIP 符号链接、已有非 Skill 文件和未授权覆盖。

## 目录速览

| 路径 | 关键作用 |
|---|---|
| `.agents/skills/audit-installed-skill/SKILL.md` | 唯一运行入口、七道门、输出合同、安全边界 |
| `…/references/*.md` | 检查流程、业务语言、分析方法、报告合同、能力边界、用户测试、证据验收 |
| `…/scripts/*.py` | inspect / run matrix / assess / validate / build matrices |
| `scripts/{package_skill,install_skill,verify_release}.py` | 打包 / 安全安装 / 发布校验 |
| `agents/openai.yaml` | Codex UI 展示、默认提示词与隐式触发策略 |
| `docs/` | 可读审计报告样例（非运行时） |
| `evals/` | 用例与已判定证据；未判定 run 默认忽略 |

## 进阶（开发者）

### 开发者门禁

```bash
python3 -m unittest discover -s .agents/skills/audit-installed-skill/tests -p 'test_*.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 .agents/skills/audit-installed-skill/scripts/inspect_skill.py .agents/skills/audit-installed-skill --format json
python3 scripts/verify_release.py --version 1.2.0 --manifest dist/audit-installed-skill-v1.2.0.manifest.json
python3 migration/verify_snapshot.py
```

### 报告校验

```bash
python3 .agents/skills/audit-installed-skill/scripts/validate_report.py package <report-dir> \
  --target /absolute/path/to/target-skill --coverage full \
  --evidence /absolute/path/to/accepted.jsonl --contracts /absolute/path/to/capability-contracts.jsonl \
  --evidence-contract accepted --report-contract-version 3 --json
```

### 排障常见 blocker

目标不是唯一 Skill、越界符号链接、敏感文件、缺少必要证据、Claude 权限门拒绝 Bash、旧客户端不识别 metadata、安装目标已有文件。修复后必须新建 attempt / run 重新验收，不要把静态发现或历史结果改写成当前运行成功；失败的运行记录保留在被忽略的 run workspace，只有独立复核后才允许加入版本库。

### 贡献与发布

只修改本仓库的 canonical Skill（`.agents/skills/audit-installed-skill`）；不要从已退役项目复制实现。行为变化必须同步更新 `references/`、测试和 `CHANGELOG.md`。发布流程：通过全部门禁 → 创建提交 → 创建 annotated tag → 从 tag 生成 ZIP / SHA / manifest → 用 `scripts/verify_release.py --require-tag --require-clean` 和解压包回归。Git tag 是版本唯一权威；`CHANGELOG.md`、ZIP manifest 必须与 tag 同版本。详见 [CHANGELOG.md](CHANGELOG.md)、[AGENTS.md](AGENTS.md)。

### 能做 / 不能做（摘要）

**能做**：解释用途与受众、冻结逻辑 / 内部能力、生成使用手册和机制说明、逐场景给出 supported / conditional / unsupported、记录执行轨迹和证据上限、验证 V2 / V3 合同、打包并适配标准 Skill 目录。

**不能做**：不读取或展示秘密，不执行未知目标代码，不越界跟随链接，不把退出码当成用户效果，不虚构工程工期、用户原话、因果指标、真实可用性或生产证明，不未经授权发送 / 部署 / 删除，也不替代像素级设计、真实用户研究和独立工程可行性评估。

---

README 的信息架构借鉴了 Agent Skills 社区常见的“定位—安装—验证—兼容性—更新”路径：[OpenAI skills](https://github.com/openai/skills/blob/main/README.md)、[Anthropic skills](https://github.com/anthropics/skills)、[Hugging Face skills](https://github.com/huggingface/skills)、[Claude Skills](https://github.com/alirezarezvani/claude-skills/blob/main/README.md)。这里只借鉴信息架构，不复制其内容。
