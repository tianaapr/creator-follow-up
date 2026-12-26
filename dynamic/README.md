# Creator follow-up | One Power BI project, changing data

A coordinator opens the same report each day. Two visits become due and one waiting visit now has a live post. Which three visits changed?

## Reproduce on Windows

1. Extract the repository to a short local path. Keep CreatorDynamic.pbip and its two project folders together. Use a disposable Windows lab with Power BI Desktop and project support enabled.
2. Run **Day10.cmd**. It places the fictional extract at `C:\Users\Public\Documents\CreatorOpsLab\visits.csv`. The two launchers replace the lab feed in that shared folder. Use only fictional data there.
3. Open **CreatorDynamic.pbip** and choose **Home → Refresh**. Check the date and totals with no filters. Select a decision to narrow the table, then clear the selection.
4. Leave the report open. Run **Day11.cmd** and refresh the same report. Check V01, V29 and V12. For rollback, run **Day10.cmd** again and refresh. No change to the project definition is required.
5. If the date stays unchanged, confirm the source file and refresh status. Stop if SQL differences is non-zero or if the expected date is missing. A stale cached report cannot authorise reminders.

| Sydney cut-off | Visits | Due | Complete | Wait | Review | Completion | SQL differences expected |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10 Dec 2026 | 36 | 11 | 14 | 7 | 4 | 38.9% | 0 |
| 11 Dec 2026 | 36 | 12 | 15 | 5 | 4 | 41.7% | 0 |

V01 and V29 reach day seven. V12 has a live post on 11 December. Matching the total of 36 alone would miss all three changes.

## Generate another reporting date

From the repository root run `python -B dynamic/feed.py 2026-12-12` on Windows, then refresh. For the current Sydney date use `today` with timezone data installed. Other operating systems default to dynamic/runs/visits.csv. Use `--output` for a different file and update the Power Query source to match.

[SQLite](../report/creator.sql) ranks publication events by time and ID, quarantines unmatched records and writes one row per visit through [feed.py](feed.py). The script replaces the feed only after the extract is ready. Power Query imports the CSV and checks for duplicate IDs, mixed dates and invalid flags. DAX computes decisions and compares them with the SQL result. The seven cards, bar chart, slicer and detail table all use the same visit table.

Run `python -B dynamic/test.py` to regenerate both feeds and a rollback, compare each decision, check visual references and reject an impossible date. This test does not run Power BI. The [fixed report](../report/README.md) is separate. Neither version connects to a production database or uses a cloud schedule.

## Automated Windows check

The [Windows job](../.github/workflows/lab.yml) runs both launchers and restores day 10. [PQTest](check-query.ps1) reads the M expression from the project. For this isolated test it packages the staged CSV as a connector resource and substitutes only the file reader. It checks the reporting date, row count and decision totals using the Microsoft Power Query engine. This check excludes Desktop file permissions, DAX execution and visual rendering.
