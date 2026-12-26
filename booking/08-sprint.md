# BCU Sprint 1 | Why five items closed and four stayed open

**27 December 2026 · Completed in Jira · Personal Scrum exercise with fictional data**

## Planning

The goal was to reconcile 24 bookings by ID using a local API, demonstrate safe retries and record a release decision. One epic covered four stories, four linked bugs and a UAT task. The timebox was a single practice session. Scope was counted in work items. No team velocity or multi-week delivery is claimed.

**Definition of done.** Each story needed a reproducible local test, including event identity on moves and retries. QA needed a baseline, corrected result, rollback and decision. The four bugs have a stronger closure condition in QA-01. They require staging evidence and venue acceptance.

## Execution and review

Eight items started in To Do and the UAT task was already in progress. All nine passed through In Progress. Equal totals of 19 confirmed bookings and 19 events hid five discrepancies. The SQL rehearsal moved from 2/7 to 7/7. The [Postman collection](../api/README.md) then tested the HTTP behaviour, including three failure responses.

| Done in the lab | Test and result | Still open in the backlog |
|---|---|---|
| BCU-2 · confirmations | T01/T07 restored B003 and B018. T02 preserved B001. | BCU-6 · verify both payment paths during a scheduled cycle |
| BCU-3 · exclusions | T03 cleared B005. T06 kept B007 off the calendar. | BCU-7 · confirm room availability after cancellation |
| BCU-4 · time changes | T04 moved E014 from 1 to 4 February at noon with its ID intact. | BCU-8 · trace the old and new slots in staging |
| BCU-5 · retries | T05 retained E011 and replayed twice without a write. | BCU-9 · verify delivery retries against integration logs |
| BCU-10 · UAT record | Recorded the results, HOLD decision and retrospective in Jira. | Change approval remains outside this sprint |

**Evidence.** GitHub Actions run 52005730653 on c0475cf executed 18 Newman requests and 100 assertions with no failures. The final audit showed 19 events, zero discrepancies and no orphans. Reset restored the five original discrepancies. A separate handler check applied all 24 IDs twice and the second pass made no changes.

## Closure and retrospective

Jira recorded five completed and four open items at closure. The four bugs returned to the backlog. Keep the booking export authoritative until the [release gates](06-change.md) are met. No scheduled integration, live calendar, external acceptance or production release occurred.

- Keep comparing IDs. Matching totals missed every defect in this sample.
- Change the evidence capture. A corrected timestamp alone cannot establish that the original event survived.
- Before the next rehearsal, the integration lead should capture both IDs before replay and agree a witness with venue operations. Reopen the release decision only after the clean cycle and written acceptance.
