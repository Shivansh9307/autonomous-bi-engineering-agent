# Verification Evidence Report (REQ-001)

- **Overall Status:** `PASS`
- **Generated At:** `2026-11-26T23:13:18.285261+00:00`
- **Git Branch:** `feat/v2-domain-agnostic-pipeline`
- **Staged Tree SHA:** `3a3c447796b66f3f2eb911a68afb02aed560d785`

| Gate | Name | Status | Duration (ms) | Summary |
| :--- | :--- | :---: | ---: | :--- |
| G0 | Raw Data Profiling & Staging Reconciliation | `SKIP` | 43 | No messy-data staging contract configured; Gate G0 skipped. |
| G1 | Design Contract | `PASS` | 43 | Validated 2 facts, 5 dims, 16 KPIs, 3 RLS roles |
| G2 | PBIP & TMDL Structure | `PASS` | 2572 | PBIP clean and TE2 loaded 8 table(s) |
| G3 | BPA & VertiPaq Audit | `PASS` | 2017 | BPA errors=0, warnings=0 |
| G4 | Live DAX Reconciliation & Perf | `SKIP` | 0 | Skipped in --offline mode (requires live Power BI Desktop engine) |
| G5 | Live RLS Impersonation | `SKIP` | 47 | Offline RLS contract audit passed (3 role(s), 0 cross-fact leaks); live ADOMD impersonation skipped |
| G6 | Report QA & Desktop Render | `PASS` | 2732 | pbir validate passed (0 screenshot(s)) |
| G7 | Git Governance & Tree Binding | `PASS` | 303 | Branch 'feat/v2-domain-agnostic-pipeline', tree=3a3c447796, staged=41 file(s) |
