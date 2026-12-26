# Creator follow-up decisions

**Business analysis · SQLite · Power BI · Acceptance testing**

Which creator visits need a reminder, and which records need investigation first? This personal, AI-assisted project uses fictional data for six brands. No messages are sent. It is separate from employment.

## Reproduce the latest exercises

- [Refreshable Power BI](dynamic/README.md) uses a local CSV feed. Compare two reporting dates without rebuilding the project. The original fixed report remains available.
- [Jira Sprint 1](booking/08-sprint.md) closed with five items done and four bugs returned to the backlog. The release remains on hold.
- [Postman and Newman](api/README.md) tested 18 requests and 100 assertions against a fictional calendar. See the linked workflow run in the collection guide.
- [Windows 11 checks](support/workplace/windows.md) found one active IPv4 default route. The current user had zero built-in VPN profiles and zero connected profiles. No tunnel was tested.

## Related venue operations exercises

| Role | Decision to practise | Evidence |
|---|---|---|
| ICT project support | Would seven passing snapshot tests justify release? | [Booking delivery pack](booking/README.md) · charter, Gantt, RAID, RACI, weekly status, change and closure |
| Service desk | What should happen when a coordinator changes roles? | [Windows and access lab](support/workplace/README.md) · PowerShell, synthetic access requests and six troubleshooting cases |
| Interview practice | How would you explain the next step in 45 seconds? | [Offline practice page](support/workplace/practice.html) · download the project and open the file locally |

## Two different priorities

A coordinator working oldest first would start with **V36 at Vale**, open for 21 days. A supervisor assigning people to brands would start with **Kite**, which has four of the 11 due visits. Juniper has no due visits but still has an exception. V18 has a live post and no confirmed visit.

| Sydney cut-off | Visits | Follow up | Complete | Wait | Review | Completion |
|---|---:|---:|---:|---:|---:|---:|
| 10 Dec 2026 · fixed example | 36 | 11 | 14 | 7 | 4 | 38.9% |
| 11 Dec 2026 · local SQL replay | 36 | 12 | 15 | 5 | 4 | 41.7% |

## Would following up two days earlier help?

![Decision workflow across four roles](change/follow-up.svg)

The [change assessment](docs/change.md) compares day five with day seven. Two extra visits would enter the queue, with no change to completion at the cut-off. I kept the baseline unchanged. [Download the editable BPMN model](change/follow-up.bpmn) or follow the [62-row requirements matrix](evidence/traceability.csv) from each Jira work item to its checks.

**Jira and Confluence rehearsal.** The personal Kanban board contains eight records under the COL key. The Confluence page links all eight records. COL-8 links back to the decision page and stays in progress pending business review. COL-1 is the epic, COL-2 to COL-4 are stories, COL-5 tracks the reporting date defect, COL-6 covers report handover, COL-7 captures the policy comparison and COL-8 records the release gate. The [import file](change/jira-import.csv) contains no assignees. Keys refer to the original exercise and may differ on import. Operational approval remains pending.

The matrix maps T01–T28 to the SQLite tests, R01–R16 to the ordered lines of [rebuild evidence](evidence/refresh.txt) and C01–C18 to the [change checks](evidence/change.csv). U01–U06 are user rehearsal scripts, separate from the automated results.

## Can a list of 11 still be wrong?

Yes. In the [application support drill](support/README.md), two visits trade places while every brand total stays the same. Compare the queue by ID, practise the handover and check when to reopen a ticket. The [25 support checks](support/results.csv) are separate from the 62 BA checks.

## Explore the evidence

- [Business requirements and workflow](docs/requirements.md) covers the decision rules, roles, proposed process and data controls.
- [Acceptance rehearsal](docs/acceptance.md) gives six user scenarios. [Test evidence](evidence/uat.csv) maps 28 automated SQLite checks to requirements. External business sign-off is pending.
- [Defect log and handover](docs/support.md) explains how a second reporting date doubled the result to 72 rows and how the fix was verified.
- [SQL fixture and views](report/creator.sql) and [visit-level decisions](report/creator-visits.csv) show why an unmatched event never becomes a visit.
- [Local rebuild checks](evidence/refresh.txt) cover an edited SQL source, invalid input and an unchanged baseline. [Walkthrough](docs/walkthrough.md) gives a three-minute demo.

## Run it

Download and extract the repository. Open **report/dashboard.html** in a browser. Choose Kite, then Juniper and Review. Reset to see the oldest eligible visit.

For Windows Power BI Desktop, open **report/CreatorLocal.pbip** with its two folders in place. Refresh and clear selections. The six cards showed 36 visits, 11 due, 14 complete, four held, 38.9% completion and zero DAX versus SQLite differences on the fixed example. The separate [DAX audit](report/CreatorOps.SemanticModel/DAXQueries/CreatorOps-Audit.dax) returned **PASS** in Power BI Desktop. See the [audit result and scope](evidence/desktop.md).

With Python 3.9+ and SQLite 3.25+ run these commands from the project root.

```sh
python3 -B tests/acceptance.py
python3 -B tests/refresh_test.py
python3 -B tests/watch_test.py
python3 -B tests/change.py
python3 -B tests/trace.py
python3 -B support/drill.py
python3 -B refresh.py --date 2026-12-11
```

The optional local watcher builds a fresh Power BI project when the fictional SQL file changes. Open the new project to use it. The original example in report/ stays fixed. There is no production database connection, scheduled cloud refresh or automatic contact.
