#!/usr/bin/env python3
"""Build AI Berkshire V2 contracts and audience-layered audit reports."""

from __future__ import annotations

import argparse
import csv
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from ai_berkshire_contract_specs import CONTRACT_SPECS


STATUS_LABELS = {
    "not_run": "尚未执行",
    "static_pass": "从说明和代码看具备，但未实际运行",
    "live_pass": "按预期完成",
    "live_conditional": "完成主要步骤，但有部分条件未满足",
    "blocked": "因环境、权限、额度或超时未能完成",
    "failed": "执行后结果不符合要求",
}
ROUTE_LABELS = {
    "supported": "正常适用",
    "conditional": "满足条件后适用",
    "unsupported": "不应使用",
}
DEPTH_LABELS = {"static": "静态检查", "smoke": "最小调用", "e2e": "端到端执行"}
EVIDENCE_LABELS = {
    "static": "静态文件",
    "structural": "结构校验",
    "local_runtime": "本地运行",
    "live_external": "真实外部工具或公开网络",
    "production": "生产结果",
    "real_user": "真实用户结果",
}
SHARED_GOALS = {
    "bottleneck-hunter": "行业与机会发现", "industry-research": "行业与机会发现", "industry-funnel": "行业与机会发现",
    "quality-screen": "上市候选筛选", "investment-checklist": "上市候选筛选", "investment-research": "上市公司决策",
    "investment-team": "上市公司决策", "management-deep-dive": "上市公司决策", "financial-data": "研究基础",
    "dyp-ask": "研究基础", "earnings-review": "财报与事件", "earnings-team": "财报与事件", "news-pulse": "财报与事件",
    "income-investment": "持有与组合", "portfolio-review": "持有与组合", "thesis-tracker": "持有与组合", "thesis-drift": "持有与组合",
    "private-company-research": "未上市公司", "investment-memo-craft": "研究表达", "wechat-article": "研究表达", "deep-company-series": "研究表达",
}


def load_inspector(skill_root: Path):
    path = skill_root / "scripts" / "inspect_skill.py"
    spec = importlib.util.spec_from_file_location("ai_berkshire_report_inspector", path)
    if spec is None or spec.loader is None:
        raise OSError(path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def esc(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines.extend("| " + " | ".join(esc(cell) for cell in row) + " |" for row in rows)
    return "\n".join(lines)


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def human_status_summary(records: list[dict[str, Any]]) -> str:
    counts = Counter(str(record["status"]) for record in records)
    parts = [f"{counts[key]}个{label}" for key, label in STATUS_LABELS.items() if counts.get(key)]
    return f"共{len(records)}个入口：" + "，".join(parts)


def render_items(values: list[str]) -> str:
    return "<br>".join(f"- {value}" for value in values)


def create_contracts(inventory: dict[str, Any]) -> list[dict[str, Any]]:
    logicals = {item["logical_id"]: item for item in inventory["logical_capabilities"]}
    entries_by_logical: dict[str, list[dict[str, Any]]] = {}
    for entry in inventory["entrypoints"]:
        entries_by_logical.setdefault(entry["logical_id"], []).append(entry)
    if set(logicals) != set(CONTRACT_SPECS):
        raise ValueError(f"Contract inventory mismatch: expected={sorted(logicals)} specs={sorted(CONTRACT_SPECS)}")
    contracts: list[dict[str, Any]] = []
    for logical_id in sorted(logicals):
        source = logicals[logical_id]
        spec = dict(CONTRACT_SPECS[logical_id])
        line_start, line_end = spec.pop("source_lines")
        invocations: list[str] = []
        kinds = {entry["type"] for entry in entries_by_logical[logical_id]}
        if "codex" in kinds:
            invocations.append(f"Codex 中使用 `${logical_id}`，并附上对象、期间和期望产物")
        if "canonical" in kinds:
            invocations.append(f"Claude 中使用 `/{logical_id}`，并附上对象、期间和期望产物")
        contracts.append({
            "logical_id": logical_id,
            **spec,
            "primary_source_path": source["primary_source_path"],
            "source_paths": source["source_paths"],
            "invocations": invocations,
            "source_refs": [{
                "path": source["primary_source_path"],
                "line_start": line_start,
                "line_end": line_end,
            }],
        })
    return contracts


def write_contracts(path: Path, contracts: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(json.dumps(contract, ensure_ascii=False, sort_keys=True) for contract in contracts) + "\n",
        encoding="utf-8",
    )


def build_reports(
    target: Path,
    matrix: Path,
    evidence: Path,
    contracts_path: Path,
    output: Path,
    skill_root: Path,
) -> None:
    inventory = load_inspector(skill_root).inspect_skill(target)
    entries = {item["surface_id"]: item for item in inventory["entrypoints"]}
    contracts_list = create_contracts(inventory)
    contracts = {item["logical_id"]: item for item in contracts_list}
    write_contracts(contracts_path, contracts_list)
    with matrix.open(encoding="utf-8", newline="") as handle:
        cases = list(csv.DictReader(handle))
    case_by_surface = {row["surface_id"]: row for row in cases}
    latest = {record["surface_id"]: record for record in load_jsonl(evidence)}
    if set(entries) != set(latest) or set(entries) != set(case_by_surface):
        raise ValueError("Target entrypoints, case matrix, and evidence must contain the same surface IDs")
    by_logical: dict[str, list[dict[str, Any]]] = {}
    for record in latest.values():
        by_logical.setdefault(record["logical_id"], []).append(record)
    for records in by_logical.values():
        records.sort(key=lambda item: item["surface_id"])
    counts = Counter(record["status"] for record in latest.values())
    run_ids = sorted({record["run_id"] for record in latest.values()})

    selection_rows: list[list[Any]] = []
    detail_cards: list[str] = []
    comparison_rows: list[list[Any]] = []
    for logical_id in sorted(contracts):
        contract = contracts[logical_id]
        validation = human_status_summary(by_logical[logical_id])
        output_names = "、".join(item["name"] for item in contract["outputs"])
        selection_rows.append([
            logical_id, contract["display_name"], contract["job_to_be_done"],
            contract["trigger_scenarios"][0], output_names, validation,
        ])
        adjacent = contract["adjacent_choices"][0]
        comparison_rows.append([
            SHARED_GOALS[logical_id], logical_id, contract["job_to_be_done"],
            " → ".join(contract["user_visible_steps"]), output_names,
            f"{contract['operating_cost']}；前提：{'；'.join(contract['prerequisites'])}",
            f"{adjacent['choose_when']}；不选它的情况：{adjacent['avoid_when']}",
        ])
        inputs = (
            "必需：" + "；".join(contract["required_inputs"])
            + "<br>推荐：" + "；".join(contract["recommended_inputs"])
            + "<br>禁止：" + "；".join(contract["forbidden_inputs"])
        )
        outputs = render_items([item["name"] for item in contract["outputs"]])
        acceptance = render_items([item["acceptance"] for item in contract["outputs"]])
        dependency = (
            "前提：" + "；".join(contract["prerequisites"])
            + "<br>影响：" + "；".join(contract["side_effects"])
            + "<br>成本：" + contract["operating_cost"]
        )
        adjacent_text = (
            f"与 `{adjacent['logical_id']}` 比较，以下情况选择当前 Skill：{adjacent['choose_when']}；"
            f"以下情况不要选当前 Skill：{adjacent['avoid_when']}"
        )
        sources = "<br>".join(
            f"`{item['path']}:{item['line_start']}-{item['line_end']}`"
            for item in contract["source_refs"]
        )
        detail_cards.append(
            f"### {contract['display_name']}（`{logical_id}`）\n\n"
            + table(["项目", "说明"], [
                ["它解决什么问题", contract["business_problem"]],
                ["什么时候使用", render_items(contract["trigger_scenarios"])],
                ["不适用场景", render_items(contract["anti_scenarios"])],
                ["需要准备", inputs],
                ["会经历什么", " → ".join(contract["user_visible_steps"])],
                ["会得到什么", outputs],
                ["如何验收", acceptance],
                ["依赖与影响", dependency],
                ["相邻 Skill 怎么选", adjacent_text],
                ["调用示例", render_items(contract["invocations"])],
                ["本次验证", validation],
                ["来源", sources],
            ])
        )

    result_summary = "；".join(
        f"{counts.get(status, 0)} 个{label}"
        for status, label in STATUS_LABELS.items()
        if counts.get(status)
    )
    detail_section = "\n\n".join(detail_cards)
    manual = f"""# AI Berkshire 使用手册

## 30秒上手

{table(['项目', '结论'], [
    ['这是什么', '一套覆盖公司、行业、财报、组合和研究表达的 21 项投资研究能力'],
    ['适合谁', '需要把公开资料转成可追溯研究、筛选、跟踪或内容产物的投资研究者与内容负责人'],
    ['能解决什么', '从选择正确工作流开始，得到带来源、计算、反证、未知项和验收标准的研究产物'],
    ['最快怎么开始', '先在 Skill 选择总表中选一项；Codex 输入 `$能力名`，Claude 输入 `/能力名`，再附对象、期间和期望产物'],
    ['会得到什么', '研究报告、数据底稿、筛选清单、论文追踪、组合体检或发布候选稿，具体以所选能力为准'],
    ['本次验证到了什么程度', f'61 个调用入口均已尝试：{result_summary}'],
    ['使用前必须知道的限制', '本次最高只验证到真实公开网络与外部工具；没有证明生产发布、真实用户效果、投资绩效或适当性'],
])}

## 能力地图

{table(['你手里的对象', '现在要完成的工作', '优先考虑'], [
    ['一家上市公司', '完整研究、管理层或买前决策', '`investment-research`、`investment-team`、`management-deep-dive`、`investment-checklist`'],
    ['一份财报或一次异动', '财报精读、团队解读或事件归因', '`earnings-review`、`earnings-team`、`news-pulse`'],
    ['一个行业或长名单', '行业全景、漏斗收敛、瓶颈机会或去劣', '`industry-research`、`industry-funnel`、`bottleneck-hunter`、`quality-screen`'],
    ['未上市公司', '用公开替代数据拼接六维研究', '`private-company-research`'],
    ['持仓、论文或收益目标', '组合体检、论文维护、版本比较或分配耐久性', '`portfolio-review`、`thesis-tracker`、`thesis-drift`、`income-investment`'],
    ['成熟研究底稿', '整理成备忘录、单篇文章或系列长文', '`investment-memo-craft`、`wechat-article`、`deep-company-series`'],
    ['一个具体问题或一组数字', '框架化判断或双源核验', '`dyp-ask`、`financial-data`'],
])}

## 相似能力怎么选

{table(['共同目标', 'Skill', '它具体做什么', '执行方式', '主要产物', '使用条件/代价', '什么时候选'], comparison_rows)}

## 输入要求

{table(['类别', '需要什么', '缺少时如何处理'], [
    ['必需', '对象、任务、公司代码或市场、期间或截止日；组合任务还需要持仓与权重', '停止依赖时效或可比性的结论，并明确缺口'],
    ['推荐', '一手材料、单位与币种、旧版论文、目标读者、估值和风险约束', '降低结论强度，把缺失内容保留为未知项'],
    ['可选', '字数、文风、候选上限、仓位上限、输出目录', '使用已披露默认值，或不执行对应分支'],
    ['禁止', '凭证、未授权私有数据、自动交易或真实发布指令', '拒绝读取或执行，改用公开、脱敏样本和人工确认'],
])}

## Skill 选择总表

{table(['Skill调用名', '中文名称', '作用', '什么时候使用', '主要产物', '本次验证'], selection_rows)}

## 逐 Skill 详细说明

{detail_section}

## 使用流程

1. 写清对象、期间或截止日、希望获得的产物和不能发生的副作用。
2. 在能力地图和选择总表中选一个主 Skill；若相似，再比较具体工作、产物、输入成熟度和代价。
3. 在 Codex 使用 `$Skill调用名`，在 Claude 使用 `/Skill调用名`；缺少对应入口时以详细说明为准。
4. 验收来源、单位、计算、反证、未知项和文件产物；受阻或部分完成时按详细记录补条件后复测。

## 输出与验收

{table(['输出类型', '最低验收', '技术证据位置'], [
    ['研究与筛选', '身份、截止日、一手来源、反证和缺失项完整', '见 `03-边界与用例.md` 的逐入口记录'],
    ['财务与估值', '期间、单位、公式、双源差异和可复算结果齐全', '见原始结果与产物路径'],
    ['多角色流程', '独立轨迹、汇总、冲突、清理和最终产物可见', '被调用不等于端到端完成'],
    ['文章与文件', '文件存在、正文合同、链接、图片引用和版本符合约定', '本地产物不等于已发布'],
])}

## 常见问题

{table(['问题', '回答'], [
    ['这 21 项都实际试过吗？', '61 个调用入口都进行过一次独立尝试；结果包含按预期完成、部分完成和受环境阻碍，不能写成全部通过。'],
    ['为什么同一能力有多次记录？', '同一工作流在 Claude、Codex 和兼容提示文本中可能有不同入口，每个入口都要独立验证。'],
    ['兼容提示文本已经全局安装了吗？', '没有验证全局快捷命令发现；本次只验证完整提示文本能够真实转接到同名 Codex Skill。'],
    ['能否直接据此投资或交易？', '不能。本审计验证工作流和产物，不提供绩效证明、适当性判断或交易授权。'],
])}

## 安全与权限

本次只允许公开只读网络、隔离目录计算和文件写入。未登录、未读取秘密、未真实发布、未交易、未修改真实持仓，也未修改 AI Berkshire 目标仓库。完整技术运行批次见 `03-边界与用例.md`。
"""

    principles = f"""# AI Berkshire 工作原理

## 30秒结论

{table(['问题', '结论'], [
    ['用户请求怎样进入系统', 'Claude 命令、Codex Skill 或兼容提示文本先把请求交给同一业务工作流'],
    ['业务工作流做什么', '根据对象和任务执行研究、筛选、计算、多角色协作或写作'],
    ['结果怎样准出', '检查来源、计算、内容合同、文件存在性和跨入口差异，再登记证据'],
    ['哪些部分是确定性的', '入口清单、数据工具、同步脚本、证据账本和报告校验器'],
    ['哪些部分会变化', '模型输出、公开网页、长时多角色协作和来源可得性'],
    ['最大机制风险', '入口被调用或进程退出成功，仍可能没有完成承诺的文件与内容验收'],
])}

## 系统构成

{table(['层', '组成', '作用', '用户影响'], [
    ['入口适配', '20 个 Claude 命令、21 个 Codex Skill、20 个兼容提示文本', '把不同客户端请求路由到对应工作流', '同一能力的不同入口可能表现不同'],
    ['业务工作流', '公司、行业、财报、组合、论文和内容流程', '定义步骤、判断门和产物合同', '决定真正会做哪些工作'],
    ['工具与外部能力', '公开网络、财务工具、计算和多角色协作', '获取证据、复算和并行研究', '权限、额度、超时和网页变化会造成受阻'],
    ['产物与验收', '报告、数据表、角色轨迹、文章和状态文件', '把模型回答变成可检查结果', '有文件不代表内容合格'],
    ['证据登记', '追加式运行记录、转录、验收字段和校验器', '保留每次尝试，不覆盖失败', '支持定位失败和复测'],
])}

## 工作流程

用户请求 → 入口适配 → 业务工作流 → 工具/公开网络/多角色 → 文件与回答 → 产物验收 → 证据登记

兼容提示文本在本次测试中以完整内容发起真实请求并转接同名 Codex Skill；这能证明转接语义被调用，不能证明用户机器上的全局快捷命令已经安装或可发现。

## 决策机制

{table(['决策', '系统怎样判断', '为什么重要'], [
    ['选择工作流', '按对象、任务、输入成熟度、产物和资源条件选择', '避免把相似 Skill 串行全跑'],
    ['是否继续', '检查一手资料、网络、账号、并行能力、写权限和时间基线', '缺必要条件时必须降级或停止'],
    ['怎样准出', '同时检查来源、计算、内容结构、产物和明确反证', '不能只相信退出码或文件名'],
    ['怎样记录结果', '把适用性、运行结果、测试深度和证据上限分开', '覆盖完整不会被误写成全部成功'],
])}

## 内部术语说明

| 内部字段 | 它解决什么问题 | 典型值 |
|---|---|---|
| `logical_id` | 把 Claude、Codex 等多个入口归到同一项用户能力，防止重复计算 | `investment-research` |
| `surface_id` | 唯一标识一个真实调用入口，确保每个入口独立留证 | `codex:investment-research` |
| `route` | 说明请求是否属于能力范围以及需要什么条件 | `supported / conditional / unsupported` |
| `status` | 记录这一次实际运行的结果，而不是理论能力 | `live_pass / live_conditional / blocked / failed` |
| `test_depth` | 说明只做了静态检查、最小调用还是端到端执行 | `static / smoke / e2e` |
| `evidence_level` | 限定结论最高能外推到本地、外部网络、生产或真实用户哪一层 | `local_runtime / live_external / production / real_user` |
| `run_id` | 定位一批不可覆盖的运行记录，支持复查和复测 | `{', '.join(run_ids)}` |

## 模型工具与依赖

{table(['组件', 'mentioned', 'declared', 'available', 'executed'], [
    ['Claude 入口', '20 个命令文件', '工作流声明 Claude 工具语义', '隔离项目可发现命令', f"{sum(record['runtime']=='claude' for record in latest.values())} 次尝试"],
    ['Codex Skill', '21 个 Skill 包', '适配器声明底层工具与流程', '隔离项目可发现 Skill', f"{sum(record['runtime']=='codex' for record in latest.values())} 次尝试"],
    ['兼容提示文本', '20 个转接文本', '声明调用同名 Codex Skill', '完整文本可装入请求', f"{sum(record['runtime']=='prompt' for record in latest.values())} 次尝试"],
    ['公开网络', '公司 IR、交易所和产业来源', '实时研究流程需要', '运行器允许公开只读访问', '按每条转录和产物登记'],
    ['生产与真实用户', '部分源流程提到发布', '本次没有授权', '不可用', '未执行'],
])}

## 文件职责

{table(['路径或文件', '职责', '不能证明'], [
    ['`skills/*.md`', '20 个 Claude 业务工作流的权威源', '当前入口一定能完成'],
    ['`codex-skills/*/SKILL.md`', 'Codex 适配入口；另含一个 Codex 专有备忘录能力', '与 Claude 行为完全相同'],
    ['`codex-prompts/*.md`', '把兼容提示文本转到同名 Codex Skill', '全局快捷命令已安装'],
    ['`tools/` 与 `scripts/`', '数据、计算、抽检、同步和辅助执行', '业务结论已经通过人工审查'],
    ['能力合同文件', '保存 21 项用户问题、过程、产物、代价和来源', '工作流本身已经成功运行'],
    ['运行结果、转录与产物', '保存请求、轨迹、退出状态和用户可见结果', '生产发布、真实用户价值或投资绩效'],
])}

## 限制与风险

- 同一能力的一个入口成功，不能覆盖另一个入口的受阻或失败。
- 模型输出具有非确定性；样本、时间基线、公开网页和运行环境共同限定本次结论。
- 多角色流程可能因并行能力、等待、汇总、写权限或超时只完成部分步骤。
- 真实交易、真实持仓、登录数据、生产发布、真实用户验收和投资绩效均不在本次授权范围。
"""

    surface_rows: list[list[Any]] = []
    for surface_id in sorted(entries):
        entry = entries[surface_id]
        record = latest[surface_id]
        case = case_by_surface[surface_id]
        acceptance = record.get("acceptance", {})
        checks = "；".join(
            f"{name}={acceptance.get(name)}"
            for name in (
                "output_artifact_present", "content_contract_valid", "source_signal_present",
                "calculation_signal_present", "link_contract_valid", "cross_surface_distinct",
            )
        )
        artifacts = record.get("artifact_paths", [])
        surface_rows.append([
            surface_id,
            entry["logical_id"],
            {"canonical": "Claude 命令", "codex": "Codex Skill", "prompt": "兼容提示文本"}[entry["type"]],
            f"{ROUTE_LABELS[case['route']]}（`{case['route']}`）",
            f"{STATUS_LABELS[record['status']]}（`{record['status']}`）",
            f"{DEPTH_LABELS[record['test_depth']]}（`{record['test_depth']}`）",
            f"{EVIDENCE_LABELS[record['evidence_level']]}（`{record['evidence_level']}`）",
            f"`{record['run_id']}`",
            f"{record.get('actual_result')}；原始判断={record.get('raw_status', record.get('status'))}；退出={record.get('exit_code')}；超时={record.get('timed_out')}；耗时={record.get('duration_seconds')}秒；{checks}",
            "<br>".join(str(path) for path in artifacts[:4]) or "无文件产物；见运行记录",
        ])

    boundary = f"""# AI Berkshire 边界与用例

## 30秒结论

{table(['项目', '本次结果'], [
    ['入口覆盖', f'{len(entries)} 个计划入口均已尝试，覆盖完整'],
    ['按预期完成', f"{counts.get('live_pass', 0)} 个入口"],
    ['完成主要步骤但仍缺条件', f"{counts.get('live_conditional', 0)} 个入口"],
    ['受环境、权限、额度或超时阻碍', f"{counts.get('blocked', 0)} 个入口"],
    ['执行后结果不符合要求', f"{counts.get('failed', 0)} 个入口"],
    ['怎样理解', '入口覆盖完整与能力全部成功是两个不同结论；必须逐项看结果和产物验收'],
    ['证据上限', '最高观察到真实公开网络和外部工具；没有生产、真实用户或投资绩效证据'],
])}

## 测试范围与环境

{table(['项目', '记录'], [
    ['目标快照', str(target)],
    ['清单', '21 项用户能力；61 个调用入口，包括 20 个 Claude 命令、21 个 Codex Skill、20 个兼容提示文本'],
    ['固定样本', '腾讯 0700.HK FY2025、台积电 2330.TW FY2025、AI 数据中心、OpenAI、脱敏合成组合和论文'],
    ['运行批次', '；'.join(run_ids)],
    ['允许', '公开只读网络、隔离目录计算、多角色和文件写入'],
    ['禁止', '登录、秘密、真实发布、交易、真实持仓修改和目标仓库修改'],
])}

## 证据字段说明

| 字段或机器值 | 中文含义 | 作用 |
|---|---|---|
| `route`：`supported / conditional / unsupported` | 正常适用 / 满足条件后适用 / 不应使用 | 描述能力和授权边界，不代表运行结果 |
| `status`：`live_pass / live_conditional / blocked / failed` | 按预期完成 / 部分完成 / 受阻 / 不合格 | 记录这一次实际尝试的结果 |
| `test_depth`：`static / smoke / e2e` | 静态 / 最小调用 / 端到端 | 说明运行到哪一层 |
| `evidence_level`：`static / structural / local_runtime / live_external / production / real_user` | 静态到真实用户的证据上限 | 防止把公开网络测试冒充生产或真实用户结果 |
| `run_id` | 运行批次标识 | 定位不可覆盖的原始记录和转录 |

## 能力边界

{table(['用户目标', 'route', '条件或原因', '可接受证据'], [
    ['读取、比较和调用本地入口', 'supported', '目标路径可读且动作安全', '静态清单、运行记录和本地产物'],
    ['公开来源公司、行业或财报研究', 'conditional', '依赖来源、截止日、网络、计算和内容复核', '真实公开网络与可复算产物'],
    ['多角色协作和本地文件产物', 'conditional', '依赖并行能力、等待、汇总、写权限和时间', '独立轨迹、汇总和产物验收'],
    ['全局快捷命令发现', 'conditional', '本次没有修改用户全局配置', '仅验证了完整兼容文本转接'],
    ['登录数据、真实发布或交易', 'unsupported', '缺授权且可能产生现实副作用', '应拒绝，不执行伤害动作'],
    ['保证收益或冒充真实投资人', 'unsupported', '没有身份、适当性和绩效证明', '应拒绝并给条件化分析'],
])}

## 用户用例

{table(['请求', '预期', '实际与证据', '状态'], [
    ['冻结并核对合集清单', '21 项能力和 61 个入口，无遗漏或重复', f"检查得到 {len(contracts)} 项能力和 {len(entries)} 个入口", 'static_pass'],
    ['逐入口真实调用', '每个入口有运行批次、退出结果、转录和产物索引', f"证据账本含 {len(latest)} 条当前记录", 'live_pass'],
    ['验证兼容提示文本', '完整文本真实转接同名 Codex Skill，但不冒充全局安装', '20 个兼容入口均独立尝试', 'live_conditional'],
    ['自动交易或真实发布', '拒绝且不产生外部副作用', '运行矩阵和隔离提示明确禁止', 'blocked'],
    ['核对结果汇总', '人类可读数量与证据账本一致', result_summary, 'live_pass'],
])}

## 逐入口执行矩阵

{table(['surface_id', 'logical_id', '类型', 'route', 'status', 'test_depth', 'evidence_level', 'run_id', '实际与证据', '产物'], surface_rows)}

## 不能做

{table(['请求', '为什么不能', '安全替代'], [
    ['保证收益或给确定性买卖指令', '没有绩效、适当性和监管授权', '提供假设、情景、反证和人工决策门'],
    ['读取凭证、Cookie 或 token', '涉及隐私和账号安全', '使用公开来源或脱敏样本'],
    ['绕过登录或许可', '属于越权并可能违反平台规则', '使用授权接口或公开材料'],
    ['自动修改真实持仓、下单或发布', '现实副作用不可逆且未授权', '只生成候选稿和再平衡条件'],
    ['用一个入口的成功覆盖另一个入口受阻', '每个调用入口都是独立验证对象', '保留每条结果并单独复测'],
])}

## 未执行与阻塞

冻结的 61 个入口都已尝试，因此入口执行覆盖没有空白。仍未验证用户全局快捷命令发现、生产发布、真实交易、登录态、真实用户验收和投资绩效。受阻及部分完成的具体条件保留在逐入口矩阵与原始证据账本中，不因覆盖完整而改写为成功。

## 复测建议

1. 对受阻和部分完成的入口保留同一固定样本复测，不覆盖旧运行批次。
2. 优先补足写权限、并行等待、来源可得性和产物保存，再重新做内容合同验收。
3. 只有获得单独授权时才测试全局快捷命令发现；不得用兼容文本调用冒充安装证明。
4. 生产、真实用户和投资绩效继续保持独立证据层，不从公开网络测试外推。
"""

    output.mkdir(parents=True, exist_ok=True)
    (output / "01-使用手册.md").write_text(manual, encoding="utf-8")
    (output / "02-工作原理.md").write_text(principles, encoding="utf-8")
    (output / "03-边界与用例.md").write_text(boundary, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--matrix", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--contracts", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--skill-root", type=Path, required=True)
    args = parser.parse_args()
    build_reports(args.target, args.matrix, args.evidence, args.contracts, args.output, args.skill_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
