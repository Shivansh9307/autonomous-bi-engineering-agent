# Verification Evidence Report (REQ-002)

- **Overall Status:** `PASS`
- **Generated At:** `2026-12-04T16:22:07.155067+00:00`
- **Git Branch:** `evidence/req-003-run`
- **Staged Tree SHA:** `ee223f197ba3d6aadd5db6ef18201c3754e74a27`

| Gate | Name | Status | Duration (ms) | Summary |
| :--- | :--- | :---: | ---: | :--- |
| G0 | Raw Data Profiling & Staging Reconciliation | `SKIP` | 25 | No messy-data staging contract configured; Gate G0 skipped. |
| G1 | Design Contract | `PASS` | 26 | Validated 2 facts, 5 dims, 20 KPIs, 4 RLS roles |
| G2 | PBIP & TMDL Structure | `PASS` | 1548 | PBIP clean and TE2 loaded 8 table(s) |
| G3 | BPA & VertiPaq Audit | `PASS` | 6762 | BPA errors=0, warnings=0, vpax_ok=True |
| G4 | Live DAX Reconciliation & Perf | `PASS` | 49659 | Reconciled 51 DAX assertion(s) within +/-0.01 |
| G5 | Live RLS Impersonation | `PASS` | 14587 | Verified 7 RLS impersonation scenario(s) with zero leakage |
| G6 | Report QA & Desktop Render | `PASS` | 20378 | pbir validate passed (4 screenshot(s)) |
| G7 | Git Governance & Tree Binding | `PASS` | 158 | Branch 'evidence/req-003-run', tree=ee223f197b, staged=1 file(s) |

## G3: BPA & VertiPaq Audit
- **Artifacts:** `artifacts/runs/REQ-002/model.vpax`

## G4: Live DAX Reconciliation & Perf
- **DAX Benchmark Latency vs. SLA:** Cold `avg=7.5ms`, `max_cold_ms=8.0ms` (SLA `<= 1500ms`) | Warm `avg=4.3ms`, `max_warm_ms=5.0ms` (SLA `<= 500ms`)
- **[INFO]** `G4_FUTURE_PERIOD_CHECK_SKIPPED`: 'DimDate'[DateKey] max (20261231) has no dates beyond MAX('FactSales'[DateKey]) (20261231); future-period check skipped (N/A).
- **Artifacts:** `artifacts/runs/REQ-002/benchmark_results.csv`

## G5: Live RLS Impersonation

| Role | Principal | FactSales Rows | FactBudget Rows | Status |
| :--- | :--- | ---: | ---: | :---: |
| Region_NA | (static) | 8,349 | 216 | `PASS` |
| Region_EMEA | (static) | 8,269 | 216 | `PASS` |
| Region_APAC | (static) | 8,382 | 216 | `PASS` |
| Dynamic_SalesRep | <local_user> | 0 | 0 | `PASS` |
| Dynamic_SalesRep | alice.emea@contoso.com | 2,099 | 0 | `PASS` |
| Dynamic_SalesRep | bob.na@contoso.com | 2,051 | 0 | `PASS` |
| Dynamic_SalesRep | unauthorized.user@contoso.com | 0 | 0 | `PASS` |

## G6: Report QA & Desktop Render
- **Artifacts:** `artifacts/runs/REQ-002/screenshots/Customer & Discounts.png`, `artifacts/runs/REQ-002/screenshots/Executive Overview.png`, `artifacts/runs/REQ-002/screenshots/Product Detail.png`, `artifacts/runs/REQ-002/screenshots/Regional Margin Analysis.png`
