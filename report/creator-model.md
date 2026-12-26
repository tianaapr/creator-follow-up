# Creator follow-up | 10 December 2026

Personal exercise with AI assistance. All six brands and 36 visits are fictional. No messages sent.

## Operational decision
For the largest backlog start with Kite (four). For the oldest eligible visit, start with V36 at Vale (21 days). A zero queue does not mean the data is clean. Juniper and Marlow each have one visit to review.

| Brand | Visits | Due | Complete | Wait | Review | Rank |
|---|---:|---:|---:|---:|---:|---:|
| Kite | 6 | 4 | 1 | 1 | 0 | 1 |
| Harbour | 6 | 3 | 1 | 1 | 1 | 2 |
| Cedar | 6 | 2 | 2 | 1 | 1 | 3 |
| Vale | 6 | 2 | 3 | 1 | 0 | 3 |
| Juniper | 6 | 0 | 4 | 1 | 1 | 4 |
| Marlow | 6 | 0 | 3 | 2 | 1 | 4 |
| Total | 36 | 11 | 14 | 7 | 4 | |

## Reproduce the SQL
Run creator.sql in an empty SQLite database. Use one reporting date in Sydney local time. The visit is the unit of analysis. Exclude future events before ROW_NUMBER selects the latest state, using the highest event ID to break ties. Retain visits with no post using a left join. V99 is an unmatched event, excluded from all visit counts. DENSE_RANK prioritises brands by due count.

Inspect decisions, brand_summary, work_queue and unmatched. Compare decisions by visit_id with creator-visits.csv. The 36 decisions were checked against a separate expected list. V01 waits on day six, V02 and V03 qualify on days seven and eight. V04 has two live updates but counts once. V07 was withdrawn. V12 had no live post until the next day. V15 uses event 10 for a timestamp tie. V18 needs review despite a live post.

## Power BI model specification
CreatorLocal.pbip uses two DAX calculated tables. Their embedded rows match the 10 December SQLite snapshot. Brands[Brand] filters Visits[Brand] in one direction. The six measures appear on six cards, alongside a brand chart, a detail table and a decision slicer. The report reads neither live data nor a CSV file.

SQLite matched all 36 expected visit decisions, the six brand summaries and the exception list. Power BI Desktop calculated the two local tables, then processed a manual recalculation. The report displayed 36 visits, 11 due, 14 complete, 4 for review, 38.9% completion and zero differences between DAX decisions and the SQLite snapshot. Seven visits were waiting. The separate audit query is included for repeat testing. Its expected rows were checked against SQLite. This does not verify a live SQL connection, cloud refresh or the original Power Query import.

DAX calculated column for this snapshot

```dax
Decision =
SWITCH ( TRUE(),
    Visits[Confirmed] = 0 || ISBLANK ( Visits[Days] ) || Visits[Days] < 0, "Review",
    Visits[Published] = 1, "Complete",
    Visits[Days] >= 7, "Follow up",
    "Wait"
)
```

Acceptance targets without filters are 36 visits, 11 due, 14 completed, 4 for review, 38.9% completed across all visits and zero differences between Decision and SQL result. A supervisor must resolve review cases before any contact.
