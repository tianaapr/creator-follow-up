# Creator follow-up decisions

**Business analysis · SQLite · Power BI · Acceptance testing**

Which creator visits need a reminder, and which records need investigation first? This personal, AI-assisted project uses fictional data for six brands. No messages are sent. It is separate from employment.

## Two different priorities

A coordinator working oldest first would start with **V36 at Vale**, open for 21 days. A supervisor assigning people to brands would start with **Kite**, which has four of the 11 due visits. Juniper has no due visits but still has an exception. V18 has a live post and no confirmed visit.

| Sydney cut-off | Visits | Follow up | Complete | Wait | Review | Completion |
|---|---:|---:|---:|---:|---:|---:|
| 10 Dec 2026 · fixed example | 36 | 11 | 14 | 7 | 4 | 38.9% |
| 11 Dec 2026 · local SQL replay | 36 | 12 | 15 | 5 | 4 | 41.7% |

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
python3 -B refresh.py --date 2026-12-11
```

The optional local watcher builds a fresh Power BI project when the fictional SQL file changes. Open the new project to use it. The published example stays fixed. There is no production database connection, scheduled cloud refresh or automatic contact.
