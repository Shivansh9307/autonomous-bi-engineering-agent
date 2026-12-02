# Verification Evidence Report (REQ-002)

- **Overall Status:** `PASS`
- **Generated At:** `2026-11-27T00:11:48.613607+00:00`
- **Git Branch:** `feat/v2-domain-agnostic-pipeline`
- **Staged Tree SHA:** `8cf922c6c5efb4917bacd89cd5944ac3a3c44d28`

| Gate | Name | Status | Duration (ms) | Summary |
| :--- | :--- | :---: | ---: | :--- |
| G0 | Raw Data Profiling & Staging Reconciliation | `SKIP` | 50 | No messy-data staging contract configured; Gate G0 skipped. |
| G1 | Design Contract | `PASS` | 50 | Validated 2 facts, 5 dims, 20 KPIs, 4 RLS roles |
| G2 | PBIP & TMDL Structure | `PASS` | 2588 | PBIP clean and TE2 loaded 8 table(s) |
| G3 | BPA & VertiPaq Audit | `PASS` | 2078 | BPA errors=0, warnings=0 |
| G4 | Live DAX Reconciliation & Perf | `SKIP` | 0 | Skipped in --offline mode (requires live Power BI Desktop engine) |
| G5 | Live RLS Impersonation | `SKIP` | 64 | Offline RLS contract audit passed (4 role(s), 0 cross-fact leaks); live ADOMD impersonation skipped |
| G6 | Report QA & Desktop Render | `PASS` | 2819 | pbir validate passed (0 screenshot(s)) |
| G7 | Git Governance & Tree Binding | `PASS` | 375 | Branch 'feat/v2-domain-agnostic-pipeline', tree=8cf922c6c5, staged=1 file(s) |
