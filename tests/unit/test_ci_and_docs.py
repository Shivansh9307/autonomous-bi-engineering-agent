"""Unit tests validating GitHub Actions CI workflow, ADRs, portfolio docs, and relative links."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import yaml

from bi_agent.config import find_repo_root

VENDORED_SKILLS = (
    "connect-pbid",
    "create-pbi-report",
    "dax",
    "lineage-analysis",
    "modifying-theme-json",
    "organize-semantic-model",
    "pbi-report-design",
    "pbip",
    "pbir-cli",
    "pbir-format",
    "power-query",
    "refresh-semantic-model",
    "review-report",
    "semantic-model",
    "tmdl",
)

AUTHORED_SKILLS = (
    "bi-data-profiling",
    "bi-dimensional-modeling",
    "bi-dax-and-rls-engineering",
)


def test_github_actions_ci_workflow_is_valid() -> None:
    repo_root = find_repo_root(Path(__file__).resolve())
    workflow_path = repo_root / ".github" / "workflows" / "bi-ci.yml"
    assert workflow_path.is_file()

    raw_text = workflow_path.read_text(encoding="utf-8")
    data = yaml.safe_load(raw_text)
    assert isinstance(data, dict)
    assert "on" in data or True in data

    jobs = data.get("jobs", {})
    assert "python-lint-and-unit" in jobs
    assert "bi-offline-gates" in jobs
    assert jobs["python-lint-and-unit"]["runs-on"] == "ubuntu-latest"
    assert jobs["bi-offline-gates"]["runs-on"] == "windows-latest"

    for expected_cmd in (
        "ruff check",
        "pytest tests/unit",
        "pytest tests/fault_injection",
        "REQ-001-regional-sales-margin.yaml --offline",
        "REQ-002-customer-discount-analytics.yaml --offline",
        "bi-agent verify-data requirements/REQ-003-corporate-ap-spend.yaml",
        "REQ-003-corporate-ap-spend.yaml --offline",
    ):
        assert expected_cmd in raw_text


def test_adrs_readme_and_walkthrough_exist_and_cross_link() -> None:
    repo_root = find_repo_root(Path(__file__).resolve())
    readme_text = (repo_root / "README.md").read_text(encoding="utf-8")
    ops_path = repo_root / "docs" / "OPERATIONS_AND_CLI.md"
    blueprint_path = repo_root / "docs" / "PRODUCTIONISATION_BLUEPRINT.md"
    license_path = repo_root / "LICENSE"
    gitattributes_text = (repo_root / ".gitattributes").read_text(encoding="utf-8")
    walkthrough_text = (repo_root / "docs" / "WALKTHROUGH.md").read_text(encoding="utf-8")
    adr_index = (repo_root / "docs" / "adr" / "README.md").read_text(encoding="utf-8")

    expected_badge = (
        "https://img.shields.io/github/actions/workflow/status/"
        "Shivansh9307/autonomous-bi-engineering-agent/bi-ci.yml?branch=main&label=BI%20CI"
    )
    assert expected_badge in readme_text
    for expected_ref in (
        "docs/PRODUCTIONISATION_BLUEPRINT.md",
        "docs/OPERATIONS_AND_CLI.md",
        "docs/WALKTHROUGH.md",
        "docs/adr/README.md",
        "docs/PLAN.md",
        "docs/PHASE_STATE.md",
        "docs/images/executive-overview.png",
        "docs/images/regional-margin-analysis.png",
        "docs/images/product-detail.png",
        "docs/images/customer-discounts.png",
        "$48.74M",
        "33.80%",
        "-$646.56K",
        "```mermaid",
    ):
        assert expected_ref in readme_text

    assert ops_path.is_file()
    ops_text = ops_path.read_text(encoding="utf-8")
    assert "8-Gate Verification Matrix" in ops_text
    assert "Authored IP vs. Vendored Skills" in ops_text
    assert "Finance Modeling Safeguards" in ops_text

    assert blueprint_path.is_file()
    blueprint_text = blueprint_path.read_text(encoding="utf-8")
    for expected_token in (
        "```mermaid",
        "DataFolder",
        "EffectiveUserName",
        "ADR-0006",
        "USERPRINCIPALNAME",
    ):
        assert expected_token in blueprint_text

    assert license_path.is_file()
    license_text = license_path.read_text(encoding="utf-8")
    assert "MIT License" in license_text
    assert "Copyright (c) 2026 Shivansh Chauhan" in license_text

    for skill in VENDORED_SKILLS:
        assert f"/.agents/skills/{skill}/** linguist-vendored" in gitattributes_text
    for authored_skill in AUTHORED_SKILLS:
        assert authored_skill not in gitattributes_text

    assert "REQ-002" in walkthrough_text

    adr_files = [
        "0001-hybrid-agent-and-deterministic-verification-harness.md",
        "0002-strict-tool-cascade-and-pbir-cli-exclusivity.md",
        "0003-empirical-dax-reconciliation-and-fail-closed-rls.md",
        "0004-evidence-gated-git-commits-via-staged-tree-sha.md",
        "0005-offline-ci-versus-live-desktop-verification-split.md",
        "0006-customdata-rls-testing-shim-and-service-hardening.md",
        "0007-gate-g0-data-profiling-and-domain-agnostic-contracts.md",
    ]
    for filename in adr_files:
        adr_path = repo_root / "docs" / "adr" / filename
        assert adr_path.is_file(), f"Missing ADR: {adr_path}"
        content = adr_path.read_text(encoding="utf-8")
        assert "## Context" in content
        assert "## Decision" in content
        assert "## Consequences" in content
        assert filename in adr_index


def test_offline_relative_markdown_links_resolve() -> None:
    repo_root = find_repo_root(Path(__file__).resolve())
    md_files = [repo_root / "README.md", *sorted((repo_root / "docs").rglob("*.md"))]
    link_pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    fenced_code_pattern = re.compile(r"```.*?```", flags=re.DOTALL)

    broken: list[str] = []
    for md_path in md_files:
        raw_text = md_path.read_text(encoding="utf-8")
        cleaned = fenced_code_pattern.sub("", raw_text)
        for match in link_pattern.finditer(cleaned):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_target = target.split("#", 1)[0].strip()
            if not rel_target:
                continue
            resolved = (md_path.parent / rel_target).resolve()
            if not resolved.exists():
                broken.append(f"{md_path.relative_to(repo_root)} -> {target}")

    assert not broken, "Broken relative Markdown link(s):\n" + "\n".join(broken)


def _parse_benchmark_avgs(csv_path: Path) -> tuple[float, float]:
    cold_avg: float | None = None
    warm_avg: float | None = None
    with csv_path.open(encoding="utf-8", newline="") as fh:
        for row in csv.reader(fh):
            if len(row) >= 3 and row[1] == "Average":
                if row[0] == "Cold":
                    cold_avg = float(row[2])
                elif row[0] == "Warm":
                    warm_avg = float(row[2])
    assert cold_avg is not None and warm_avg is not None, f"Missing summary rows in {csv_path}"
    return cold_avg, warm_avg


def test_docs_match_empirical_evidence_and_test_counts() -> None:
    repo_root = find_repo_root(Path(__file__).resolve())
    readme_text = (repo_root / "README.md").read_text(encoding="utf-8")
    ops_text = (repo_root / "docs" / "OPERATIONS_AND_CLI.md").read_text(encoding="utf-8")
    blueprint_text = (repo_root / "docs" / "PRODUCTIONISATION_BLUEPRINT.md").read_text(
        encoding="utf-8"
    )
    walkthrough_text = (repo_root / "docs" / "WALKTHROUGH.md").read_text(encoding="utf-8")

    # 1. Fault-injection test count matches active docs and no stale v1 counts remain
    fi_src = (repo_root / "tests" / "fault_injection" / "test_fault_injection.py").read_text(
        encoding="utf-8"
    )
    fi_count = len(re.findall(r"^def (test_fi\w+)\(", fi_src, flags=re.MULTILINE))
    assert fi_count == 11
    assert f"`{fi_count}` fail-closed fault-injection tests" in readme_text
    assert f"`{fi_count}` fail-closed fault-injection tests" in ops_text
    assert f"+ `{fi_count}` FI" in blueprint_text
    assert f"`{fi_count}` real defects (`FI-01`" in walkthrough_text

    for doc_name, text in (
        ("README.md", readme_text),
        ("docs/OPERATIONS_AND_CLI.md", ops_text),
        ("docs/PRODUCTIONISATION_BLUEPRINT.md", blueprint_text),
        ("docs/WALKTHROUGH.md", walkthrough_text),
    ):
        assert "7-Gate Matrix" not in text, f"Stale '7-Gate Matrix' in {doc_name}"
        assert "9 FI" not in text, f"Stale '9 FI' in {doc_name}"

    # 2. Committed REQ-002 & REQ-003 bundles are live PASS with explicit 0s (no N/A in G5)
    for req_id, required_pass_gates in (
        ("REQ-002", ("G1", "G2", "G3", "G4", "G5", "G6", "G7")),
        ("REQ-003", ("G0", "G1", "G2", "G3", "G4", "G5", "G6", "G7")),
    ):
        run_dir = repo_root / "artifacts" / "runs" / req_id
        bundle = json.loads((run_dir / "verification-report.json").read_text(encoding="utf-8"))
        md_text = (run_dir / "verification-report.md").read_text(encoding="utf-8")
        assert bundle["overall_status"] == "PASS", f"{req_id} bundle is not PASS"
        gate_map = {g["gate_id"]: g["status"] for g in bundle["gates"]}
        for gid in required_pass_gates:
            assert gate_map.get(gid) == "PASS", f"{req_id} {gid} must be live PASS (got {gate_map})"
        assert "| N/A |" not in md_text, f"{req_id} G5 table must render explicit 0, not N/A"
        assert "C:\\Users\\" not in md_text, f"Local path leaked in {req_id} verification-report.md"

    dp_md = (repo_root / "artifacts" / "runs" / "REQ-003" / "data-profile.md").read_text(
        encoding="utf-8"
    )
    assert "C:\\Users\\" not in dp_md, "Local path leaked in REQ-003 data-profile.md"

    # 3. Benchmark Cold/Warm averages cited in README.md match committed benchmark_results.csv
    req2_cold, req2_warm = _parse_benchmark_avgs(
        repo_root / "artifacts" / "runs" / "REQ-002" / "benchmark_results.csv"
    )
    m_req2 = re.search(
        r"G4 DAX Benchmark Latency vs\. SLA:\*\* Cold `avg=([0-9.]+)ms`.*?"
        r"Warm `avg=([0-9.]+)ms`",
        readme_text,
    )
    assert m_req2 is not None, "Missing REQ-002 latency line in README.md"
    assert abs(float(m_req2.group(1)) - req2_cold) <= 0.1
    assert abs(float(m_req2.group(2)) - req2_warm) <= 0.1

    req3_cold, req3_warm = _parse_benchmark_avgs(
        repo_root / "artifacts" / "runs" / "REQ-003" / "benchmark_results.csv"
    )
    m_req3 = re.search(
        r"67` live DAX assertions reconciled within `±0\.01` "
        r"\(`Cold avg=([0-9.]+)ms`, `Warm avg=([0-9.]+)ms`\)",
        readme_text,
    )
    assert m_req3 is not None, "Missing REQ-003 latency line in README.md"
    assert abs(float(m_req3.group(1)) - req3_cold) <= 0.1
    assert abs(float(m_req3.group(2)) - req3_warm) <= 0.1
