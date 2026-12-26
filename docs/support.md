# Release and support notes

## Incident D01 · Duplicate reporting dates

**High impact on reporting · resolved in the supplied SQL · BR07 / T20–T24**

The original primary key distinguished dates but allowed multiple different dates. Every visit was cross joined to each date. Adding 11 December while retaining 10 December produced 72 rows for only 36 distinct visits. This could duplicate reminders and corrupt counts. No reminders were sent.

Reproduce in a disposable database with the original definition `CREATE TABLE snapshot(as_of TEXT PRIMARY KEY)`. After loading the fixture, run the following statements.

```sql
INSERT INTO snapshot VALUES ('2026-12-11');
SELECT COUNT(*), COUNT(DISTINCT visit_id) FROM decisions;
```

The revised SQL permits only one row, blocks deletion and rejects non-calendar dates. A second insert now raises an integrity error. Use an update for a new cut-off. The following rehearsal leaves the original intact.

```sql
BEGIN;
UPDATE snapshot SET as_of='2026-12-11';
SELECT visit_id, action FROM decisions WHERE visit_id IN ('V01','V12','V29');
ROLLBACK;
```

On 11 December V01 and V29 qualify and V12 is complete. Totals become 12 due, 15 complete, five waiting and four held. Rollback restores the 10 December decisions. If an existing source already contains multiple dates, quarantine it, confirm the intended cut-off with the supervisor and rebuild from a clean copy. Do not delete dates by guessing.

## Incident D02 · Import failure in Desktop

**High impact on the original report · mitigated · BR08 / U05**

An earlier Power Query import raised a null-reference error. The original cause remains unresolved. The demonstration uses local DAX tables and six measures. Recalculation showed 36 visits and zero classification differences. No live connection or service schedule was tested. The original import path is outside this release.

## Repeat the local build

Use Python 3.9+ with SQLite 3.25+ and the supplied simulation only. From the project root run the commands below. Each build creates a new folder. Select a different output base with `--out` to repeat a date.

```sh
python3 -B tests/acceptance.py
python3 -B tests/refresh_test.py
python3 -B tests/watch_test.py
python3 -B refresh.py --date 2026-12-11
```

The last command generates runs/2026-12-11/CreatorRun.pbip, its report, semantic model, date-specific DAX audit, four CSV files and totals.json. Open the entire project in Windows Power BI Desktop, clear selections and refresh. The HTML demo and CreatorLocal.pbip remain on 10 December. The generated audit compares against the corresponding SQL extract. It cannot independently validate an erroneous SQL rule. The fixed baseline and boundary tests address that risk.

**Optional monitoring** — run `python3 -B refresh.py --date 2026-12-10 --watch` in a disposable copy. While it is running, changes to report/creator.sql produce a separate local project per SQL revision. Test with an additional fictional live event for V02 dated 10 December. The new due count should be 10. Invalid SQL must leave the previous output untouched. Press Ctrl+C to stop. No background service is installed. Reopen the new project to view changed data. An open report does not reload automatically.

## Operational handover

1. Compare the source date, unique visit count, unmatched events and brand totals before sharing a queue. Check the four held visits separately.
2. In Desktop clear filters, check the active project date and verify the six cards. If there is an external-change warning, keep the old project intact and open a clean build in a short local Windows path.
3. For a DAX audit, open a new query, replace the default example with the entire matching CreatorOps-Audit.dax file and run it. Expect PASS, six brands and two empty exception sets. Never combine a new extract with the old audit.
4. If a row differs, hold the affected output, record the visit, event ID, reporting date and filters, and check the rule order and relationship. Escalate data corrections to operations and refresh defects to reporting support.
5. Restore the last verified project and CSV set together. Rerun the failing case, all regression tests and the Desktop checks. Ask the responsible owner to document a release decision before operational use.
