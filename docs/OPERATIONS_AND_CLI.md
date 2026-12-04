# Operations, Verification Matrix & CLI Reference

This guide holds the operational reference, 8-gate specification, model inventory, finance safeguards, CI guardrails, and IP attribution for the **Autonomous BI Engineering Agent System**. For the executive overview and verified commercial insights, see [README.md](../README.md).

## 8-Gate Verification Matrix

| Gate | Name | Tooling & Checks | Pass Criteria | Mode |
| :--- | :--- | :--- | :--- | :--- |
| **G0** | Raw Data Profiling & Staging Reconciliation | `bi_agent.gates.g0_data_profiling` (`profile-data` / `verify-data`) | `0` unresolved policy questions; `raw == staged + quarantine`; `±0.01` Decimal financial conservation; clean ISO dates & FK integrity | CI & Local (`SKIP` when disabled) |
| **G1** | Design Contract | `bi_agent.schemas` (Pydantic v2) | Valid `1:*` `Single` star schema, grain, KPI specs, declarative verification checks, and multi-fact fail-closed RLS coverage | CI & Local |
| **G2** | PBIP & TMDL Structure | `validate_pbip.py` + `TabularEditor.exe` TMDL load | `0` PBIP errors and clean TE2 TMDL parse | CI & Local |
| **G3** | BPA & VertiPaq Audit | `TabularEditor.exe -A config/bpa/enterprise-rules.json -G` + `dscmd vpax` | `0` BPA Error violations (`15` enterprise rules); VPAX telemetry exported when online | Offline BPA in CI; +VPAX Live |
| **G4** | Live DAX Reconciliation & Perf | ADOMD.NET (`scripts/pbid/run_dax_impersonated.ps1`) + `dscmd benchmark` | All contracted DAX assertions within `±0.01` (`REQ-002`: `51`, `REQ-003`: `67` incl. accounting tie-outs, cross-grain blank, no-actuals); cold `<=1500ms`, warm `<=500ms` | Live Desktop (`SKIP` in `--offline`) |
| **G5** | Live RLS Impersonation | Offline TMDL RLS audit (`--offline`) + ADOMD.NET `Roles` / `EffectiveUserName` / `CustomData` | Zero cross-fact leaks across all contracted facts (`REQ-002`: `7` scenarios, `REQ-003`: `8` scenarios); explicit `0` rows for denied facts, unauthorized & `<local_user>` | Offline Contract Audit in CI; +Live ADOMD |
| **G6** | Report QA & Desktop Render | `pbir validate [--all]` + `pbir desktop refresh -m` + `pbir desktop screenshot --all` | Exit `0` validation; Desktop refresh & non-empty page PNGs inspected when online | Offline `pbir validate` in CI; +PNGs Live |
| **G7** | Git Governance & Tree Binding | `git write-tree` + `bi_agent.adapters.git_adapter` | Evidence `git_tree_sha` matches staged index SHA; Conventional Commit & branch guard | CI & Local |

## Delivered Showcases (`pbi/EnterpriseSales` & `pbi/CorporateFinanceAP`)

### Commercial Finance (`pbi/EnterpriseSales` — `REQ-001` & `REQ-002`)
- **Semantic Model ([`pbi/EnterpriseSales/EnterpriseSales.pbip`](../pbi/EnterpriseSales/EnterpriseSales.pbip)):**
  - `8` tables (`DimDate`, `DimProduct`, `DimStore`, `DimCustomer`, `DimSalesRep`, `FactSales`, `FactBudget`, `_Measures`)
  - `7` `1:*` `Single`-direction relationships (`FactSales` 5-dim star + `FactBudget` 2-dim conformance)
  - `3` hierarchies (`Calendar Hierarchy`, `Product Hierarchy`, `Geography Hierarchy`) and `DimDate` marked as date table (`Date`)
  - `20` documented KPIs across `5` display folders (`01 Revenue & Margin`, `02 Time Intelligence`, `03 Budget & Variance`, `04 KPI & Formatting`, `05 Customer Analytics`)
  - `4` fail-closed RLS roles (`Region_NA`, `Region_EMEA`, `Region_APAC`, `Dynamic_SalesRep`)
- **PBIR Report (`pbi/EnterpriseSales/EnterpriseSales.Report/`):**
  - `4` pages (`Executive Overview`, `Regional Margin Analysis`, `Product Detail`, `Customer & Discounts`) with `44` visuals built exclusively via `pbir` CLI

### Corporate Finance / AP Spend (`pbi/CorporateFinanceAP` — `REQ-003`)
- **Semantic Model ([`pbi/CorporateFinanceAP/CorporateFinanceAP.pbip`](../pbi/CorporateFinanceAP/CorporateFinanceAP.pbip)):**
  - `8` tables (`DimDate`, `DimVendor`, `DimCostCenter`, `DimGLAccount`, `DimApprover`, `FactAPInvoices`, `FactAPBudget`, `_Measures`) sourced from Gate `G0` staged ERP extracts (`data/finance_ap/staged/`)
  - `8` `1:*` `Single`-direction relationships (`FactAPInvoices` 5-dim star + `FactAPBudget` 3-dim conformance) and `4` hierarchies (`Calendar Hierarchy`, `Vendor Hierarchy`, `Organization Hierarchy`, `GL Hierarchy`)
  - `20` documented KPIs across `4` display folders (`01 AP Spend & Credits`, `02 Time Intelligence`, `03 Budget & Variance`, `04 Payment & Controls`)
  - `4` fail-closed RLS roles (`BU_NorthAmerica`, `BU_Europe`, `BU_APAC`, `Dynamic_Approver` with `tablePermission FactAPBudget = FALSE ()`)
- **PBIR Report (`pbi/CorporateFinanceAP/CorporateFinanceAP.Report/`):**
  - `3` pages (`AP Executive Overview`, `Vendor & Credit Analysis`, `Cost Center & Controls`) with `24` visuals built exclusively via `pbir` CLI

## Finance Modeling Safeguards

- **Multi-Fact Fail-Closed RLS (`Dynamic_SalesRep` -> `FactBudget` Deny):** `Dynamic_SalesRep` filters `DimSalesRep` by UPN and explicitly sets `tablePermission FactBudget = FALSE ()` so sales representatives and unauthorized principals see `0` rows across both `FactSales` and `FactBudget`. Enforced offline by `G1` + `G5` (`--offline`) and empirically by live ADOMD Gate `G5`. See [ADR-0006](adr/0006-customdata-rls-testing-shim-and-service-hardening.md) for the mandatory pre-publish rule stripping `CUSTOMDATA()` precedence before Power BI Service / Fabric deployment.
- **Cross-Grain Budget Suppression:** `[Budget Revenue]` uses `ISCROSSFILTERED('DimProduct') || ISCROSSFILTERED('DimCustomer') || ISCROSSFILTERED('DimSalesRep')` to return `BLANK()` below `DimDate`/`DimStore` grain, preventing misleading store-budget repetition.
- **Blank-Safe Variance & Attainment Status:** `[Budget Variance]` returns `BLANK()` unless both `[Total Revenue]` and `[Budget Revenue]` are non-blank, and `[Budget Attainment Status]` distinguishes `"No Budget"` (`ISBLANK(_Budget) || _Budget = 0`) from `"No Actuals"` (`ISBLANK(_Actual)`).
- **Actuals-Cutoff Time Intelligence:** `[Revenue YoY]` requires both current and prior revenue to be non-blank; `[Revenue YTD]` suppresses periods past `MAX('FactSales'[DateKey])`; `[Revenue Rolling 3M]` suppresses past actuals and clamps its `DATESINPERIOD` anchor date to `MIN(MAX('DimDate'[Date]), _LastActualDate)`.
- **Accounting Tie-Out Assertions (Gate `G4`):** Reconciles `[Total Revenue] = [Gross Revenue] - [Total Discount]` within `±0.01` alongside cross-grain `BLANK()` checks and `"No Actuals"` / `"No Budget"` status assertions.

## Prerequisites & Quickstart

- **OS:** Windows 11 (for Power BI Desktop / ADOMD / `dscmd` live gates `G3` VPAX, `G4`, `G5`, `G6` screenshots; offline CI gates run on `ubuntu-latest` + `windows-latest`)
- **Toolchain:** Python `>=3.12`, [`uv`](https://docs.astral.sh/uv/), Git, [`pbir-cli`](../.agents/skills/pbir-cli/SKILL.md), Tabular Editor 2 (`TabularEditor.exe`), DAX Studio (`dscmd.exe` + `Microsoft.AnalysisServices.AdomdClient.dll`), Power BI Desktop + `powerbi-modeling-mcp`

```powershell
uv sync --group dev
uv run bi-agent doctor
uv run python scripts/generate_sample_data.py
```

> **Local Power BI Desktop Refresh Note:** Each `.SemanticModel/definition/expressions.tmdl` defines a `DataFolder` Power Query parameter pointing to local CSVs (`data/raw` or `data/finance_ap/staged`). Contributors cloning the repository to a different directory should update `DataFolder` in Power BI Desktop (Transform Data → Edit Parameters) before running a live Desktop data refresh.

## CLI & `workflows/bi_delivery` Reference

```powershell
# Toolchain diagnostics
uv run bi-agent doctor [--json]

# Gate G0 messy flat-file profiling & raw-to-staged reconciliation
uv run bi-agent profile-data <raw_path> [--req-id REQ-XXX] [--output-dir artifacts/runs/REQ-XXX]
uv run bi-agent verify-data requirements/<REQ>.yaml [--json]

# Individual contract-driven gates
uv run bi-agent verify-design requirements/REQ-002-customer-discount-analytics.yaml
uv run bi-agent verify-model [--requirement requirements/REQ-002-customer-discount-analytics.yaml] [--offline]
uv run bi-agent verify-dax --requirement requirements/REQ-002-customer-discount-analytics.yaml
uv run bi-agent verify-rls --requirement requirements/REQ-002-customer-discount-analytics.yaml [--offline]
uv run bi-agent verify-report [--requirement requirements/REQ-002-customer-discount-analytics.yaml] [--offline]

# Full 8-gate (G0-G7) evidence bundle (live Desktop or --offline for CI/headless)
uv run bi-agent verify-all --req-id REQ-002 --requirement requirements/REQ-002-customer-discount-analytics.yaml [--offline]

# Evidence-gated commit (requires staged tree SHA match in verification-report.json)
uv run bi-agent git-commit --evidence artifacts/runs/REQ-002/verification-report.json -m "feat(REQ-002): deliver verified BI requirement"
```

Multi-agent orchestration lives in [`workflows/bi_delivery/`](../workflows/bi_delivery/workflow.py) (`workflow.json` + `workflow.py`) with two modes:
- `audit` (default): Runs Gates `G0` + `G1` plus parallel specialist `research` auditors (`Model & DAX Hygiene Auditor` and `Report & Governance Auditor`) without mutating files.
- `deliver`: Runs `G0` + `G1`, model/RLS delivery, PBIR report delivery, parallel specialist audits, `G0`–`G7` verification, and optional `bi-agent git-commit`.

## Testing, Guardrails & CI

```powershell
uv run ruff check --no-cache src tests scripts
uv run pytest tests/unit -p no:cacheprovider -v
uv run pytest tests/fault_injection -p no:cacheprovider -v
```

- **Runtime Guardrails:** [`.agents/hooks.json`](../.agents/hooks.json) enforces [`pre_tool_guard.py`](../src/bi_agent/hooks/pre_tool_guard.py) (blocking direct writes to `*.Report/definition/**/*.json` and unverified `git commit` calls) and [`post_tool_audit.py`](../src/bi_agent/hooks/post_tool_audit.py).
- **GitHub Actions CI:** [`.github/workflows/bi-ci.yml`](../.github/workflows/bi-ci.yml) runs `ruff`, `pytest tests/unit`, `G0` (`bi-agent verify-data` for `REQ-003`), and `G1` (`REQ-001`, `REQ-002`, `REQ-003`) on `ubuntu-latest`, plus `pbir-cli`, Tabular Editor 2 Portable, `bi-agent verify-all --offline` (`REQ-001`, `REQ-002`, & `REQ-003`), and `pytest tests/fault_injection` (`11` tests) on `windows-latest`.

## Authored IP vs. Vendored Skills

| Layer | Paths | Provenance | Purpose |
| :--- | :--- | :--- | :--- |
| Verification Engine & CLI | [`src/bi_agent/`](../src/bi_agent/cli.py), [`scripts/`](../scripts/generate_sample_data.py) | **Authored IP** | Pydantic v2 contracts, domain-agnostic `GroundTruthDataset`, 6 adapters, Gates `G0`–`G7`, PreToolUse/PostToolUse hooks |
| Multi-Agent Orchestrator | [`workflows/bi_delivery/`](../workflows/bi_delivery/workflow.py) | **Authored IP** | `run_workflow` staged `audit` and `deliver` pipeline with parallel specialist auditors |
| Enterprise Governance & Rules | [`.agents/rules/`](../.agents/rules/bi-verification-gate.md), [`.agents/hooks.json`](../.agents/hooks.json), [`config/bpa/`](../config/bpa/enterprise-rules.json), [`.github/workflows/bi-ci.yml`](../.github/workflows/bi-ci.yml) | **Authored IP** | Tool cascade, PBIR CLI exclusivity, 15 CRLF TE2 BPA rules, offline CI pipeline |
| Test Suites & ADRs | [`tests/`](../tests/fault_injection/test_fault_injection.py), [`docs/adr/`](adr/README.md), [`requirements/`](../requirements/REQ-002-customer-discount-analytics.yaml) | **Authored IP** | `45` unit tests, `11` fail-closed fault-injection tests, `7` ADRs, declarative YAML contracts (`REQ-001`–`REQ-003`) |
| Showcase PBIPs & Reports | [`pbi/EnterpriseSales/`](../pbi/EnterpriseSales/EnterpriseSales.pbip), [`pbi/CorporateFinanceAP/`](../pbi/CorporateFinanceAP/CorporateFinanceAP.pbip) | **Authored IP** | Commercial Finance (`8` tables, `20` KPIs, `4` roles, `4` pages / `44` visuals) & Messy Corporate AP Spend (`8` tables, `20` KPIs, `4` roles, `3` pages / `24` visuals) |
| Custom BI Engineering Skills | [`bi-data-profiling`](../.agents/skills/bi-data-profiling/SKILL.md), [`bi-dimensional-modeling`](../.agents/skills/bi-dimensional-modeling/SKILL.md), [`bi-dax-and-rls-engineering`](../.agents/skills/bi-dax-and-rls-engineering/SKILL.md) | **Authored IP** | Repo-specific Gate `G0` profiling, Kimball contract, DAX hygiene, and fail-closed RLS standards |
| Power BI / Fabric Ecosystem Skills | `.agents/skills/{connect-pbid, create-pbi-report, dax, lineage-analysis, modifying-theme-json, organize-semantic-model, pbi-report-design, pbip, pbir-cli, pbir-format, power-query, refresh-semantic-model, review-report, semantic-model, tmdl}` | **Vendored / Third-Party Skills** | Reusable Power BI Desktop, `pbir-cli`, Tabular Editor, DAX, Power Query, and TMDL reference skills (marked `linguist-vendored` in [`.gitattributes`](../.gitattributes)) |
