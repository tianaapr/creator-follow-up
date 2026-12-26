# 02 · Proposed pilot schedule

**11–22 January 2027 · Sydney weekdays · Planning example only**

Week 1 prepares the evidence. Week 2 tests behaviour. The dates are proposed and do not start the Jira sprint. All dates below are inclusive.

```mermaid
gantt
    title Booking calendar pilot · proposal
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    todayMarker off
    excludes weekends
    section Prepare
    W1 Scope and owners      :w1, 2027-01-11, 1d
    W2 Replay the baseline   :w2, 2027-01-12, 2d
    W3 Prepare staging       :w3, 2027-01-12, 4d
    W4 Confirm the test pack :w4, 2027-01-14, 2d
    section Prove
    W5 Replay and move       :w5, 2027-01-18, 2d
    W6 Observe a sync cycle  :w6, 2027-01-20, 1d
    W7 Venue acceptance      :w7, 2027-01-21, 1d
    W8 Decision and handover :w8, 2027-01-22, 1d
```

| Work | January | Depends on | Effort | Exit evidence |
|---|---|---|---:|---|
| W1 | 11 | Sponsor agrees | 2 h | Roles, reporting window and rollback owner |
| W2 | 12–13 | W1 | 5 h | 24 bookings reconciled against 19 events |
| W3 | 12–15 | W1 | 7 h | Isolated staging, stable identifiers and safe reset confirmed |
| W4 | 14–15 | W2 | 4 h | T01–T07, expected exceptions and restore point |
| W5 | 18–19 | W3 and W4 | 8 h | Retry and move transaction evidence |
| W6 | 20 | W5 | 4 h | One scheduled cycle with no exceptions or orphans |
| W7 | 21 | W6 | 4 h | Witnessed venue scenarios and recorded response |
| W8 | 22 | W7 | 2 h | Change decision, unresolved actions and handover |

36 planned hours plus 4 reserve hours. [Editable work plan](schedule.csv) · [Ownership](04-raci.csv)

**If W3 misses Friday 15 January**, continue offline review and keep W5 blocked. A Monday 18 January handover moves W5 to 19–20 January, W6 to 21 January, W7 to 22 January and W8 to Monday 25 January, subject to rebooking. Reserve hours cannot replace an observed sync cycle.

The RACI file assigns one accountable owner (A) and at least one responsible contributor (R) per deliverable. C means consulted before the decision and I means informed afterwards. The integration lead owns the staging result. The change owner alone decides on release.
