# Application support | The queue still says 11

A coordinator reports that a six-day visit is on the reminder list. The dashboard still shows 11 due across six brands. **Pause the list and compare visit IDs.** In this exercise V01 appeared a day early and V02 disappeared. Each brand total still matched.

Personal lab with fixed fictional data. No messages, production integrations or external approvals. These tickets are local exercises. The two Frappe records below are a separate service desk rehearsal.

[Ticket register](tickets.csv) · [Run the drill](drill.py) · [25 checks](results.csv) · [Underlying BA rules](../docs/requirements.md)

## Decide what to hold

```mermaid
flowchart TD
    A["Capture cut-off and symptom"] --> B{"One date and one row per visit?"}
    B -->|No| C["Hold the report and alert reporting support"]
    B -->|Yes| D{"Same IDs, order and decisions?"}
    D -->|No| E["Hold the queue and compare source dates"]
    D -->|Yes| F["Route exceptions to their owners"]
    C --> G["Rebuild from verified inputs"]
    E --> G
    G --> H{"All four extracts match?"}
    H -->|No| I["Keep on hold and escalate"]
    H -->|Yes| F
    F --> J["Ask supervisor to verify before release"]
```

## Reproduce and recover

From the repository root, run `python3 -B support/drill.py` with Python 3.9+ and SQLite 3.25+. The drill writes CSV to standard output and stops on a mismatch. It uses two in-memory databases. It never edits the report, contacts creators or changes Frappe.

| Case | Diagnostic evidence | Decision and owner |
|---|---|---|
| INC01 · inflated list | A second cut-off doubles 36 visits to 72 decision rows. The date key alone permits two different dates. | Reporting support quarantines the extract, confirms the cut-off and rebuilds with the single-row constraint. Recheck the four outputs. |
| INC02 · wrong people | Swap the dates of V01 and V02 in Cedar. Both lists have 11 visits. Comparing the two ID sets identifies both changes. | Operations verifies dates against the original visit record. Application support rolls back the simulation and compares every output. |
| DQ01 · orphan and held visit | V99 has no matching visit. V18 has a live post but attendance is unconfirmed. | Support records V99 separately. The supervisor checks V18. Neither qualifies for contact. |
| PRB02 · Desktop import | A prior Power Query import failed. Its cause remains unknown. | Reporting support keeps the fixed DAX example clearly dated. Reproduce the original failure in isolation before claiming a fix. |

### KB01 · First checks

Record the report version, expected Sydney cut-off, filter state, last known good run and affected IDs. Ask whether anyone has already used the export. Keep the disputed file separate and preserve the original source. Run these read-only checks on a disposable copy.

```sql
SELECT as_of FROM snapshot;
SELECT COUNT(*) AS rows_seen, COUNT(DISTINCT visit_id) AS distinct_visits FROM decisions;
SELECT visit_id, COUNT(*) AS copies FROM decisions GROUP BY visit_id HAVING COUNT(*) <> 1;
SELECT visit_id, visit_date, confirmed, published, action FROM decisions
WHERE visit_id IN ('V01','V02','V18','V99') ORDER BY visit_id;
SELECT visit_id FROM unmatched;
SELECT position, visit_id FROM work_queue ORDER BY position;
```

For 10 December expect one cut-off, 36 distinct decisions, no duplicates, V01 waiting, V02 due, V18 under review and V99 only in the unmatched list. A missing visit can escape the duplicate query. Compare the full ID list with the expected extract.

### KB02 · Recovery gate

1. If several teams could contact the wrong people, escalate immediately to the duty lead. Stop use of the disputed export and ask coordinators to record any prior contact. Never guess which cut-off to delete.
2. Restore the last verified SQL and matching exports together. If the required date has changed, rebuild and validate a new dated set. A previous day’s report is only a reference.
3. Compare decisions, queue order, brand totals and unmatched events. Verify 11 due, 14 complete, 7 waiting, 4 held and V36 first on the fixed day. For a report issue, repeat the [Desktop checks](../evidence/desktop.md) separately.
4. Ask the supervisor to confirm two sample IDs and any earlier outreach. Record who approved release and when. Reopen on any mismatch or repeat. A technical pass alone leaves the case awaiting confirmation.

## Shift handover and communication

**Sample internal handover, INC02, 10 December 2026, 10:15 Sydney.** Reporting support owns the hold. Cedar reports V01 on the list. We reproduced the swap in a disposable copy. The four outputs matched after rollback. Operations still needs to confirm the source dates for V01 and V02 and whether any reminders went out. Keep the list paused. The duty lead owns escalation if the next agent has not acknowledged by 10:20. Update the coordinator by 10:30.

**Draft for the coordinator**

> Please pause reminders from this morning’s list. We found two visits that need checking even though the total looks right. If you have already used the list, please send the visit IDs only. I’ll update you by 10.30 am Sydney time.

**Draft after technical recovery**

> We’ve rebuilt the list. V02 is back in the queue and V01 is waiting. Could you check those two records against the visit log and confirm whether anyone has already been contacted? Please keep reminders on hold until the supervisor clears the list.

## Service desk cross-check

The separate local Frappe Helpdesk rehearsal uses two synthetic Urgent tickets with a 30-minute first-response target. The clock runs 09:00 to 17:00 on weekdays in Sydney. The example excludes public holidays. A Friday 6 November 2026 start at 16:50 leaves 20 minutes for Monday 9 November.

| Frappe record | Assignment | First reply | Observed SLA |
|---|---|---|---|
| 0002 | A | Monday 09:20 | Fulfilled |
| 0003 | A to B | Monday 09:21 | Failed |

Both records retained the 09:20 deadline. The second missed it by a minute. Assignment history alone cannot explain the delay. Check notification delivery and handover acknowledgement before attributing a cause.

Checks S19–S25 exercise a separate Python policy model, including an internal note, no reply and weekend intake. Only the two rows above were verified in Frappe. A timely reply does not confirm recovery.
