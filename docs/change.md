# CR01 · Should follow-up start two days earlier?

**Recommendation — retain day seven.** On the fixed 10 December 2026 Sydney sample, moving to day five would add two visits to the coordinator’s queue. There is no evidence that either additional reminder would improve completion. This is a fictional change assessment. No one was contacted.

## Decision and handover

![Four lanes show the analyst, support, supervisor and coordinator routing each record](../change/follow-up.svg)

[Editable BPMN 2.0 model](../change/follow-up.bpmn) · [Requirements matrix](../evidence/traceability.csv) · [Test results](../evidence/change.csv)

The diagram follows one visit or unmatched event. A visit without a post still enters the date check. Support logs an orphan separately. A supervisor puts doubtful visits on hold. Operations must correct the source before a later run. A coordinator works the oldest eligible visit first and checks prior contact manually.

| Stakeholder | Decision or question | Evidence to bring |
|---|---|---|
| Operations owner | Who can approve a new threshold and what counts as day zero? | Confirm Sydney calendar days and capacity for earlier cases |
| Supervisor | Would the team have time to clear the extra two visits? | Cedar rises from two to three and Marlow from zero to one |
| Coordinator | Has another colleague already contacted this creator? | Visit ID and contact history before action |
| Reporting analyst | Has the denominator or the membership changed? | Both queues, the four held visits and the six brand totals |
| Application support | Is the date or source unreliable? | Quarantine unmatched events and log reconciliation failures |

## Effect on a single reporting day

| Measure | Day seven | Day five | Operational effect |
|---|---:|---:|---|
| Follow up | 11 | 13 | 18.2% more cases in this snapshot |
| Wait | 7 | 5 | Two six-day visits move earlier |
| Complete | 14 | 14 | 38.9% of all 36 visits in either option |
| Review | 4 | 4 | Hold these before publication checks |

[V01 and V29](../evidence/delta.csv) are the entire change set. Kite still has the largest queue at four. Cedar would share second place with Harbour. V36 at Vale remains the first individual case. V16 is five days old but already live. The test injects an unpublished day-five visit to exercise the exact boundary.

**Alternatives.** Keep seven days for everyone, pilot an internal review on day five without sending reminders, or move all reminders earlier. Start with the internal review only if the owner agrees. A pilot should record the number of premature or duplicate contacts, time spent reviewing cases and completion by day seven for comparable cohorts. A single snapshot cannot establish benefit.

## Verification and rollback

1. Run `python3 -B tests/change.py` from the repository root. It loads the original SQL in memory, creates two temporary options and compares every seven-day decision to the official view.
2. C01–C07 cover identity, queue changes, ranking and V99. C08–C17 check days four through seven, date validity, live status, withdrawal and midnight. C18 removes the experiment and compares all four original outputs.
3. For a future rollout, change the SQL policy, DAX decision, audit constants, dashboard, operating guide and tests together. Reconcile each visit and each brand before any release. Stop on any unexpected change, duplicate contact or discrepancy.
4. Restore the last verified seven-day project and matching extracts together. Recheck all 36 IDs, 11 due, four held and zero model differences. A supervisor must review any already-sent reminders separately.

**Decision record** · Technical experiment completed. Policy approval pending. The comparison uses temporary SQLite views. The published dashboard and Power BI report still use seven days.
