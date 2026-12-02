# Raw Data Profile & Reconciliation Report (REQ-003)

- **Source Path:** `data\finance_ap\raw`
- **Generated At:** `2026-11-27T12:46:27.403783+00:00`
- **Files Profiled:** `7`
- **Defects Detected:** `27`

## 1. Schema Summary

| File | Delimiter | Rows | Columns | Exact Duplicate Rows | Defects |
| :--- | :---: | ---: | ---: | ---: | ---: |
| `DimApprover.csv` | `,` | 9 | 6 | 0 | 1 |
| `DimCostCenter.csv` | `,` | 17 | 6 | 0 | 1 |
| `DimDate.csv` | `,` | 1,096 | 12 | 0 | 0 |
| `DimGLAccount.csv` | `,` | 13 | 5 | 0 | 1 |
| `DimVendor.csv` | `,` | 41 | 7 | 0 | 1 |
| `FactAPBudget.csv` | `,` | 6,912 | 4 | 0 | 2 |
| `FactAPInvoices.csv` | `,` | 3,580 | 20 | 45 | 21 |

## 2. Detected Data Quality Defects

| Severity | Category | File | Column | Count | Summary |
| :---: | :--- | :--- | :--- | ---: | :--- |
| `WARN` | `whitespace_casing` | `DimApprover.csv` | `RoleTitle` | 2 | Column 'RoleTitle' has 2 whitespace defect(s) and 0 casing variant(s). |
| `INFO` | `negative_credit_note` | `DimCostCenter.csv` | `CostCenterKey` | 1 | Column 'CostCenterKey' contains 1 negative/credit-note value(s). |
| `WARN` | `whitespace_casing` | `DimGLAccount.csv` | `GLAccountName` | 2 | Column 'GLAccountName' has 2 whitespace defect(s) and 0 casing variant(s). |
| `WARN` | `whitespace_casing` | `DimVendor.csv` | `VendorName` | 10 | Column 'VendorName' has 10 whitespace defect(s) and 0 casing variant(s). |
| `WARN` | `mixed_date_formats` | `FactAPBudget.csv` | `PostingDate` | 6,912 | Column 'PostingDate' contains mixed/unparsed date formats: ['AMBIGUOUS_SLASH_DATE', 'ISO_YYYY_MM_DD', 'SLASH_YYYY_MM_DD', 'TEXT_MON_DATE'] |
| `WARN` | `stringified_numeric` | `FactAPBudget.csv` | `BudgetAmount` | 1,728 | Column 'BudgetAmount' contains 1728 stringified numeric/currency value(s). |
| `WARN` | `duplicate_rows` | `FactAPInvoices.csv` | - | 45 | 45 exact duplicate row(s) detected. |
| `WARN` | `duplicate_keys` | `FactAPInvoices.csv` | `InvoiceID+LineNumber` | 80 | 80 duplicate business key(s) on (InvoiceID, LineNumber). |
| `WARN` | `mixed_date_formats` | `FactAPInvoices.csv` | `PostingDate` | 3,580 | Column 'PostingDate' contains mixed/unparsed date formats: ['AMBIGUOUS_SLASH_DATE', 'ISO_YYYY_MM_DD', 'SLASH_YYYY_MM_DD', 'TEXT_MON_DATE', 'US_MM_DD_YYYY_SLASH'] |
| `WARN` | `mixed_date_formats` | `FactAPInvoices.csv` | `DueDate` | 3,580 | Column 'DueDate' contains mixed/unparsed date formats: ['AMBIGUOUS_SLASH_DATE', 'ISO_YYYY_MM_DD', 'SLASH_YYYY_MM_DD', 'TEXT_MON_DATE', 'US_MM_DD_YYYY_SLASH'] |
| `WARN` | `null_or_orphan_fk` | `FactAPInvoices.csv` | `VendorKey` | 88 | Key/FK column 'VendorKey' has 88 null/blank value(s). |
| `WARN` | `null_or_orphan_fk` | `FactAPInvoices.csv` | `GLAccountKey` | 87 | Key/FK column 'GLAccountKey' has 87 null/blank value(s). |
| `WARN` | `whitespace_casing` | `FactAPInvoices.csv` | `DocumentType` | 166 | Column 'DocumentType' has 162 whitespace defect(s) and 4 casing variant(s). |
| `WARN` | `whitespace_casing` | `FactAPInvoices.csv` | `PaymentStatus` | 201 | Column 'PaymentStatus' has 195 whitespace defect(s) and 6 casing variant(s). |
| `WARN` | `whitespace_casing` | `FactAPInvoices.csv` | `MatchStatus` | 143 | Column 'MatchStatus' has 137 whitespace defect(s) and 6 casing variant(s). |
| `WARN` | `stringified_numeric` | `FactAPInvoices.csv` | `LineAmount` | 1,777 | Column 'LineAmount' contains 1777 stringified numeric/currency value(s). |
| `INFO` | `negative_credit_note` | `FactAPInvoices.csv` | `LineAmount` | 254 | Column 'LineAmount' contains 254 negative/credit-note value(s). |
| `WARN` | `stringified_numeric` | `FactAPInvoices.csv` | `TaxAmount` | 1,777 | Column 'TaxAmount' contains 1777 stringified numeric/currency value(s). |
| `INFO` | `negative_credit_note` | `FactAPInvoices.csv` | `TaxAmount` | 254 | Column 'TaxAmount' contains 254 negative/credit-note value(s). |
| `WARN` | `stringified_numeric` | `FactAPInvoices.csv` | `NetAmount` | 1,777 | Column 'NetAmount' contains 1777 stringified numeric/currency value(s). |
| `INFO` | `negative_credit_note` | `FactAPInvoices.csv` | `NetAmount` | 254 | Column 'NetAmount' contains 254 negative/credit-note value(s). |
| `WARN` | `stringified_numeric` | `FactAPInvoices.csv` | `InvoiceHeaderTotal` | 1,769 | Column 'InvoiceHeaderTotal' contains 1769 stringified numeric/currency value(s). |
| `INFO` | `negative_credit_note` | `FactAPInvoices.csv` | `InvoiceHeaderTotal` | 254 | Column 'InvoiceHeaderTotal' contains 254 negative/credit-note value(s). |
| `WARN` | `stringified_numeric` | `FactAPInvoices.csv` | `EarlyPayDiscountRate` | 1,179 | Column 'EarlyPayDiscountRate' contains 1179 stringified numeric/currency value(s). |
| `WARN` | `grain_mismatch` | `FactAPInvoices.csv` | `InvoiceHeaderTotal` | 1,257 | Column 'InvoiceHeaderTotal' repeats identical values across 1257 multi-line 'InvoiceID' group(s) (potential header-vs-line grain mismatch). |
| `WARN` | `null_or_orphan_fk` | `FactAPInvoices.csv` | `CostCenterKey` | 88 | Column 'CostCenterKey' has 88 value(s) missing from candidate dimension keys. |
| `WARN` | `null_or_orphan_fk` | `FactAPInvoices.csv` | `ApproverKey` | 87 | Column 'ApproverKey' has 87 value(s) missing from candidate dimension keys. |

## 3. Proposed Kimball Star-Schema Decomposition

| Source File | Proposed Role | Table Name | Candidate Keys | Measures | Dates |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DimApprover.csv` | `dimension` | `DimApprover` | ApproverKey, ApproverCode | - | - |
| `DimCostCenter.csv` | `dimension` | `DimCostCenter` | CostCenterKey, CostCenterCode, EntityCode | CostCenterKey | - |
| `DimDate.csv` | `date_dimension` | `DimDate` | DateKey | - | Date, MonthStart |
| `DimGLAccount.csv` | `dimension` | `DimGLAccount` | GLAccountKey, GLAccountCode | - | - |
| `DimVendor.csv` | `dimension` | `DimVendor` | VendorKey, VendorCode | - | - |
| `FactAPBudget.csv` | `fact` | `FactAPBudget` | CostCenterKey, GLAccountKey | CostCenterKey, BudgetAmount | PostingDate |
| `FactAPInvoices.csv` | `fact` | `FactAPInvoices` | InvoiceID, VendorKey, CostCenterKey, GLAccountKey, ApproverKey | CostCenterKey, Quantity, UnitPrice, LineAmount, TaxAmount, NetAmount, InvoiceHeaderTotal, EarlyPayDiscountRate | PostingDate, DueDate |

## 4. Human-in-the-Loop Policy Questions

| Policy Key | Category | Affected Files | Question | Recommended Default |
| :--- | :--- | :--- | :--- | :--- |
| `whitespace_casing_policy` | `whitespace_casing` | `DimApprover.csv`, `DimGLAccount.csv`, `DimVendor.csv`, `FactAPInvoices.csv` | Leading/trailing whitespace or inconsistent casing exists in attributes. Trim and standardize casing? | Trim leading/trailing whitespace, collapse internal runs, and normalize canonical Title/Upper case. |
| `credit_note_sign_policy` | `negative_credit_note` | `DimCostCenter.csv`, `FactAPInvoices.csv` | Negative values / credit memos were detected in amount columns. Preserve signed amounts or split into Credit Memo measures? | Preserve signed negative amounts and expose dedicated Credit Memo / Net Spend measures. |
| `date_parsing_policy` | `mixed_date_formats` | `FactAPBudget.csv`, `FactAPInvoices.csv` | Mixed or ambiguous date formats (e.g. MM/DD/YYYY vs DD/MM/YYYY) exist. Which locale takes precedence? | Parse explicit ISO/text dates first; disambiguate slash dates using contract locale and output ISO YYYY-MM-DD. |
| `currency_numeric_policy` | `stringified_numeric` | `FactAPBudget.csv`, `FactAPInvoices.csv` | Stringified currency/percent/accounting-parentheses values exist. Normalize to Decimal with accounting parens negative? | Strip currency symbols and commas, convert (amount) to -amount, and cast to Decimal. |
| `deduplication_policy` | `duplicate_rows` | `FactAPInvoices.csv` | Exact duplicate rows were detected. Should staging drop exact duplicates and log them to quarantine? | Drop exact duplicate rows and emit them to quarantine so raw == staged + quarantine. |
| `key_uniqueness_policy` | `duplicate_keys` | `FactAPInvoices.csv` | Duplicate business keys were detected. Keep first, keep latest, or quarantine colliding rows? | Keep deterministic first occurrence and quarantine conflicting duplicates. |
| `orphan_fk_policy` | `null_or_orphan_fk` | `FactAPInvoices.csv` | Null or unmapped foreign keys were detected. Map to an explicit Unknown (-1) dimension member or quarantine? | Route unmapped/null dimension references to an explicit Unknown (-1) surrogate member. |
| `grain_resolution_policy` | `grain_mismatch` | `FactAPInvoices.csv` | Potential grain mismatch (repeated header totals or mixed date grain) was detected. Confirm target fact grain. | Enforce atomic line-item grain for transactional facts and first-of-month DateKey for budget facts. |

## 5. Raw-to-Staged Reconciliation

| Table | Raw Rows | Staged Rows | Quarantine Rows | Row Recon | Status |
| :--- | ---: | ---: | ---: | :---: | :---: |
| `FactAPInvoices` | 3,580 | 3,500 | 80 | `OK` | `PASS` |
| `FactAPBudget` | 6,912 | 6,912 | 0 | `OK` | `PASS` |
| `DimDate` | 1,096 | 1,096 | 0 | `OK` | `PASS` |
| `DimVendor` | 41 | 41 | 0 | `OK` | `PASS` |
| `DimCostCenter` | 17 | 17 | 0 | `OK` | `PASS` |
| `DimGLAccount` | 13 | 13 | 0 | `OK` | `PASS` |
| `DimApprover` | 9 | 9 | 0 | `OK` | `PASS` |

### Financial Reconciliation: `FactAPInvoices`

| Column | Raw Total | Staged Total | Quarantine Total | Diff | Status |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `LineAmount` | 32246800.78 | 31562978.69 | 683822.09 | 0.00 | `PASS` |
| `TaxAmount` | 1986744.34 | 1944912.15 | 41832.19 | 0.00 | `PASS` |
| `NetAmount` | 34233545.12 | 33507890.84 | 725654.28 | 0.00 | `PASS` |

### Financial Reconciliation: `FactAPBudget`

| Column | Raw Total | Staged Total | Quarantine Total | Diff | Status |
| :--- | ---: | ---: | ---: | ---: | :---: |
| `BudgetAmount` | 70556530.15 | 70556530.15 | 0 | 0.00 | `PASS` |
