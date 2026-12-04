# Verification Evidence Report (REQ-003)

- **Overall Status:** `PASS`
- **Generated At:** `2026-12-04T16:24:58.059758+00:00`
- **Git Branch:** `evidence/req-003-run`
- **Staged Tree SHA:** `ee223f197ba3d6aadd5db6ef18201c3754e74a27`

| Gate | Name | Status | Duration (ms) | Summary |
| :--- | :--- | :---: | ---: | :--- |
| G0 | Raw Data Profiling & Staging Reconciliation | `PASS` | 908 | Profiled 7 raw file(s), reconciled 7 staged table(s) with 0 unresolved defects |
| G1 | Design Contract | `PASS` | 37 | Validated 2 facts, 5 dims, 20 KPIs, 4 RLS roles |
| G2 | PBIP & TMDL Structure | `PASS` | 1499 | PBIP clean and TE2 loaded 8 table(s) |
| G3 | BPA & VertiPaq Audit | `PASS` | 6225 | BPA errors=0, warnings=0, vpax_ok=True |
| G4 | Live DAX Reconciliation & Perf | `PASS` | 38254 | Reconciled 67 DAX assertion(s) within +/-0.01 |
| G5 | Live RLS Impersonation | `PASS` | 16212 | Verified 8 RLS impersonation scenario(s) with zero leakage |
| G6 | Report QA & Desktop Render | `PASS` | 14685 | pbir validate passed (3 screenshot(s)) |
| G7 | Git Governance & Tree Binding | `PASS` | 159 | Branch 'evidence/req-003-run', tree=ee223f197b, staged=1 file(s) |

## G0: Raw Data Profiling & Staging Reconciliation
- **Artifacts:** `artifacts/runs/REQ-003/data-profile.json`, `artifacts/runs/REQ-003/data-profile.md`

## G3: BPA & VertiPaq Audit
- **Artifacts:** `artifacts/runs/REQ-003/model.vpax`

## G4: Live DAX Reconciliation & Perf
- **DAX Benchmark Latency vs. SLA:** Cold `avg=7.5ms`, `max_cold_ms=9.0ms` (SLA `<= 1500ms`) | Warm `avg=7.3ms`, `max_warm_ms=10.0ms` (SLA `<= 500ms`)
- **[INFO]** `G4_FUTURE_PERIOD_CHECK_SKIPPED`: 'DimDate'[DateKey] max (20261231) has no dates beyond MAX('FactAPInvoices'[PostingDateKey]) (20261231); future-period check skipped (N/A).
- **Artifacts:** `artifacts/runs/REQ-003/benchmark_results.csv`

## G5: Live RLS Impersonation

| Role | Principal | FactAPInvoices Rows | FactAPBudget Rows | Status |
| :--- | :--- | ---: | ---: | :---: |
| BU_NorthAmerica | (static) | 768 | 1,728 | `PASS` |
| BU_Europe | (static) | 918 | 1,728 | `PASS` |
| BU_APAC | (static) | 875 | 1,728 | `PASS` |
| Dynamic_Approver | <local_user> | 0 | 0 | `PASS` |
| Dynamic_Approver | claire.na@finco.example | 391 | 0 | `PASS` |
| Dynamic_Approver | diego.eu@finco.example | 458 | 0 | `PASS` |
| Dynamic_Approver | priya.apac@finco.example | 440 | 0 | `PASS` |
| Dynamic_Approver | unauthorized.user@finco.example | 0 | 0 | `PASS` |

## G6: Report QA & Desktop Render
- **Artifacts:** `artifacts/runs/REQ-003/screenshots/AP Executive Overview.png`, `artifacts/runs/REQ-003/screenshots/Cost Center & Controls.png`, `artifacts/runs/REQ-003/screenshots/Vendor & Credit Analysis.png`
