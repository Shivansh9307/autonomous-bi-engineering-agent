# Verification Evidence Report (REQ-003)

- **Overall Status:** `PASS`
- **Generated At:** `2026-11-27T12:48:08.060712+00:00`
- **Git Branch:** `feat/req-003-messy-finance-ap`
- **Staged Tree SHA:** `66d9d9aa6973a06ca57236cfafedc00a27f45712`

| Gate | Name | Status | Duration (ms) | Summary |
| :--- | :--- | :---: | ---: | :--- |
| G0 | Raw Data Profiling & Staging Reconciliation | `PASS` | 1565 | Profiled 7 raw file(s), reconciled 7 staged table(s) with 0 unresolved defects |
| G1 | Design Contract | `PASS` | 64 | Validated 2 facts, 5 dims, 20 KPIs, 4 RLS roles |
| G2 | PBIP & TMDL Structure | `PASS` | 2575 | PBIP clean and TE2 loaded 8 table(s) |
| G3 | BPA & VertiPaq Audit | `PASS` | 7583 | BPA errors=0, warnings=0, vpax_ok=True |
| G4 | Live DAX Reconciliation & Perf | `PASS` | 52451 | Reconciled 67 DAX assertion(s) within +/-0.01 |
| G5 | Live RLS Impersonation | `PASS` | 21149 | Verified 8 RLS impersonation scenario(s) with zero leakage |
| G6 | Report QA & Desktop Render | `PASS` | 15767 | pbir validate passed (3 screenshot(s)) |
| G7 | Git Governance & Tree Binding | `PASS` | 379 | Branch 'feat/req-003-messy-finance-ap', tree=66d9d9aa69, staged=89 file(s) |

## G0: Raw Data Profiling & Staging Reconciliation
- **Artifacts:** `artifacts/runs/REQ-003/data-profile.json`, `artifacts/runs/REQ-003/data-profile.md`

## G3: BPA & VertiPaq Audit
- **Artifacts:** `artifacts/runs/REQ-003/model.vpax`

## G4: Live DAX Reconciliation & Perf
- **DAX Benchmark Latency vs. SLA:** Cold `avg=17.5ms`, `max_cold_ms=19.0ms` (SLA `<= 1500ms`) | Warm `avg=15.7ms`, `max_warm_ms=20.0ms` (SLA `<= 500ms`)
- **[INFO]** `G4_FUTURE_PERIOD_CHECK_SKIPPED`: 'DimDate'[DateKey] max (20261231) has no dates beyond MAX('FactAPInvoices'[PostingDateKey]) (20261231); future-period check skipped (N/A).
- **Artifacts:** `artifacts/runs/REQ-003/benchmark_results.csv`

## G5: Live RLS Impersonation

| Role | Principal | FactAPInvoices Rows | FactAPBudget Rows | Status |
| :--- | :--- | ---: | ---: | :---: |
| BU_NorthAmerica | (static) | 768 | 1,728 | `PASS` |
| BU_Europe | (static) | 918 | 1,728 | `PASS` |
| BU_APAC | (static) | 875 | 1,728 | `PASS` |
| Dynamic_Approver | <local_user> | N/A | N/A | `PASS` |
| Dynamic_Approver | claire.na@finco.example | 391 | N/A | `PASS` |
| Dynamic_Approver | diego.eu@finco.example | 458 | N/A | `PASS` |
| Dynamic_Approver | priya.apac@finco.example | 440 | N/A | `PASS` |
| Dynamic_Approver | unauthorized.user@finco.example | N/A | N/A | `PASS` |

## G6: Report QA & Desktop Render
- **Artifacts:** `artifacts/runs/REQ-003/screenshots/AP Executive Overview.png`, `artifacts/runs/REQ-003/screenshots/Cost Center & Controls.png`, `artifacts/runs/REQ-003/screenshots/Vendor & Credit Analysis.png`
