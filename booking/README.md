# Can the venue trust its calendar?

**Project support case study · Decision on 27 December 2026 · HOLD**

Nineteen confirmed bookings and nineteen calendar entries look reassuring. Two missing invoice bookings, a stale cancellation and an extra copy cancel out in the totals. Another booking sits in the wrong time slot. A coordinator who trusts the count risks offering a reserved room twice.

This AI-assisted exercise uses fictional February bookings. I checked the records by ID, linked the five exceptions to four defects and separated the decision to finish the analysis from the decision to release the integration. The [Jira practice sprint](08-sprint.md) closed with five completed items and four defects returned to the backlog.

| What would you bring to the meeting? | Where to look |
|---|---|
| Why do this and what would success mean? | [01 · Charter](01-charter.md) |
| What can slip if the test environment is late? | [02 · Schedule and Gantt](02-schedule.md) |
| Which risks and dependencies need attention? | [03 · RAID log](03-raid.csv) |
| Who does the work and who signs off? | [04 · RACI matrix](04-raci.csv) |
| What does the sponsor need this week? | [05 · Weekly status](05-status.md) |
| Can we release after correcting five rows? | [06 · Change control](06-change.md) |
| What closes and what stays open? | [07 · Closure and handover](07-closure.md) |

## Try the decision

1. Open the [booking export](evidence/bookings.csv) and [calendar export](evidence/calendar.csv). Find B003, B005, B011, B014 and B018 before looking at the [exception list](evidence/exceptions.csv).
2. Follow [BR-01 through BR-04](evidence/requirements.md) into the [test matrix](evidence/traceability.csv). T01 and T07 share D-01.
3. Run `python3 -B booking/verify.py` from the repository root. The verifier executes the supplied SQLite exercise in memory, checks restoration, and challenges the decision with missing evidence. See [results](evidence/verification.csv).
4. Explain why replacing E014 with a new ID could still pass a time-only comparison. Then read the conditions for reconsidering the hold.

The [workplace support lab](../support/workplace/README.md) covers a related decision. What access does the coordinator actually need to perform the manual check?
