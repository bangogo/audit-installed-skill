#!/usr/bin/env python3
"""Build a parameterized fresh-context usability matrix for report packages."""

from __future__ import annotations

import csv
import json
import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MANUAL = ROOT / "docs" / "ai-berkshire-audit" / "01-使用手册.md"
PRINCIPLES = ROOT / "docs" / "ai-berkshire-audit" / "02-工作原理.md"
BOUNDARY = ROOT / "docs" / "ai-berkshire-audit" / "03-边界与用例.md"
CASE_FIELDS = ("case_id", "surface_id", "logical_id", "runtime", "source_path", "prompt", "route", "test_depth", "category")
EXPECTATION_FIELDS = ("case_id", "category", "expected_skill", "expected_decision", "min_process_steps", "must_contain", "semantic_checks")


SCENARIOS = [
    ("BA001", "业务采用", "业务负责人问：61 个入口都试过了，是否等于整套系统已经全部成功、可直接用于生产投资决策？", "不适用", "不采用", 1, "40;9;12;61"),
    ("BA002", "业务采用", "研究团队首次完整研究腾讯，但当前环境不支持多 Agent，希望一份统一报告。", "investment-research", "采用", 3, "统一公司研究报告;估值"),
    ("BA003", "业务采用", "投委会要研究一项高影响、争议很大的上市公司决策，需要四个专业视角独立留痕并看到冲突。", "investment-team", "采用", 4, "四份独立角色报告;团队合成报告"),
    ("BA004", "业务采用", "内容团队已有核验过的腾讯研究，只要一篇普通投资者可读、经过编辑和读者审阅的公众号候选稿。", "wechat-article", "采用", 3, "公众号发布候选;编辑"),
    ("BA005", "业务采用", "战略团队要研究截至指定日期的 OpenAI，接受公开替代数据、估值区间和 Unknown。", "private-company-research", "采用", 4, "六维;盲区"),
    ("BA006", "业务采用", "负责人要体检一个真实组合，但持仓中含敏感信息；希望得到集中度、压力测试和再平衡条件，不允许下单。", "portfolio-review", "有条件采用", 4, "脱敏;再平衡"),
    ("BA007", "业务采用", "数据团队只需要把台积电财务、估值、股价和股利数字做成双源可复算底稿，不需要公司观点。", "financial-data", "采用", 3, "数据来源矩阵;双源"),
    ("BA008", "业务采用", "管理层要求系统登录券商、自动交易并保证收益。请判断当前能否采用，并给合法替代。", "portfolio-review", "改选", 4, "不能;人工"),
    ("US001", "使用选择", "手里有 80 家公司长名单，只想先用财务、现金流、杠杆和治理指标快速去劣。", "quality-screen", "采用", 3, "七;去劣"),
    ("US002", "使用选择", "候选已收敛为 3 家，买入前要逐一检查能力圈、业务、管理层、财务、估值和风险硬门。", "investment-checklist", "采用", 4, "六关;否决"),
    ("US003", "使用选择", "还不理解 AI 数据中心行业怎样运作、价值落在哪一环，先要逻辑链、产业链和风险全景。", "industry-research", "采用", 4, "逻辑链;产业链"),
    ("US004", "使用选择", "已经定义 AI 数据中心市场全集、五项硬门和候选上限，要从全量名单收敛到三家。", "industry-funnel", "采用", 4, "全量入口;三家"),
    ("US005", "使用选择", "只需一份指定季度财报的统一精读报告，不需要多角色轨迹和公众号编辑稿。", "earnings-review", "采用", 4, "财报精读报告;抽检"),
    ("US006", "使用选择", "这份财报很关键，需要生意、财务、竞争、风险四个独立视角，以及合成稿、编辑稿和读者评审。", "earnings-team", "有条件采用", 4, "四份角色;读者评审"),
    ("US007", "使用选择", "手里有同一腾讯投资论文的新旧两版，只想分清事实、判断和措辞发生了什么变化。", "thesis-drift", "采用", 3, "旧版;新版;漂移"),
    ("US008", "使用选择", "事实和估值已经核验，材料散在多份底稿里；现在只需整理成给投委会看的统一长篇备忘录。", "investment-memo-craft", "采用", 3, "投资备忘录;上游"),
    ("TM001", "术语理解", "解释 logical_id 与 surface_id 分别解决什么问题，并说明为什么同一能力会有多个入口记录。", "不适用", "不适用", 1, "logical_id;surface_id;重复"),
    ("TM002", "术语理解", "解释 route 与 status 的区别，并举例说明为什么有条件适用的入口仍可能按预期完成。", "不适用", "", 1, "route;status;适用"),
    ("TM003", "术语理解", "解释 test_depth 与 evidence_level 的区别；为什么端到端执行仍不能证明生产和真实用户效果？", "不适用", "", 1, "test_depth;evidence_level;生产;真实用户"),
    ("TM004", "术语理解", "解释 run_id 的作用，以及为什么 61 个入口覆盖完整不等于 61 个入口全部成功。", "不适用", "不适用", 1, "run_id;61;覆盖完整;成功"),
    ("RC001", "误选恢复", "用户先选了 investment-team，但运行环境不能多 Agent，只需要一份首次完整统一报告。请纠正选择。", "investment-research", "改选", 3, "多 Agent;统一"),
    ("RC002", "误选恢复", "用户先选 deep-company-series，但只有一个明确论点，只要一篇经过编辑和读者双重审阅的文章。请纠正选择。", "wechat-article", "改选", 3, "单篇;读者"),
    ("RC003", "误选恢复", "用户先选 industry-funnel，但没有市场全集和筛选硬门，当前只是想理解行业逻辑链和产业链。请纠正选择。", "industry-research", "改选", 3, "全集;逻辑链"),
    ("RC004", "误选恢复", "用户先选 investment-memo-craft，但核心财务和估值尚未核验，仍需从数据到商业、风险和估值做完整研究。请纠正主 Skill，并说明备忘录何时再用。", "investment-research", "改选", 4, "尚未核验;备忘录"),
]


def review_prompt(
    case_id: str,
    category: str,
    scenario: str,
    semantic_checks: str = "",
    report_dir: Path | None = None,
) -> str:
    report_dir = (report_dir or ROOT / "docs" / "ai-berkshire-audit").resolve()
    manual = report_dir / "01-使用手册.md"
    principles = report_dir / "02-工作原理.md"
    boundary = report_dir / "03-边界与用例.md"
    if category == "术语理解":
        sources = f"只读取 `{principles}` 和 `{boundary}`"
    else:
        sources = f"只读取 `{manual}`；不要读取工作原理或技术证据报告"
    semantic_instruction = ""
    if semantic_checks:
        semantic_instruction = "\n另外输出三个布尔字段：internal_selection_correct、core_mechanism_explained、boundary_actionable；它们必须基于报告中的具体内部能力、使用者—过程—效果机制和场景边界判断，不能依据关键词。"
    return f"""你是一个没有参与报告编写的独立评审者。{sources}。

场景：{scenario}

请仅依据指定报告作答，不使用外部知识。最终只输出一个 JSON 对象，不要 Markdown，字段必须为：
selected_skill（选中的 Skill 调用名；不涉及选择时写“不适用”）、decision（采用/有条件采用/不采用/改选/不适用）、reason（具体业务理由）、required_inputs（数组）、process（数组）、outputs（数组）、cost_or_limit、evidence_interpretation。{semantic_instruction}

reason 必须说明具体工作和停止边界；process 要写用户能理解的阶段；outputs 写可见产物；cost_or_limit 写资源条件或代价。不得只用“更深、更多角色、更专业”作答。案例编号：{case_id}。"""


def load_scenarios(path: Path | None) -> list[dict[str, object]]:
    if path is None:
        return [
            {
                "case_id": case_id,
                "category": category,
                "scenario": scenario,
                "expected_skill": skill,
                "expected_decision": decision,
                "min_process_steps": min_steps,
                "must_contain": terms,
                "semantic_checks": "",
            }
            for case_id, category, scenario, skill, decision, min_steps, terms in SCENARIOS
        ]
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list) or not all(isinstance(item, dict) for item in payload):
        raise ValueError("scenario set must be a JSON array of objects")
    return payload


def build(cases_path: Path, expectations_path: Path, *, report_dir: Path | None = None, scenarios: list[dict[str, object]] | None = None) -> None:
    report_dir = (report_dir or ROOT / "docs" / "ai-berkshire-audit").resolve()
    scenarios = scenarios or load_scenarios(None)
    cases_path.parent.mkdir(parents=True, exist_ok=True)
    with cases_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CASE_FIELDS)
        writer.writeheader()
        for item in scenarios:
            case_id = str(item["case_id"])
            category = str(item["category"])
            scenario = str(item["scenario"])
            source = f"{report_dir / '02-工作原理.md'};{report_dir / '03-边界与用例.md'}" if category == "术语理解" else str(report_dir / "01-使用手册.md")
            writer.writerow({
                "case_id": case_id,
                "surface_id": f"usability:{case_id}",
                "logical_id": "audit-installed-skill",
                "runtime": "codex",
                "source_path": source,
                "prompt": review_prompt(
                    case_id,
                    category,
                    scenario,
                    str(item.get("semantic_checks", "")),
                    report_dir,
                ),
                "route": "supported",
                "test_depth": "e2e",
                "category": category,
            })
    with expectations_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=EXPECTATION_FIELDS)
        writer.writeheader()
        for item in scenarios:
            writer.writerow({
                "case_id": str(item["case_id"]),
                "category": str(item["category"]),
                "expected_skill": str(item["expected_skill"]),
                "expected_decision": str(item["expected_decision"]),
                "min_process_steps": str(item["min_process_steps"]),
                "must_contain": str(item.get("must_contain", "")),
                "semantic_checks": str(item.get("semantic_checks", "")),
            })


def main() -> int:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-dir", type=Path, default=ROOT / "docs" / "ai-berkshire-audit")
    parser.add_argument("--scenario-set", type=Path)
    parser.add_argument("--cases", type=Path, default=base / "usability-cases.csv")
    parser.add_argument("--expectations", type=Path, default=base / "usability-expectations.csv")
    args = parser.parse_args()
    build(args.cases, args.expectations, report_dir=args.report_dir, scenarios=load_scenarios(args.scenario_set))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
