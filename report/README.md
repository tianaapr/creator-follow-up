# Creator follow-up | 10 December 2026

A personal, AI-assisted exercise using fictional records. No messages are sent.

## Start here

Extract the complete folder. Open dashboard.html for the offline SQL results. To see the Power BI version, open CreatorLocal.pbip in Windows Power BI Desktop. Leave CreatorOps.Report and CreatorOps.SemanticModel beside it. The model uses DAX DATATABLE instead of the earlier Power Query import. Refresh recalculates the same snapshot. Changes to CSVs or SQL do not flow into either view automatically.

## What was verified

SQLite matched all 36 expected visit decisions, the six brand summaries and the exception list. Power BI Desktop calculated the two local tables, then processed a manual recalculation. The report displayed 36 visits, 11 due, 14 complete, 4 for review, 38.9% completion and zero differences between DAX decisions and the SQLite snapshot. Seven visits were waiting. The separate audit query is included for repeat testing. Its expected rows were checked against SQLite. This does not verify a live SQL connection, cloud refresh or the original Power Query import.

## Recheck the report

1. Open Home > Refresh. Clear all selections. Compare the six cards with 36 visits, 11 due, 14 complete, 4 to review, 38.9% complete, 0 SQL differences. A blank card does not count as zero.
2. In DAX query view start a new query and replace the sample with the full contents of CreatorOps.SemanticModel/DAXQueries/CreatorOps-Audit.dax. Run the whole query. Compare the six brand rows with brands.csv. PASS requires 36 unique IDs, all four decisions, the six brand summaries and the totals to match. The last two tables must be empty. check.dax is a shorter alternative for the brand totals alone.
3. Select Kite in the brand chart. Check 4 due from 6 visits. Clear the selection and check Juniper, which has 0 due and 1 review. In Power BI the decision slicer affects the metrics, while the offline Queue control filters the list only.
4. If Desktop shows an external change warning, reopen an untouched extraction in a short Windows local path. Do not overwrite your work. Capture the first error if it recurs.

## Reproduce SQLite results

Run python3 -B check_results.py --verify in this folder. This is a local, read-only check of the supplied files using an in-memory database. It does not run DAX. To explore the logic manually, run creator.sql in an empty SQLite database. See creator-model.md for the business rules and the difference between a removed post and a visit that needs review.
