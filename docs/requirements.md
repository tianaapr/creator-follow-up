# Which visits need follow-up?

**Business requirements · 10 December 2026 · Sydney time**

Personal, AI-assisted case study. All visits, brands and events are fictional. Roles and the current workflow are scenario assumptions. No interviews, client approval or business savings are claimed.

## Decision and scope

A coordinator needs a shortlist before contacting anyone. A supervisor needs to allocate work across brands and resolve exceptions. The same visit may have multiple post updates, a withdrawal or a missing date. Counting post rows would hide some overdue visits and double count others.

**Assumed current workflow** — check the visit list, look up each post manually, then mark a reminder. An old link can outlive a withdrawal. A missing confirmation can be overlooked. A post without a visit can inflate the denominator.

**Proposed workflow** — take a point-in-time extract, match by visit ID, keep one current event, separate questionable visits and rank the remaining work. A human decides what to do next.

```mermaid
flowchart TD
  A[Visit register and dated events] --> B[Apply Sydney cut-off]
  B --> C{Matching visit?}
  C -->|Event only| D[Log exception for support]
  C -->|Visit with or without event| E[Keep latest eligible event per visit]
  E --> F{Confirmed and date valid?}
  F -->|No| G[Supervisor review]
  F -->|Yes| H{Latest state live?}
  H -->|Yes| I[Complete]
  H -->|No| J{At least seven days?}
  J -->|No| K[Wait]
  J -->|Yes| L[Coordinator shortlist]
  G --> M[Correct source and rerun]
```

## Stories and acceptance criteria

| ID | Role and need | Acceptance criterion | Evidence |
|---|---|---|---|
| BR01 | As a coordinator I need one decision per visit. | Keep visits with no event. Count each visit once. Log event-only IDs outside the denominator. | T01–T03 |
| BR02 | As a coordinator I need the state as at the reporting date. | Exclude later events before ranking. For ties choose the greatest event ID. A removal overrides an earlier live post. | T04–T07, T28 |
| BR03 | As a supervisor I need questionable records held back. | An unconfirmed visit, missing date or future date goes to Review before checking publication. Keep it in total visits. | T08–T10, T25 |
| BR04 | As a coordinator I need to avoid chasing early. | For valid visits, live means Complete. Otherwise follow up from day seven inclusive. Wait through day six. | T11–T13, T27 |
| BR05 | As a supervisor I need to assign work fairly. | Rank brands by due volume with shared ranks. Within the full queue order by age descending then visit ID ascending. | T14–T16, T26 |
| BR06 | As an analyst I need consistent totals. | Each visit has one of four outcomes. Completion uses all visits. A zero due denominator yields a blank share. | T17–T19 |
| BR07 | As support I need a repeatable check. | A next-day run re-evaluates pending events. A rollback restores all decisions. Reject an ambiguous reporting date. | T20–T24 |
| BR08 | As an analyst I need reproducible reporting. | Rebuild a separate local model from SQLite. Check row values, six brand summaries and project references without changing the fixed example. | See refresh tests and runbook |

## Inputs, ownership and controls

| Input | Grain and fields | Owner in the simulation | Control |
|---|---|---|---|
| Visit | Unique visit_id, brand_id, visit_date, confirmed (0/1) | Operations | Dates are local calendar dates. Allow a missing visit date only for review. |
| Post event | Unique event_id, visit_id, changed_at, state (live/removed) | Application support | Assume one deliverable per visit. Use local timestamps. Quarantine unmatched events. |
| Reporting date | Exactly one as_of date | Supervisor | Include the full local day. Use the next midnight as an exclusive boundary. |
| Queue | Position, visit, brand, age in days | Coordinator | Review the evidence before any contact. No automatic messaging. |

The queue excludes Review, Wait and Complete. Only brand allocation uses dense ranks. Completion is completed visits divided by all visits in the current scope. A brand’s backlog share uses all due visits as its denominator. Rounded shares may not add to exactly 100%.

## Decision examples

- **Assign staff** to Kite first. It has 4 of the 11 due visits. **Work the oldest item** at Vale first. V36 has waited 21 days.
- V18 has a live post but no confirmation. Request evidence from operations before reclassifying it. V99 is an unmatched post event, outside the four review visits.
- On 11 December, V12 becomes Complete. V01 ages from six to seven days. A steady or rising total can hide changes in membership.

## Release boundary

This is a personal simulation. SQLite and report checks are technical evidence. A real rollout would require an operations owner to confirm the seven-day policy, local time zone, multiple-deliverable rules, consent, contact history and escalation path. Do not infer that anyone was contacted. No email addresses, production connectors or automatic outreach are in scope.

**Proposed sign-off** — operations reviews the queue and four exceptions, reporting checks the denominator, support confirms rerun and rollback. Any incorrect inclusion, duplicate ID or unresolved reconciliation difference blocks operational use. Business sign-off remains open.
