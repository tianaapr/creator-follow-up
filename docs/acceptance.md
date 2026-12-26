# User acceptance rehearsal

Use a fresh copy of the 10 December simulation. The automated results in evidence/uat.csv cover the business rules. The scenarios below are for a prospective business reviewer. They do not represent employer sign-off.

| Scenario | Role and actions | Expected result | Reference |
|---|---|---|---|
| U01 | Coordinator opens dashboard.html, selects Kite, then Follow up. | 6 visits, 4 due. V19, V22, V23 and V24 are listed. | BR02, BR04, BR05 |
| U02 | Supervisor selects Juniper, checks Follow up then switches to Review. | 0 due. Review shows V18. Changing the queue leaves the brand metrics unchanged. | BR03, BR06 |
| U03 | Coordinator resets filters and checks the oldest due visit. Compare with brand priority. | V36 at Vale, 21 days. Kite leads by volume. | BR05 |
| U04 | Support checks unmatched.csv, then looks up V10 and V18 in creator-visits.csv. | V99 is outside the denominator. V10 and V18 are review visits with distinct causes. | BR01, BR03 |
| U05 | Analyst clears Power BI selections and recalculates. | Cards read 36, 11, 14, 4, 38.9% and 0 differences. | BR06 |
| U06 | Analyst compares next-day output with the original by visit ID, then returns to the original example. | V12 is Complete on the 11th. V01 becomes due. Neither change affects the 10th. | BR07, BR08 |

**If a result differs** record the run date, scenario, visit ID, filters, expected and actual behaviour. Save a redacted screenshot and log severity. Hold affected output, isolate the fault, change a copy and repeat the failing scenario plus the full regression suite.

| Decision | Reviewer | Date | Blocking defects | Conditions |
|---|---|---|---|---|
| Pending external review | Unassigned | — | Assess before operational use | Personal demonstration only |
