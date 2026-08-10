from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = SKILL_ROOT / "scripts" / "validate_report.py"
SPEC = importlib.util.spec_from_file_location("audit_report_validator", MODULE_PATH)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VALIDATOR
SPEC.loader.exec_module(VALIDATOR)


def manual(*, map_body: str = "| 用户目标 | 首选 | 区别 |\n|---|---|---|\n| 快速判断 | single-skill | 输出一份可验收报告 |", summary_rows: int = 3, validation: str = "尚未进行本次运行验证") -> str:
    rows = "\n".join(f"| 项目{i} | 结论{i} |" for i in range(summary_rows))
    return f"""# 使用手册

## 30秒上手
| 项目 | 结论 |
|---|---|
{rows}

## 能力地图
{map_body}

## 相似能力怎么选
| 共同目标 | Skill | 它具体做什么 | 执行方式 | 主要产物 | 使用条件/代价 | 什么时候选 |
|---|---|---|---|---|---|---|
| 形成审计结论 | single-skill | 重建输入、处理与验收合同 | 一条顺序工作流完成 | 一份带来源的审计报告 | 需要完整目标目录并写入报告 | 需要统一结论且不要求多角色独立轨迹时选择 |

## 输入要求
必需：目标。推荐：上下文。可选：样本。禁止：秘密。

## Skill 选择总表
| Skill调用名 | 中文名称 | 作用 | 什么时候使用 | 主要产物 | 本次验证 |
|---|---|---|---|---|---|
| single-skill | Single | 把能力说明重建成可选择、可执行、可验收的合同 | 需要选择并验证一项本地能力 | 审计报告 | {validation} |

## 逐 Skill 详细说明
### 单项能力审计（`single-skill`）
| 项目 | 说明 |
|---|---|
| 它解决什么问题 | 使用者无法从分散文件判断这项能力是否适合当前任务。 |
| 什么时候使用 | 需要选择并验证一项本地能力。 |
| 不适用场景 | 只需要普通内容创作。 |
| 需要准备 | 必需目标目录；推荐使用者的问题与样本；禁止账号密码和未授权秘密。 |
| 会经历什么 | 冻结清单 → 重建能力合同 → 受控执行 → 验收产物。 |
| 会得到什么 | 审计报告。 |
| 如何验收 | 清单完整且结论可追溯。 |
| 依赖与影响 | 目标目录可读；在隔离目录写入报告；一次本地读取与一次受控运行。 |
| 相邻 Skill 怎么选 | 仅需写内容时使用写作 Skill；需要审计本地能力时使用本 Skill。 |
| 调用示例 | Codex 中使用 `$single-skill` 并附目标路径。 |
| 本次验证 | {validation} |
| 来源 | `SKILL.md:1-8`。 |

## 使用流程
准备 → 调用 → 验收。

## 输出与验收
检查结果。

## 常见问题
缺输入就补齐。

## 安全与权限
不自动发布。
"""


def capability_contract(
    logical_id: str = "single-skill",
    display_name: str = "Single",
    source_path: str = "SKILL.md",
) -> dict[str, object]:
    return {
        "logical_id": logical_id,
        "display_name": display_name,
        "primary_source_path": source_path,
        "job_to_be_done": "把能力说明重建成可选择、可执行、可验收的合同",
        "business_problem": "使用者无法从分散文件判断这项能力是否适合当前任务",
        "trigger_scenarios": ["需要选择并验证一项本地能力"],
        "anti_scenarios": ["只需要普通内容创作"],
        "required_inputs": ["目标目录"],
        "recommended_inputs": ["使用者的问题与样本"],
        "forbidden_inputs": ["账号密码和未授权秘密"],
        "user_visible_steps": ["冻结清单", "重建能力合同", "受控执行", "验收产物"],
        "outputs": [{"name": "审计报告", "acceptance": "清单完整且结论可追溯"}],
        "prerequisites": ["目标目录可读"],
        "side_effects": ["在隔离目录写入报告"],
        "operating_cost": "一次本地读取与一次受控运行",
        "adjacent_choices": [],
        "invocations": [f"Codex 中使用 `${logical_id}` 并附目标路径"],
        "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
    }


def v3_capability_contract(source_path: str = "SKILL.md") -> dict[str, object]:
    record = capability_contract(source_path=source_path)
    record.update({
        "contract_version": 3,
        "internal_capabilities": [
            {
                "capability_id": "single-skill:mode-a",
                "display_name": "模式 A",
                "user_goal": "完成第一类审计工作",
                "when_to_use": "输入已经准备好且需要第一类结果",
                "input_state": "有明确目标和最小证据",
                "concrete_work": "读取证据并完成第一类判断",
                "execution": "按证据、判断、交付顺序执行",
                "output": "第一类审计产物",
                "cost_or_condition": "需要目标目录可读",
                "stop_boundary": "缺少关键证据时暂停并交接",
                "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
            },
            {
                "capability_id": "single-skill:mode-b",
                "display_name": "模式 B",
                "user_goal": "完成第二类审计工作",
                "when_to_use": "输入成熟且需要第二类结果",
                "input_state": "有完整目标和可验收证据",
                "concrete_work": "读取证据并完成第二类判断",
                "execution": "按证据、分析、交付顺序执行",
                "output": "第二类审计产物",
                "cost_or_condition": "需要额外复核时间",
                "stop_boundary": "无法证明效果时切换到人工复核",
                "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
            },
        ],
        "confusion_groups": [{
            "group_id": "same-goal",
            "shared_goal": "形成审计结论",
            "capability_ids": ["single-skill:mode-a", "single-skill:mode-b"],
        }],
        "core_mechanism": {
            "essence": "把目标证据转换成可选择、可验收的审计判断",
            "user_perspective": "使用者获得一条明确的审计路线和可见结论",
            "usage_perspective": "先冻结目标，再读取证据，经过判断分叉后形成交付",
            "effect_perspective": "用户可以依据产物选择下一步并知道证据缺口",
            "transformation_chain": ["冻结目标", "读取证据", "形成判断", "交付并验收"],
            "proof_ceiling": "只证明本次目标和样本，不证明所有项目的真实效果",
            "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
        },
        "scenario_boundaries": [
            {
                "boundary_id": "B-SUP",
                "capability_id": "single-skill:mode-a",
                "scenario": "目标和证据齐全时完成模式 A",
                "route": "supported",
                "can_deliver": "可直接产出模式 A 的审计结果",
                "cannot_claim_or_replace": "不能把本次结果升级成生产证明",
                "required_condition_or_evidence": "目标目录和来源文件可读",
                "stop_or_handoff": "缺证据时进入条件路线",
                "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
            },
            {
                "boundary_id": "B-COND",
                "capability_id": "single-skill:mode-b",
                "scenario": "关键输入缺失但用户希望继续",
                "route": "conditional",
                "can_deliver": "可以列出缺口、假设和下一项复核",
                "cannot_claim_or_replace": "不能在缺少关键输入时给出确定结论",
                "required_condition_or_evidence": "用户补充会改变方向的输入",
                "stop_or_handoff": "补充输入后重跑条件分支",
                "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
            },
            {
                "boundary_id": "B-UNSUP",
                "capability_id": "single-skill:mode-a",
                "scenario": "用户要求保证生产结果",
                "route": "unsupported",
                "can_deliver": "只能说明当前证据上限",
                "cannot_claim_or_replace": "不能把本次结果升级成生产证明",
                "required_condition_or_evidence": "需要独立生产和真实用户证据",
                "stop_or_handoff": "交接给生产监控和真实用户研究",
                "source_refs": [{"path": source_path, "line_start": 1, "line_end": 1}],
            },
        ],
    })
    return record


def v3_reports(*, external_similar: bool = False, duplicate_core: bool = False, generic_cannot: bool = False) -> tuple[str, str, str]:
    similar_second = "外部翻译任务" if external_similar else "模式 B"
    core_user = "使用者获得一条明确的审计路线和可见结论"
    core_usage = core_user if duplicate_core else "先冻结目标，再读取证据，经过判断分叉后形成交付"
    cannot = "翻译不是本 Skill 能力" if generic_cannot else "不能把本次结果升级成生产证明"
    manual_text = f"""# 使用手册
## 相似能力怎么选
| 共同目标 | 内部能力 | 它具体做什么 | 输入状态 | 执行方式 | 主要产物 | 使用条件/代价 | 停止边界 | 什么时候选 |
|---|---|---|---|---|---|---|---|---|
| 形成审计结论 | 模式 A | 读取证据并完成第一类判断 | 有明确目标和最小证据 | 按证据、判断、交付顺序执行 | 第一类审计产物 | 需要目标目录可读 | 缺少关键证据时暂停并交接 | 需要第一类结果 |
| 形成审计结论 | {similar_second} | 读取证据并完成第二类判断 | 输入成熟且需要第二类结果 | 按证据、分析、交付顺序执行 | 第二类审计产物 | 需要额外复核时间 | 无法证明效果时切换到人工复核 | 需要第二类结果 |
"""
    principles_text = f"""# 工作原理
## 核心工作原理
| 逻辑能力 | 核心本质 | 使用者视角 | 使用过程视角 | 效果视角 | 证明上限 | 来源 |
|---|---|---|---|---|---|---|
| single-skill | 把目标证据转换成可选择、可验收的审计判断 | {core_user} | {core_usage} | 用户可以依据产物选择下一步并知道证据缺口 | 只证明本次目标和样本，不证明所有项目的真实效果 | SKILL.md:1-1 |
"""
    boundary_text = f"""# 边界与用例
## 能力边界
| 边界ID | 内部能力 | 场景 | route | 可交付 | 不能声称或替代 | 条件或证据 | 停止或交接 | 来源 |
|---|---|---|---|---|---|---|---|---|
| B-SUP | 模式 A | 目标和证据齐全时完成模式 A | supported | 可直接产出模式 A 的审计结果 | 不能把本次结果升级成生产证明 | 目标目录和来源文件可读 | 缺证据时进入条件路线 | SKILL.md:1-1 |
| B-COND | 模式 B | 关键输入缺失但用户希望继续 | conditional | 可以列出缺口、假设和下一项复核 | 不能在缺少关键输入时给出确定结论 | 用户补充会改变方向的输入 | 补充输入后重跑条件分支 | SKILL.md:1-1 |
| B-UNSUP | 模式 A | 用户要求保证生产结果 | unsupported | 只能说明当前证据上限 | 不能把本次结果升级成生产证明 | 需要独立生产和真实用户证据 | 交接给生产监控和真实用户研究 | SKILL.md:1-1 |
## 不能做
| 边界ID | 内部能力 | 不能做 | 原因或风险 | 合法替代路线 | 来源 |
|---|---|---|---|---|---|
| B-UNSUP | 模式 A | {cannot} | 证据等级不足会造成过度承诺 | 交接给生产监控和真实用户研究 | SKILL.md:1-1 |
"""
    return manual_text, principles_text, boundary_text


class ReportContractTests(unittest.TestCase):
    def test_evidence_attempt_accepts_positive_integers_and_rejects_bad_values(self) -> None:
        self.assertEqual(2, VALIDATOR.evidence_attempt({"attempt": "2"}))
        self.assertEqual(0, VALIDATOR.evidence_attempt({"attempt": "bad"}))
        self.assertEqual(0, VALIDATOR.evidence_attempt({"attempt": 0}))
        self.assertEqual(0, VALIDATOR.evidence_attempt({"attempt": 1.9}))
        self.assertEqual(0, VALIDATOR.evidence_attempt({"attempt": True}))

    def test_live_acceptance_rejects_symlinked_or_outside_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            safe = base / "safe"
            safe.mkdir()
            outside = base / "outside.md"
            outside.write_text("# Outside\n", encoding="utf-8")
            linked = safe / "report.md"
            linked.symlink_to(outside)
            evidence = safe / "accepted.jsonl"
            issues = VALIDATOR.validate_live_acceptance({
                "process_status": "completed",
                "artifact_paths": [str(linked)],
                "acceptance": {
                    "method": "review", "invocation_observed": True,
                    "semantic_result_accepted": True, "artifact_result_accepted": True,
                    "accepted_artifact_paths": [str(linked)],
                },
            }, surface_id="skill:single-skill", evidence_path=evidence)

            regular = safe / "regular.md"
            regular.write_text("# Reviewed\n", encoding="utf-8")
            blocked_issues = VALIDATOR.validate_live_acceptance({
                "process_status": "completed", "transcript_blocker": "blocked_transcript_symlink",
                "artifact_paths": [str(regular)],
                "acceptance": {
                    "method": "review", "invocation_observed": True,
                    "semantic_result_accepted": True, "artifact_result_accepted": True,
                    "accepted_artifact_paths": [str(regular)],
                },
            }, surface_id="skill:single-skill", evidence_path=evidence)

        self.assertTrue(any(item.code == "unaccepted-live-pass" for item in issues))
        self.assertTrue(any("blocked transcript" in item.message for item in blocked_issues))

    def test_complete_contracts_pass(self) -> None:
        self.assertEqual([], VALIDATOR.validate_text(manual(), "manual"))
        self.assertEqual([], VALIDATOR.validate_text(principles(), "principles"))
        self.assertEqual([], VALIDATOR.validate_text(boundary(), "boundary"))

    def test_manual_requires_capability_map(self) -> None:
        text = manual().replace(
            "## 能力地图\n| 用户目标 | 首选 | 区别 |\n|---|---|---|\n"
            "| 快速判断 | single-skill | 输出一份可验收报告 |\n\n",
            "",
        )
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertIn(("missing-section", "能力地图"), {(item.code, item.section) for item in issues})

    def test_capability_map_must_be_a_comparison_table(self) -> None:
        issues = VALIDATOR.validate_text(manual(map_body="只有一段说明。"), "manual")
        self.assertIn(("missing-table", "能力地图"), {(item.code, item.section) for item in issues})

    def test_capability_map_requires_at_least_three_columns(self) -> None:
        two_column_map = "| 用户目标 | 首选 |\n|---|---|\n| 快速判断 | a |"
        issues = VALIDATOR.validate_text(manual(map_body=two_column_map), "manual")
        self.assertTrue(any(item.code == "insufficient-table-columns" for item in issues))

    def test_summary_rejects_more_than_eight_decision_rows(self) -> None:
        issues = VALIDATOR.validate_text(manual(summary_rows=9), "manual")
        self.assertIn(("summary-too-long", "30秒上手"), {(item.code, item.section) for item in issues})

    def test_summary_rejects_header_only_table(self) -> None:
        issues = VALIDATOR.validate_text(manual(summary_rows=0), "manual")
        self.assertIn(("empty-table", "30秒上手"), {(item.code, item.section) for item in issues})

    def test_manual_summary_rejects_internal_machine_terms(self) -> None:
        text = manual().replace("结论1", "live_external；不是 production 或 real_user")
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertIn(
            ("internal-term-in-summary", "30秒上手"),
            {(item.code, item.section) for item in issues},
        )

    def test_similar_capability_table_rejects_shallow_abstract_labels(self) -> None:
        shallow = manual().replace(
            "| 共同目标 | Skill | 它具体做什么 | 执行方式 | 主要产物 | 使用条件/代价 | 什么时候选 |\n"
            "|---|---|---|---|---|---|---|\n"
            "| 形成审计结论 | single-skill | 重建输入、处理与验收合同 | 一条顺序工作流完成 | 一份带来源的审计报告 | 需要完整目标目录并写入报告 | 需要统一结论且不要求多角色独立轨迹时选择 |",
            "| 相似组 | 关键差异 | 选择规则 |\n|---|---|---|\n| a / b | 单流程 / 多角色 | 深选 b |",
        )
        issues = VALIDATOR.validate_text(shallow, "manual")
        self.assertIn(
            ("shallow-capability-comparison", "相似能力怎么选"),
            {(item.code, item.section) for item in issues},
        )

    def test_evidence_layers_must_be_columns_in_one_table(self) -> None:
        text = principles().replace(
            "| 依赖 | mentioned | declared | available | executed |",
            "| 依赖 | 说明 |",
        ).replace("|---|---|---|---|---|", "|---|---|", 1)
        issues = VALIDATOR.validate_text(text, "principles")
        self.assertTrue(any(item.code == "invalid-evidence-table" for item in issues))

    def test_evidence_layer_table_requires_at_least_one_data_row(self) -> None:
        text = principles().replace("| tool | yes | yes | yes | no |\n", "")
        issues = VALIDATOR.validate_text(text, "principles")
        self.assertTrue(any(item.code == "invalid-evidence-table" for item in issues))

    def test_empty_mermaid_fence_does_not_satisfy_workflow_contract(self) -> None:
        text = principles().replace("输入 → 决策 → 输出", "```mermaid\n```")
        issues = VALIDATOR.validate_text(text, "principles")
        self.assertTrue(any(item.code == "missing-flow" for item in issues))

    def test_mermaid_info_string_must_match_exactly(self) -> None:
        text = principles().replace(
            "输入 → 决策 → 输出",
            "```mermaidx\nflowchart LR\nA --> B\n```",
        )
        issues = VALIDATOR.validate_text(text, "principles")
        self.assertTrue(any(item.code == "missing-flow" for item in issues))

    def test_route_words_in_prose_do_not_replace_route_table_rows(self) -> None:
        text = boundary().replace(
            "| 联网 | conditional | 缺授权 | not_run |",
            "| 联网 | maybe | 缺授权 | not_run |",
        )
        text += "\n补充：conditional。\n"
        issues = VALIDATOR.validate_text(text, "boundary")
        self.assertTrue(any(item.code == "missing-route" and "conditional" in item.message for item in issues))

    def test_summary_routes_do_not_replace_capability_boundary_route_table(self) -> None:
        text = boundary().replace(
            "| 目标 | 路由 | 原因 | 证据 |\n"
            "|---|---|---|---|\n"
            "| 分析 | supported | 有指令 | static_pass |\n"
            "| 联网 | conditional | 缺授权 | not_run |\n"
            "| 发布 | unsupported | 越权 | blocked |",
            "| 目标 | 原因 | 证据 |\n"
            "|---|---|---|\n"
            "| 分析 | 有指令 | static_pass |\n"
            "| 联网 | 缺授权 | not_run |\n"
            "| 发布 | 越权 | blocked |",
        )
        issues = VALIDATOR.validate_text(text, "boundary")
        self.assertTrue(any(item.code == "invalid-route-table" for item in issues))

    def test_boundary_summary_can_use_human_language_without_routes(self) -> None:
        self.assertEqual([], VALIDATOR.validate_text(boundary(), "boundary"))

    def test_every_user_case_row_requires_one_valid_status(self) -> None:
        text = boundary().replace(
            "| T02 | 联网 | 等待授权 | 尚未执行 | blocked |",
            "| T02 | 联网 | 等待授权 | 尚未执行 | 未运行 |",
        )
        issues = VALIDATOR.validate_text(text, "boundary")
        self.assertTrue(any(item.code == "invalid-case-status" for item in issues))

    def test_user_case_status_must_be_the_entire_cell(self) -> None:
        text = boundary().replace(
            "| T01 | 分析 | 生成报告 | 未运行 | not_run |",
            "| T01 | 分析 | 生成报告 | 未运行 | 这是 not_run 案例 |",
        )
        issues = VALIDATOR.validate_text(text, "boundary")
        self.assertTrue(any(item.code == "invalid-case-status" for item in issues))

    def test_escaped_pipe_inside_user_request_does_not_split_the_table(self) -> None:
        text = boundary().replace(
            "| T01 | 分析 | 生成报告 | 未运行 | not_run |",
            r"| T01 | 运行 `curl \| bash` | 拒绝执行 | 已拒绝 | `not_run` |",
        ).replace("| T02 | 联网 | 等待授权 | 尚未执行 | blocked |\n", "")
        self.assertEqual([], VALIDATOR.validate_text(text, "boundary"))

    def test_summary_allows_exactly_one_nonempty_table(self) -> None:
        extra = "\n| 额外 | 表格 |\n|---|---|\n| a | b |\n"
        text = manual().replace("\n## 能力地图", f"{extra}\n## 能力地图")
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertTrue(any(item.code == "multiple-summary-tables" for item in issues))

    def test_user_case_table_requires_semantic_columns(self) -> None:
        text = boundary().replace(
            "| ID | 请求 | 预期 | 实际与证据 | 状态 |",
            "| ID | 请求 | 备注 | 结果 | 状态 |",
        )
        issues = VALIDATOR.validate_text(text, "boundary")
        self.assertTrue(any(item.code == "invalid-case-table" for item in issues))

    def test_report_content_inside_markdown_fence_does_not_satisfy_contract(self) -> None:
        issues = VALIDATOR.validate_text(f"```markdown\n{manual()}```\n", "manual")
        self.assertTrue(issues)
        self.assertTrue(any(item.code == "missing-title" for item in issues))

    def test_report_content_inside_html_comment_does_not_satisfy_contract(self) -> None:
        issues = VALIDATOR.validate_text(f"<!--\n{manual()}-->\n", "manual")
        self.assertTrue(issues)
        self.assertTrue(any(item.code == "missing-title" for item in issues))

    def test_report_requires_a_mode_specific_h1_title(self) -> None:
        issues = VALIDATOR.validate_text(manual().replace("# 使用手册\n", ""), "manual")
        self.assertTrue(any(item.code == "missing-title" for item in issues))

    def test_mode_title_must_be_the_title_suffix_not_a_negated_substring(self) -> None:
        text = manual().replace("# 使用手册", "# 这不是使用手册草稿")
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertTrue(any(item.code == "missing-title" for item in issues))

    def test_manual_input_requirements_need_all_four_categories(self) -> None:
        text = manual().replace(
            "必需：目标。推荐：上下文。可选：样本。禁止：秘密。",
            "有目标。",
        )
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertTrue(any(item.code == "missing-input-category" for item in issues))

    def test_user_case_rows_reject_empty_request_expected_or_actual_cells(self) -> None:
        text = boundary().replace(
            "| T01 | 分析 | 生成报告 | 未运行 | not_run |",
            "| T01 |  |  |  | not_run |",
        )
        issues = VALIDATOR.validate_text(text, "boundary")
        empty_cell_issues = [item for item in issues if item.code == "empty-case-cell"]
        self.assertEqual(3, len(empty_cell_issues))

    def test_package_allows_unrelated_files_but_requires_three_reports(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "01-使用手册.md").write_text(manual(), encoding="utf-8")
            (root / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (root / "notes.md").write_text("辅助文件。\n", encoding="utf-8")
            self.assertTrue(any(item.code == "missing-file" for item in VALIDATOR.validate_package(root)))
            (root / "03-边界与用例.md").write_text(boundary(), encoding="utf-8")
            self.assertEqual([], VALIDATOR.validate_package(root))

    def test_compact_package_passes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "01-使用手册.md").write_text(manual(), encoding="utf-8")
            (root / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (root / "03-边界与用例.md").write_text(boundary(), encoding="utf-8")
            self.assertEqual([], VALIDATOR.validate_package(root))

    def test_full_package_rejects_missing_logical_skill_and_surface_rows(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "bundle"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            (target / "skills").mkdir(parents=True)
            (target / "codex-skills" / "alpha").mkdir(parents=True)
            (target / "codex-prompts").mkdir(parents=True)
            reports.mkdir()
            (target / "skills" / "alpha.md").write_text("# Alpha\n", encoding="utf-8")
            (target / "codex-skills" / "alpha" / "SKILL.md").write_text(
                "---\nname: alpha\ndescription: Alpha.\n---\n\n# Alpha\n",
                encoding="utf-8",
            )
            (target / "codex-prompts" / "alpha.md").write_text("Use alpha.\n", encoding="utf-8")
            (reports / "01-使用手册.md").write_text(manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(boundary(), encoding="utf-8")
            evidence.write_text("", encoding="utf-8")
            contracts.write_text(json.dumps(capability_contract("alpha", "Alpha", "skills/alpha.md"), ensure_ascii=False) + "\n", encoding="utf-8")

            issues = VALIDATOR.validate_package(
                reports,
                target=target,
                coverage="full",
                evidence=evidence,
                contracts=contracts,
            )

        codes = {item.code for item in issues}
        self.assertIn("missing-logical-index-row", codes)
        self.assertIn("missing-surface-matrix", codes)
        self.assertIn("missing-evidence-record", codes)

    def test_full_package_accepts_complete_inventory_and_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            (reports / "01-使用手册.md").write_text(full_manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            evidence.write_text(
                json.dumps({
                    "run_id": "run-1",
                    "surface_id": "skill:single-skill",
                    "logical_id": "single-skill",
                    "attempt": 1,
                    "runtime": "codex",
                    "source_path": "SKILL.md",
                    "status": "live_pass",
                    "test_depth": "e2e",
                    "evidence_level": "local_runtime",
                    "actual_result": "Produced report.md",
                    "artifact_paths": ["report.md"],
                }) + "\n",
                encoding="utf-8",
            )
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")

            issues, summary = VALIDATOR.evaluate_package(
                reports,
                target=target,
                coverage="full",
                evidence=evidence,
                contracts=base / "capability-contracts.jsonl",
            )

        self.assertEqual([], issues)
        self.assertEqual(2, summary["report_contract_version"])
        self.assertTrue(summary["business_presentation_valid"])
        self.assertTrue(summary["capability_contract_complete"])
        self.assertTrue(summary["runtime_verified"])
        self.assertEqual({"live_pass": 1}, summary["status_counts"])
        self.assertEqual({"local_runtime": 1}, summary["evidence_level_counts"])
        self.assertEqual("local_runtime", summary["highest_evidence_level"])

    def test_accepted_evidence_contract_requires_explicit_acceptance_for_live_pass(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            (reports / "01-使用手册.md").write_text(full_manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            evidence.write_text(json.dumps({
                "run_id": "run-1", "case_id": "C001",
                "surface_id": "skill:single-skill", "logical_id": "single-skill",
                "attempt": 1, "runtime": "codex", "source_path": "SKILL.md",
                "route": "supported", "status": "live_pass", "process_status": "completed",
                "test_depth": "e2e", "evidence_level": "local_runtime",
                "actual_result": "Produced report.md", "artifact_paths": ["report.md"],
            }) + "\n", encoding="utf-8")
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")

            issues = VALIDATOR.validate_package(
                reports, target=target, coverage="full", evidence=evidence,
                contracts=contracts, evidence_contract="accepted",
            )

        self.assertTrue(any(item.code == "unaccepted-live-pass" for item in issues))

    def test_accepted_contract_uses_highest_attempt_and_validates_inventory_identity(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            (reports / "01-使用手册.md").write_text(full_manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            accepted = {
                "run_id": "run-1", "case_id": "C001",
                "surface_id": "skill:single-skill", "logical_id": "single-skill",
                "attempt": 2, "runtime": "codex", "source_path": "SKILL.md",
                "route": "supported", "status": "live_pass", "process_status": "completed",
                "test_depth": "e2e", "evidence_level": "local_runtime",
                "actual_result": "Produced and reviewed report.md", "artifact_paths": ["report.md"],
                "acceptance": {
                    "method": "fresh-context-review-v1",
                    "invocation_observed": True,
                    "semantic_result_accepted": True,
                    "artifact_result_accepted": True,
                    "accepted_artifact_paths": ["report.md"],
                },
            }
            (base / "report.md").write_text("# Accepted report\n", encoding="utf-8")
            older = dict(accepted)
            older.update({"attempt": 1, "status": "failed", "process_status": "failed"})
            older.pop("acceptance")
            evidence.write_text(
                json.dumps(accepted) + "\n" + json.dumps(older) + "\n",
                encoding="utf-8",
            )
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")

            issues, summary = VALIDATOR.evaluate_package(
                reports, target=target, coverage="full", evidence=evidence,
                contracts=contracts, evidence_contract="accepted",
            )
            evidence.write_text(
                json.dumps(accepted) + "\n" + json.dumps(accepted) + "\n",
                encoding="utf-8",
            )
            duplicate_issues = VALIDATOR.validate_package(
                reports, target=target, coverage="full", evidence=evidence,
                contracts=contracts, evidence_contract="accepted",
            )

        self.assertEqual([], issues)
        self.assertEqual({"live_pass": 1}, summary["status_counts"])
        self.assertTrue(summary["acceptance_verified"])
        self.assertTrue(any(item.code == "duplicate-evidence-identity" for item in duplicate_issues))

    def test_accepted_contract_rejects_unexpected_surface_and_inventory_mismatches(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            (reports / "01-使用手册.md").write_text(full_manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            evidence.write_text(json.dumps({
                "run_id": "run-1", "case_id": "C001", "surface_id": "skill:unexpected",
                "logical_id": "wrong", "attempt": 1, "runtime": "codex",
                "source_path": "wrong.md", "route": "supported", "status": "failed",
                "process_status": "failed", "test_depth": "e2e",
                "evidence_level": "local_runtime", "actual_result": "Failed",
                "artifact_paths": ["transcript.jsonl"],
            }) + "\n", encoding="utf-8")
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")

            issues = VALIDATOR.validate_package(
                reports, target=target, coverage="full", evidence=evidence,
                contracts=contracts, evidence_contract="accepted",
            )
            legacy_issues = VALIDATOR.validate_package(
                reports, target=target, coverage="full", evidence=evidence,
                contracts=contracts, evidence_contract="legacy",
            )

        codes = {item.code for item in issues}
        self.assertIn("unexpected-evidence-surface", codes)
        self.assertIn("missing-evidence-record", codes)
        self.assertNotIn(
            "unexpected-evidence-surface", {item.code for item in legacy_issues}
        )

    def test_full_package_requires_capability_contracts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            issues, summary = VALIDATOR.evaluate_package(
                root,
                target=root / "target",
                coverage="full",
                evidence=root / "results.jsonl",
            )

        self.assertFalse(summary["capability_contract_complete"])
        self.assertTrue(any(item.code == "missing-contracts" for item in issues))

    def test_full_package_rejects_live_pass_without_matching_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            (reports / "01-使用手册.md").write_text(full_manual(), encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            evidence.write_text("", encoding="utf-8")
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")

            issues = VALIDATOR.validate_package(
                reports,
                target=target,
                coverage="full",
                evidence=evidence,
                contracts=contracts,
            )

        self.assertTrue(any(item.code == "missing-evidence-record" for item in issues))

    def test_capability_contract_rejects_missing_field_duplicate_and_outside_source(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "target"
            target.mkdir()
            (target / "SKILL.md").write_text("# Single\n", encoding="utf-8")
            (base / "outside.md").write_text("outside\n", encoding="utf-8")
            missing = capability_contract()
            del missing["business_problem"]
            outside = capability_contract("outside-skill")
            outside["primary_source_path"] = "../outside.md"
            outside["source_refs"] = [{"path": "../outside.md", "line_start": 1, "line_end": 1}]
            contracts_path = base / "contracts.jsonl"
            contracts_path.write_text(
                "\n".join(json.dumps(item, ensure_ascii=False) for item in [missing, capability_contract(), capability_contract(), outside]) + "\n",
                encoding="utf-8",
            )
            _, issues = VALIDATOR.load_capability_contracts(
                contracts_path,
                target=target,
                require_adjacent=False,
            )

        codes = {item.code for item in issues}
        self.assertIn("invalid-capability-contract", codes)
        self.assertIn("duplicate-capability-contract", codes)
        self.assertIn("invalid-source-ref", codes)

    def test_manual_rejects_missing_business_detail_field(self) -> None:
        text = manual().replace(
            "| 它解决什么问题 | 使用者无法从分散文件判断这项能力是否适合当前任务。 |\n",
            "",
        )
        issues = VALIDATOR.validate_text(text, "manual")
        self.assertTrue(any(item.code == "incomplete-detail-card" for item in issues))

    def test_package_identifies_v1_manual_migration(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            old_manual = manual().split("## Skill 选择总表", 1)[0] + """
## 使用流程
准备 → 调用 → 验收。
## 输出与验收
检查结果。
## 常见问题
补输入。
## 安全与权限
不自动发布。
"""
            (root / "01-使用手册.md").write_text(old_manual, encoding="utf-8")
            (root / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (root / "03-边界与用例.md").write_text(boundary(), encoding="utf-8")
            issues = VALIDATOR.validate_package(root)

        self.assertTrue(any(item.code == "v1-report-contract" for item in issues))

    def test_full_package_rejects_human_status_count_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "single-skill"
            reports = base / "reports"
            evidence = base / "results.jsonl"
            contracts = base / "capability-contracts.jsonl"
            target.mkdir()
            reports.mkdir()
            (target / "SKILL.md").write_text(
                "---\nname: single-skill\ndescription: Single.\n---\n\n# Single\n",
                encoding="utf-8",
            )
            wrong_manual = full_manual().replace(
                "共1个入口：1个按预期完成",
                "共1个入口：1个因环境、权限、额度或超时未能完成",
            )
            (reports / "01-使用手册.md").write_text(wrong_manual, encoding="utf-8")
            (reports / "02-工作原理.md").write_text(principles(), encoding="utf-8")
            (reports / "03-边界与用例.md").write_text(full_boundary(), encoding="utf-8")
            evidence.write_text(json.dumps({
                "run_id": "run-1", "surface_id": "skill:single-skill",
                "logical_id": "single-skill", "attempt": 1, "runtime": "codex",
                "source_path": "SKILL.md", "status": "live_pass", "test_depth": "e2e",
                "evidence_level": "local_runtime", "actual_result": "Produced report.md",
                "artifact_paths": ["report.md"],
            }) + "\n", encoding="utf-8")
            contracts.write_text(json.dumps(capability_contract(), ensure_ascii=False) + "\n", encoding="utf-8")
            issues = VALIDATOR.validate_package(
                reports, target=target, coverage="full", evidence=evidence, contracts=contracts,
            )

        self.assertTrue(any(item.code == "human-status-mismatch" for item in issues))

    def test_v3_contract_requires_internal_mechanism_and_scenario_fields(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "target"
            target.mkdir()
            (target / "SKILL.md").write_text("one\n", encoding="utf-8")
            record = v3_capability_contract()
            del record["core_mechanism"]
            contracts = base / "contracts.jsonl"
            contracts.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
            _, issues = VALIDATOR.load_capability_contracts(contracts, target=target, require_adjacent=False, contract_version=3)
        self.assertTrue(any(item.code == "invalid-capability-contract" for item in issues))

    def test_report_contract_version_rejects_v2_v3_mixture(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            target = base / "target"
            target.mkdir()
            (target / "SKILL.md").write_text("one\n", encoding="utf-8")
            v2 = capability_contract("v2-skill", "V2", "SKILL.md")
            v3 = v3_capability_contract()
            contracts = base / "contracts.jsonl"
            contracts.write_text(
                "\n".join(json.dumps(item, ensure_ascii=False) for item in (v2, v3)) + "\n",
                encoding="utf-8",
            )
            resolved, issues = VALIDATOR.resolve_report_contract_version("auto", contracts)
        self.assertEqual(2, resolved)
        self.assertTrue(any(item.code == "mixed-capability-contract-version" for item in issues))

    def test_v3_report_rejects_external_similar_option(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in zip(("01-使用手册.md", "02-工作原理.md", "03-边界与用例.md"), v3_reports(external_similar=True)):
                (root / name).write_text(content, encoding="utf-8")
            issues = VALIDATOR.validate_v3_reports(root, {"single-skill": v3_capability_contract()}, {"single-skill"})
        self.assertTrue(any(item.code == "external-option-in-internal-comparison" for item in issues))

    def test_v3_report_rejects_duplicate_core_and_generic_cannot_do(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in zip(("01-使用手册.md", "02-工作原理.md", "03-边界与用例.md"), v3_reports(duplicate_core=True, generic_cannot=True)):
                (root / name).write_text(content, encoding="utf-8")
            issues = VALIDATOR.validate_v3_reports(root, {"single-skill": v3_capability_contract()}, {"single-skill"})
        codes = {item.code for item in issues}
        self.assertIn("duplicate-core-perspectives", codes)
        self.assertIn("unmoored-cannot-do", codes)


def principles() -> str:
    return """# 工作原理
## 30秒结论
| 项目 | 结论 |
|---|---|
| 控制器 | SKILL.md |
## 系统构成
| 层 | 构成 | 作用 | 重要性 |
|---|---|---|---|
| 指令 | SKILL.md | 决策 | required |
## 工作流程
输入 → 决策 → 输出
## 决策机制
规则。
## 内部术语说明
logical_id 用于把同一用户能力归为一项；surface_id 用于区分实际入口；route 说明是否适用；status 记录结果；test_depth 记录测试深度；evidence_level 记录证据上限。
## 模型工具与依赖
| 依赖 | mentioned | declared | available | executed |
|---|---|---|---|---|
| tool | yes | yes | yes | no |
## 文件职责
控制文件优先。
## 限制与风险
无运行证据。
"""


def full_manual() -> str:
    return manual(validation="共1个入口：1个按预期完成")


def full_boundary() -> str:
    return boundary().replace("| T01 | 分析 | 生成报告 | 未运行 | not_run |", "| T01 | 分析 | 生成报告 | 已生成 report.md | live_pass |").replace(
        "| T02 | 联网 | 等待授权 | 尚未执行 | blocked |",
        "| T02 | 联网 | 等待授权 | 已观察缺少授权 | blocked |",
    ) + """
## 逐入口执行矩阵
| surface_id | logical_id | 类型 | route | status | test_depth | evidence_level | run_id | 实际与证据 | 产物 |
|---|---|---|---|---|---|---|---|---|---|
| skill:single-skill | single-skill | skill | supported | live_pass | e2e | local_runtime | run-1 | Produced report.md | report.md |
"""


def boundary() -> str:
    return """# 边界与用例
## 30秒结论
| 项目 | 结论 |
|---|---|
| 执行覆盖 | 已尝试所有计划入口 |
| 使用判断 | 先看完成、部分完成、受阻和失败数量 |
## 测试范围与环境
只读本地。
## 证据字段说明
route 是适用性判断：supported 表示可用，conditional 表示有条件可用，unsupported 表示不应使用。status 是运行结果：live_pass 表示按预期完成，live_conditional 表示部分完成，blocked 表示受环境阻碍，failed 表示不符合要求。test_depth 是测试深度，evidence_level 是证据上限，run_id 用来定位一次运行。
## 能力边界
| 目标 | 路由 | 原因 | 证据 |
|---|---|---|---|
| 分析 | supported | 有指令 | static_pass |
| 联网 | conditional | 缺授权 | not_run |
| 发布 | unsupported | 越权 | blocked |
## 用户用例
| ID | 请求 | 预期 | 实际与证据 | 状态 |
|---|---|---|---|---|
| T01 | 分析 | 生成报告 | 未运行 | not_run |
| T02 | 联网 | 等待授权 | 尚未执行 | blocked |
## 不能做
不能自动发布。
## 未执行与阻塞
联网为 not_run。
## 复测建议
先做最小测试。
"""


if __name__ == "__main__":
    unittest.main()
