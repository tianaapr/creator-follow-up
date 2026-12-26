# 06 · Change control | CAL-01

**Proposal** — use the corrected calendar as the primary availability check after seven passing snapshot tests.

**Recommendation** — decline early release. Keep the booking export authoritative and run the proposed pilot. Formal decision and implementation dates are blank pending approval.

| Alternative | Benefit | Exposure | Proposed action |
|---|---|---|---|
| Release after snapshot repair | Earliest change | Repeated events could duplicate bookings and moves could lose event history | Hold |
| Keep dual checks during a limited pilot | Tests integration behaviour with a fallback | Requires 36 planned hours and a venue witness | Recommend |
| Defer the pilot | Avoids immediate staging effort | Ongoing manual checks and stale-calendar risk | Use if D1 remains open |

## Evidence required before reconsideration

| Gate | How to test | Pass criterion | Evidence now |
|---|---|---|---|
| G1 | Run T01–T07, compare all booking IDs and orphans | Seven passes, no unexplained record | Corrected simulation only |
| G2 | Replay B011 twice from an agreed single-event starting point | Same ID and time, one event | Staging pending |
| G3 | Move B014 from 1 Feb 12:00 to 4 Feb 12:00 | E014 preserved, old slot clear | Staging pending |
| G4 | Observe a full scheduled sync with both payment routes | No missing, extra, stale, shifted or orphan entries | Pending |
| G5 | Venue lead checks B003, B018, B001 and B005 and verifies rooms | Acceptance and rollback contact recorded | Pending |
| G6 | Change owner reviews the evidence and window | Written decision with owner, date and scope | Unsigned |

The BA attaches evidence to QA-01. Support keeps a copy of the export, the previous configuration and the replay log. If any check fails, stop the proposed switch, alert the venue lead and use the booking export. The integration lead restores the previous approved version and reconciles IDs before any agreed replay. Reopen the related defect, repeat G1–G5 and request a fresh G6.

**Example duty-manager note**

Please check room availability against the booking export while we investigate five calendar discrepancies. Record the booking ID and time of any mismatch. We will update you after the next verified sync or sooner if the issue widens.
