# 07 · Closure report and handover

**27 December 2026 · Analysis exercise complete · Operational change open**

The analysis produced a reconciled snapshot, a defect map, seven acceptance cases, and a proposed two-week pilot. The exercise used fictional records. This analysis preceded the [practice sprint](08-sprint.md). No production calendar changed.

| Item | Initial | Rehearsal | Residual work |
|---|---|---|---|
| Five booking exceptions | 2 missing, 1 stale, 1 duplicate, 1 wrong start | 0 on corrected copy | Trace each symptom in staging |
| Orphans | 0 | 0 | Repeat on the scheduled cycle |
| UAT scenarios | 2/7 | 7/7 on the copy | Witness the real integration scenarios |
| Approval | None | None | Obtain venue acceptance and a change decision |

## Handover

| Owner | Open item | Next checkpoint |
|---|---|---|
| Project coordinator | Seek sponsor approval and reserve the test window | 11 January proposal review |
| Integration lead | D-01 to D-04, event identity, retry safety and reset | 15 January readiness check |
| Support | Maintain the manual fallback, preserve evidence and log any repeat | Every shift until a decision |
| Venue lead | Confirm rooms and both payment paths with a named witness | Proposed W7 |
| Change owner | Accept, defer or reject CAL-01 | Proposed W8, only after W7 |

**Lesson.** Matching totals masked five defects. Compare IDs before reporting readiness. A second lesson is to preserve event identity as part of the acceptance criteria. Moving a time and creating a replacement can look identical in a single snapshot.

**Benefits review.** If a pilot proceeds, compare exceptions per 100 confirmed bookings and manual checking minutes per shift over comparable weeks. Record the denominator and demand mix. No benefit, actual spend or production outcome has been measured.

Retain the original fixtures, [verification results](evidence/verification.csv) and [change record](06-change.md) together. Close the operational item only after a recorded decision and a named owner for any residual risk.
