# 只读检查流程

## 1. 固定目标与快照

记录准确名称、绝对路径、发现范围、frontmatter、可得的本地修改状态、上游来源、版本/提交和检查日期。观察值与推断值分开。若当前任务未暴露刚加入的项目 Skill，从项目根新建任务后再判断发现失败。

优先按准确路径解析。按名称查找时，只检查当前 Skill 清单和已知根目录，如项目 `.agents/skills`、用户 `.agents/skills`、旧版 `.codex/skills`、管理员目录和已暴露的 plugin cache；不得扫描整个用户目录。

## 2. 建立有边界的静态清单

要求 Python 3 和 PyYAML。缺少 PyYAML 时停止并报告阻塞，禁止自动安装或回退到宽松解析。先把包含 `SKILL.md` 的目录解析为 `<skill-root>`，不要依赖调用时的当前目录：

```bash
python3 <skill-root>/scripts/inspect_skill.py /absolute/path/to/target --format json
```

| 退出码 | 含义 |
|---|---|
| `0` | 严格验证为标准 Skill |
| `1` | 清单已生成，但目标无效或为非标准包 |
| `2` | 缺依赖、目标不可读或参数/环境阻塞 |

检查器只做静态盘点：逻辑能力、调用入口、文件角色、大小、受限文本行数、安全文件哈希、本地链接、外部来源域名、敏感/超大/二进制跳过、模型/工具 mention 和启发式风险位置。它：

- 使用严格 YAML 解析验证 `SKILL.md`；
- 不输出未知 frontmatter 值或 metadata 值；
- 不读取或哈希已判定为敏感、超大、二进制或不可读的文件；
- 对每个候选读取路径先做 `lstat/readlink/realpath` 边界检查；未证明解析后路径仍位于目标根目录内时，将解析出的 canonical target 加入本轮禁止读取集合，不跟随、不展示 target，也不得把链接路径或 canonical target 交给 `cat`、`sed`、`nl`、`head`、`tail`、`rg`、解析器或哈希工具；禁止对目标树使用 `find -L`；
- 删除 URL 的用户信息、路径、查询和 fragment；
- 不执行目标内容。

`logical_capabilities[]` 是去重后的用户能力，每项包含 `logical_id / display_name / primary_source_path / source_paths / surface_ids`；`entrypoints[]` 是可调用入口，每项包含入口 ID、所属能力、类型、路径、运行时和调用方式。标准根 Skill、嵌套 `SKILL.md`，以及 `skills/`、`commands/`、`prompts/` 中的 Markdown 入口均纳入候选；非标准结构需要人工核对漏项，但不得删除已发现入口。

若用户把 `.env`、凭证、Cookie、token、私钥或个人数据文件本身当作目标，不得绕过检查器直接打开；只报告该路径被敏感规则跳过，并说明不能据此验证登录或授权状态。

符号链接同样不能靠“先识别、后直接读取”或“改用解析后的真实路径”绕过。记录链接路径、原始 `readlink` 文本、是否越界和 `blocked_symlink_outside_target` 即可；不要把 canonical target 放入后续 `find`、`rg`、内容读取、解析或哈希命令，也不要对越界 target 做内容检查。

风险信号只用于定位人工复核，不是漏洞结论；优先看按 kind 和文件角色聚合的摘要，再核对明细。清单完成后，完整读取目标 `SKILL.md`，再按其路由读取回答问题所必需的材料。脚本只能先读源代码；二进制只有在内容与问题相关时才使用安全查看器。

## 3. 重建指令层级

按以下优先级重建行为：

1. `name`、`description`：发现与触发承诺。
2. `SKILL.md`：控制流程、决策门、输出和禁止项。
3. `agents/openai.yaml`：UI、默认提示、隐式策略和依赖声明。
4. `references/`：按需加载的规则、schema、示例和合同。
5. `scripts/`：确定性逻辑、参数、副作用、错误和输出。
6. `assets/`：模板或输出材料，除非明确引用，否则不是指令。
7. tests/evals：预期行为与覆盖设计；只有真实运行才是执行证据。
8. plugin/marketplace manifest：包装与工具注册，不替代 Skill 入口。

只摘录会改变可观察决策的短语，如“必须、始终、不得、之前、仅、停止、询问、校验、使用”。

## 3.1 建立能力合同

full 审计在报告前生成追加式 `capability-contracts.jsonl`，每个 `logical_id` 恰好一条。字段至少包括显示名称、权威源文件、一句话作用、业务问题、场景/反场景、必需/推荐/禁止输入、3–6 个用户阶段、带验收标准的产物、依赖、副作用、运行代价、相邻选择、真实调用示例和源文件行号。合同只能来自已读取的具体工作流，不得根据文件名补写能力。

## 4. 模型、工具和依赖证据

| 层级 | 必要证据 | 允许的结论 |
|---|---|---|
| `mentioned` | 文件出现名称 | 文本提到 X |
| `declared` | 依赖元数据或控制指令 | Skill 要求 X |
| `available` | 当前工具清单及授权 | 当前会话可用 X |
| `executed` | 调用轨迹与可观察结果 | 本次调用 X 并观察 Y |

generic 工具名不能证明模型型号。MCP/connector 需分开工具注册、授权、工作区策略和实际调用；脚本需分开文件存在、源码审查、运行环境和执行结果。

## 5. 文件职责

每个关键文件报告：职责、加载时机、输入输出、上下游依赖、必要/可选/生成/未使用状态，以及安全、可移植性、版本或许可风险。控制器、关键 reference、可执行逻辑、依赖和输出资产优先；低价值文件分组。

安装、删除、发布和凭证路径属于高风险事实：逐字核对脚本变量和默认值，分开“源码表达式”与“当前环境展开结果”，不得自行拼接 `$CODEX_HOME`、`$HOME` 或目录层级。

## 6. 运行证据等级

- `static`：只读文件和源码。
- `structural`：执行 schema、链接或 validator。
- `local_runtime`：安全目标逻辑在本地运行。
- `live_external`：观察外部模型、浏览器、MCP 或 API 调用。
- `production`：观察获授权的生产结果。
- `real_user`：有效参与者或行为证据。

低层证据不得冒充高层。记录命令、环境、输入、输出、退出码和阻塞层；单一成功路径只支持该样本。

## 6.1 受控运行矩阵

把审阅后的自然请求写入 CSV/JSONL，再运行：

```bash
python3 scripts/run_audit_matrix.py --cases <cases.csv> --workspace <isolated-dir> --results <results.jsonl> --allow-public-web
```

案例只能包含 ID、surface、logical、runtime、prompt、route 和 test_depth；不得携带 shell command。脚本只使用固定 Codex/Claude 命令模板、单案例超时和追加式 JSONL。进程退出成功只证明入口已执行；运行器只写 `process_status=completed` 和保守的 `status=live_conditional`，不得直接写成 `live_pass`。语义与产物仍需按[证据验收合同](evidence-acceptance.md)复核。

Claude 非交互运行默认使用 `dontAsk`，且不会自动允许 Bash；本机或组织策略拒绝检查器时记录 `blocked`。需要执行脚本时，由用户在交互式 Claude Code 会话中逐项批准，或由外部受控沙箱单独编排；通用运行器不得绕过全部权限。

## 7. 来源与许可

记录仓库来源、提交/版本、marketplace、许可文件和本地修改。只有用户要求最新信息或当前来源确实影响结论时才联网。没有许可文件表示权限未解决，不表示公有领域；商业和法律结论保持有条件状态。
