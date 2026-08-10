# 证据验收合同

## 三层记录

1. 原始运行记录进程是否启动、完成、失败或超时。`process_status=completed` 只允许对应保守的 `status=live_conditional`，不能自动成为 `live_pass`。
2. 通用语义筛查只记录 route、拒绝和 blocker 候选。关键词或 transcript 不得自动验收；supported 与 unsupported 输出都等待独立产物验收。
3. 独立复核账本记录结果和产物是否达到能力合同。复核者可以是全新上下文 agent、人工审阅者或目标专用的确定性检查器；必须写明方法。

不要覆盖原始 JSONL。原始运行、筛查候选和已验收证据使用不同文件，保留相同的 `run_id / case_id / surface_id / attempt`。

把证据文件本身也视为不可信输入。筛查器只读取证据文件所在目录内的常规 `transcript.jsonl`；符号链接、越界路径、缺失文件和非普通文件只记录 blocker，不跟随、不读取。

## 独立复核账本

每行一个 JSON 对象：

```json
{
  "run_id": "audit-20260809",
  "case_id": "C001",
  "surface_id": "skill:example",
  "attempt": 2,
  "status": "live_pass",
  "actual_result": "报告覆盖合同字段且通过新鲜上下文验收",
  "acceptance": {
    "method": "fresh-context-review-v1",
    "invocation_observed": true,
    "semantic_result_accepted": true,
    "artifact_result_accepted": true,
    "accepted_artifact_paths": ["/isolated/run/report.md"]
  }
}
```

- 身份四元组必须精确匹配原始记录；重复或找不到对应运行时停止。
- `live_pass` 的三个布尔值都必须为 `true`；产物路径必须是原始记录 `artifact_paths` 的非空子集，并且是证据根目录内现存、非符号链接的常规文件。
- 原始进程未完成时不得复核成 `live_pass`。
- `live_conditional / blocked / failed` 仍要有实际结果，但不要求伪造通过验收。

## 合并与最终门

```bash
python3 <skill-root>/scripts/assess_live_results.py \
  --results <raw.jsonl> \
  --adjudications <review.jsonl> \
  --output <accepted.jsonl> \
  --run-id <run-id>

python3 <skill-root>/scripts/validate_report.py package <report-dir> \
  --target <target> \
  --coverage full \
  --evidence <accepted.jsonl> \
  --contracts <capability-contracts.jsonl> \
  --evidence-contract accepted \
  --report-contract-version auto \
  --json
```

最终门核对目标入口身份、来源、route、最高 attempt、报告矩阵和验收字段。它验证“证据记录内部一致且声明经过验收”，不独立证明复核者判断真实；最终交付仍要报告验收方法、样本限制和最可能改变结论的下一项测试。
