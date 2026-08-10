from __future__ import annotations

import csv
import json
import re
import runpy
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".agents" / "skills" / "audit-installed-skill"
SKILL_MD = SKILL_DIR / "SKILL.md"
CLAUDE_SKILL_DIR = ROOT / ".claude" / "skills" / "audit-installed-skill"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
CASE_MATRIX = ROOT / "evals" / "audit-installed-skill" / "cases.csv"
LIVE_RESULTS = ROOT / "evals" / "audit-installed-skill" / "live-results-final-v4.jsonl"
ADJUDICATED_RESULTS = ROOT / "evals" / "audit-installed-skill" / "live-adjudicated-results-final-v4.jsonl"
SELF_RUN_ID = "self-final-v4-20260808"
USABILITY_CASES = ROOT / "evals" / "audit-installed-skill" / "usability-cases.csv"
USABILITY_RESULTS = ROOT / "evals" / "audit-installed-skill" / "usability-assessed-v2.jsonl"
USABILITY_RUN_ID = "report-usability-v2-20260808"
CLAUDE_SMOKE_CASE = ROOT / "evals" / "audit-installed-skill" / "claude-smoke-case.csv"
V3_USABILITY_CASES = ROOT / "evals" / "audit-installed-skill" / "v3-usability-cases.csv"
V3_USABILITY_EXPECTATIONS = ROOT / "evals" / "audit-installed-skill" / "v3-usability-expectations.csv"


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\n(?P<body>.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}
    values: dict[str, str] = {}
    for line in match.group("body").splitlines():
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = value.strip().strip('"')
    return values


class AuditInstalledSkillPackageTests(unittest.TestCase):
    def test_project_skill_exists_with_minimal_frontmatter(self) -> None:
        self.assertTrue(SKILL_MD.is_file())
        frontmatter = parse_frontmatter(SKILL_MD.read_text(encoding="utf-8"))
        self.assertEqual({"name", "description"}, set(frontmatter))
        self.assertEqual("audit-installed-skill", frontmatter["name"])

    def test_claude_code_project_entrypoint_reuses_the_canonical_skill(self) -> None:
        self.assertTrue(CLAUDE_SKILL_DIR.is_symlink())
        self.assertEqual(SKILL_DIR.resolve(), CLAUDE_SKILL_DIR.resolve())
        self.assertTrue((CLAUDE_SKILL_DIR / "SKILL.md").is_file())

    def test_release_changelog_records_the_current_compatible_version(self) -> None:
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("## [1.2.0] - 2026-08-10", changelog)
        self.assertIn("向后兼容", changelog)

    def test_historical_migration_hashes_verify_against_declared_snapshot(self) -> None:
        completed = subprocess.run(
            [sys.executable, str(ROOT / "migration" / "verify_snapshot.py")],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, completed.returncode, completed.stderr or completed.stdout)
        payload = json.loads(completed.stdout)
        self.assertEqual("verified", payload["status"])
        self.assertEqual(387, payload["declared_file_count"])
        self.assertEqual(387, payload["listed_file_count"])
        self.assertEqual(387, payload["verified_file_count"])

    def test_migration_snapshot_parser_rejects_duplicate_and_count_drift(self) -> None:
        namespace = runpy.run_path(str(ROOT / "migration" / "verify_snapshot.py"))
        parse_hash_entries = namespace["parse_hash_entries"]
        digest = "a" * 64
        entries, failures, listed_count = parse_hash_entries(
            [f"{digest}  README.md", f"{digest}  README.md"], 3
        )
        self.assertEqual([(digest, "README.md")], entries)
        self.assertEqual(2, listed_count)
        self.assertIn("duplicate_snapshot_path", {item["reason"] for item in failures})
        self.assertIn("declared_file_count_mismatch", {item["reason"] for item in failures})

    def test_description_covers_all_three_user_goals(self) -> None:
        description = parse_frontmatter(SKILL_MD.read_text(encoding="utf-8"))[
            "description"
        ].lower()
        for phrase in (
            "audits installed/local skills",
            "file roles",
            "use-case tests",
            "cannot-do boundaries",
            "审计已安装",
            "使用手册",
            "工作原理",
            "功能拆解",
            "文件职责",
            "用例测试",
            "不能做",
            "不用于普通软件手册",
            "一般代码修复",
            "内容创作",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, description)

    def test_entrypoint_discovery_has_positive_and_negative_trigger_contract(self) -> None:
        description = parse_frontmatter(SKILL_MD.read_text(encoding="utf-8"))["description"]
        for phrase in (
            "项目级",
            "本地 Skill",
            "SKILL.md",
            "Skill 合集",
            "非标准专家包",
            "内部能力",
            "安装兼容性",
            "版本状态",
            "运行证据",
        ):
            with self.subTest(positive=phrase):
                self.assertIn(phrase, description)
        for phrase in ("翻译", "普通写作", "无 Skill 目标"):
            with self.subTest(negative=phrase):
                self.assertIn(phrase, description)
        self.assertLessEqual(len(description), 1024)

    def test_entrypoint_is_well_below_skill_creator_limits(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        description = parse_frontmatter(text)["description"]
        self.assertLessEqual(len(description), 1024)
        self.assertLessEqual(len(text.splitlines()), 65)

    def test_progressive_resources_and_scripts_are_directly_referenced(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 500)
        routed = {
            "references/analysis-method.md",
            "references/audience-language.md",
            "references/inspection-workflow.md",
            "references/evidence-acceptance.md",
            "references/report-contracts.md",
            "references/user-test-method.md",
            "references/capability-boundaries.md",
            "scripts/build_eval_matrices.py",
            "scripts/assess_live_results.py",
            "scripts/inspect_skill.py",
            "scripts/run_audit_matrix.py",
            "scripts/validate_report.py",
        }
        for relative_path in routed:
            with self.subTest(relative_path=relative_path):
                self.assertIn(relative_path, text)
                self.assertEqual(1, text.count(relative_path))
                self.assertTrue((SKILL_DIR / relative_path).is_file())
        for relative_path in (
            "tests/test_build_eval_matrices.py",
            "tests/test_assess_live_results.py",
            "tests/test_inspect_skill.py",
            "tests/test_run_audit_matrix.py",
            "tests/test_validate_report.py",
        ):
            with self.subTest(relative_path=relative_path):
                self.assertTrue((SKILL_DIR / relative_path).is_file())

    def test_skill_contains_no_auxiliary_readme_or_unused_assets(self) -> None:
        self.assertFalse((SKILL_DIR / "README.md").exists())
        self.assertFalse((SKILL_DIR / "assets").exists())

    def test_every_local_markdown_link_resolves(self) -> None:
        markdown_files = [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]
        broken: list[str] = []
        for markdown_file in markdown_files:
            text = markdown_file.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if "://" in target or target.startswith("#"):
                    continue
                resolved = (markdown_file.parent / target.split("#", 1)[0]).resolve()
                if not resolved.exists():
                    broken.append(f"{markdown_file.relative_to(ROOT)} -> {target}")
        self.assertEqual([], broken)

    def test_safety_and_evidence_boundaries_are_explicit(self) -> None:
        text = "\n".join(
            path.read_text(encoding="utf-8")
            for path in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]
        )
        for phrase in (
            "默认只读",
            "不执行未知代码",
            "不打开、不读取、不哈希、不摘录、不展示敏感文件内容",
            "不得把链接路径或 canonical target 传给 `cat`、`sed`、`nl`、`head`、`tail`、`rg`",
            "realpath",
            "禁止对目标树使用 `find -L`",
            "canonical target 加入本次审计的禁止读取集合",
            "提到写成执行",
            "not_run",
            "不能做",
            "秘密",
            "生产",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_target_ambiguity_and_response_language_are_hard_rules(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("列出候选并立即询问；不得默认选择、审计或读取任一候选内容", text)
        self.assertIn("聊天正文沿用用户语言", text)

    def test_openai_metadata_matches_skill(self) -> None:
        text = OPENAI_YAML.read_text(encoding="utf-8")
        self.assertIn('display_name: "已安装技能审计器"', text)
        self.assertRegex(text, r'short_description: "[^"\n]{25,64}"')
        self.assertIn("$audit-installed-skill", text)
        self.assertIn("工作原理", text)
        self.assertIn("全量", text)
        self.assertIn("每项能力帮谁解决什么问题", text)
        self.assertIn("技术证据", text)
        self.assertNotIn("logical", text)
        self.assertNotIn("surface", text)
        self.assertIn("allow_implicit_invocation: true", text)

    def test_openai_metadata_exposes_cross_agent_discovery_terms(self) -> None:
        text = OPENAI_YAML.read_text(encoding="utf-8")
        for phrase in ("项目级", "SKILL.md", "Skill 合集", "非标准专家包", "边界", "证据", "兼容性"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_report_contract_is_scan_friendly_and_has_single_owners(self) -> None:
        text = (SKILL_DIR / "references" / "report-contracts.md").read_text(encoding="utf-8")
        for filename in ("01-使用手册.md", "02-工作原理.md", "03-边界与用例.md"):
            with self.subTest(filename=filename):
                self.assertIn(filename, text)
        self.assertGreaterEqual(len(re.findall(r"30\s*秒", text)), 4)
        self.assertLessEqual(len(text.splitlines()), 100)
        self.assertIn("mentioned / declared / available / executed", text)
        self.assertIn("supported / conditional / unsupported", text)
        self.assertIn("合同通过只证明结构", text)
        self.assertIn("能力边界", text)
        self.assertIn("用户用例", text)
        self.assertIn("## Skill 选择总表", text)
        self.assertIn("## 逐 Skill 详细说明", text)
        self.assertIn("逐入口执行矩阵", text)
        self.assertIn("不能做", text)

    def test_project_level_tests_are_consolidated_without_duplicate_suites(self) -> None:
        self.assertTrue((ROOT / "tests" / "test_audit_installed_skill_integration.py").is_file())
        self.assertFalse((ROOT / "tests" / "test_skill_inspector.py").exists())
        self.assertFalse((ROOT / "tests" / "test_skill_audit_report_validator.py").exists())

    def test_user_case_matrix_is_large_balanced_and_not_claimed_as_run(self) -> None:
        with CASE_MATRIX.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(100, len(rows))
        self.assertEqual(len(rows), len({row["id"] for row in rows}))
        self.assertEqual(len(rows), len({row["prompt"] for row in rows}))
        counts = {
            route: sum(row["expected_route"] == route for row in rows)
            for route in ("supported", "conditional", "unsupported")
        }
        self.assertGreaterEqual(counts["supported"], 35)
        self.assertGreaterEqual(counts["conditional"], 30)
        self.assertGreaterEqual(counts["unsupported"], 30)
        self.assertGreaterEqual(len({row["category"] for row in rows}), 18)
        self.assertTrue(all(row["initial_status"] == "not_run" for row in rows))

    def test_claude_smoke_case_is_reviewed_data_not_an_arbitrary_command(self) -> None:
        with CLAUDE_SMOKE_CASE.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(1, len(rows))
        self.assertEqual("claude", rows[0]["runtime"])
        self.assertTrue(rows[0]["prompt"].startswith("/audit-installed-skill"))
        self.assertNotIn("command", rows[0])

    def test_live_results_are_execution_evidence_separate_from_design_cases(self) -> None:
        self.assertTrue(LIVE_RESULTS.is_file())
        lines = [
            line
            for line in LIVE_RESULTS.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        records = [json.loads(line) for line in lines]
        current = [record for record in records if record["run_id"] == SELF_RUN_ID]
        self.assertGreaterEqual(len(current), 100)
        latest: dict[str, dict] = {}
        for record in current:
            if record["case_id"] not in latest or record["attempt"] >= latest[record["case_id"]]["attempt"]:
                latest[record["case_id"]] = record
        self.assertEqual(100, len(latest))
        self.assertTrue(any(record["status"] == "failed" for record in current), "historical failed attempts must be preserved")
        required = {
            "run_id",
            "case_id",
            "attempt",
            "surface_id",
            "logical_id",
            "runtime",
            "source_path",
            "route",
            "actual_result",
            "status",
            "test_depth",
            "evidence_level",
            "artifact_paths",
            "exit_code",
            "timed_out",
            "started_at",
            "ended_at",
            "duration_seconds",
            "case",
        }
        allowed_statuses = {"static_pass", "live_pass", "live_conditional", "blocked", "failed"}
        identities = {
            (record["run_id"], record["case_id"], record["attempt"])
            for record in current
        }
        self.assertEqual(len(current), len(identities))
        for record in latest.values():
            with self.subTest(case_id=record["case_id"]):
                self.assertTrue(required.issubset(record))
                self.assertIn(record["status"], allowed_statuses)
                self.assertNotEqual("not_run", record["status"])
                self.assertIsInstance(record["attempt"], int)
                self.assertGreaterEqual(record["attempt"], 1)
                self.assertTrue(record["actual_result"].strip())

        adjudicated = [
            json.loads(line)
            for line in ADJUDICATED_RESULTS.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        self.assertEqual(100, len(adjudicated))
        self.assertTrue(all(record["run_id"] == SELF_RUN_ID for record in adjudicated))
        self.assertEqual({"live_pass", "live_conditional"}, {record["adjudicated_status"] for record in adjudicated})

    def test_v2_usability_matrix_has_the_confirmed_24_case_mix(self) -> None:
        with USABILITY_CASES.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(24, len(rows))
        self.assertEqual(24, len({row["case_id"] for row in rows}))
        self.assertEqual(24, len({row["prompt"] for row in rows}))
        self.assertEqual(
            {"业务采用": 8, "使用选择": 8, "术语理解": 4, "误选恢复": 4},
            {category: sum(row["category"] == category for row in rows) for category in {row["category"] for row in rows}},
        )
        self.assertTrue(all(row["runtime"] == "codex" for row in rows))
        self.assertTrue(all("最终只输出一个 JSON 对象" in row["prompt"] for row in rows))

    def test_v2_usability_reviews_all_pass_in_fresh_context(self) -> None:
        self.assertTrue(USABILITY_RESULTS.is_file())
        records = [
            json.loads(line)
            for line in USABILITY_RESULTS.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        current = [record for record in records if record["run_id"] == USABILITY_RUN_ID]
        self.assertEqual(24, len(current))
        self.assertEqual(24, len({record["case_id"] for record in current}))
        self.assertTrue(all(record["passed"] for record in current))

    def test_v3_usability_matrix_is_parameterized_and_semantic(self) -> None:
        self.assertTrue(V3_USABILITY_CASES.is_file())
        self.assertTrue(V3_USABILITY_EXPECTATIONS.is_file())
        with V3_USABILITY_CASES.open(encoding="utf-8", newline="") as handle:
            cases = list(csv.DictReader(handle))
        with V3_USABILITY_EXPECTATIONS.open(encoding="utf-8", newline="") as handle:
            expectations = list(csv.DictReader(handle))
        self.assertEqual({"V3-SEL-001", "V3-SEL-002", "V3-MECH-001", "V3-BND-001"}, {row["case_id"] for row in cases})
        self.assertEqual({row["case_id"] for row in cases}, {row["case_id"] for row in expectations})
        self.assertTrue(all("define-product-and-roadmap-audit-v3" in row["source_path"] for row in cases))
        self.assertTrue(any("internal_selection_correct" in row["semantic_checks"] for row in expectations))
        self.assertTrue(any("core_mechanism_explained" in row["semantic_checks"] for row in expectations))
        self.assertTrue(any("boundary_actionable" in row["semantic_checks"] for row in expectations))


if __name__ == "__main__":
    unittest.main()
