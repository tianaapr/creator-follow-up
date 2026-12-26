# 01 · Project charter

**Booking calendar reconciliation · v1.0 · Prepared 27 December 2026**

Personal simulation. Proposed sponsor and decision authority — Change owner. Delivery coordination — Project coordinator. Approval pending.

## Purpose and boundary

A venue coordinator needs a reliable way to confirm availability. Until the integration is proven, use the booking export for status and time and ask the venue lead to verify the room. Calendar data contains no room field.

| In scope | Outside this release |
|---|---|
| Confirmed invoice and card bookings, cancellations, pending orders, time changes and duplicates | Collecting payments, designing room allocation, changing a live integration or handling customer details |
| Baseline comparison, corrected-copy rehearsal, staging plan and support handover | A promise of zero operational incidents or savings without a live observation period |

## Evidence required

| Measure | Starting point | Target and reviewer |
|---|---|---|
| Exceptions by booking ID | 5 of 24 | Zero, BA compares every ID and start |
| Orphan events | 0 | Remain zero, Support checks unmatched event keys |
| Snapshot tests | 2 of 7 pass | 7 of 7, BA attaches the corrected extract |
| Event behaviour | Unknown | Integration demonstrates replay safety, stable IDs on moves and a clean scheduled cycle |
| Operational acceptance | Pending | Venue lead witnesses both payment routes and cancellations. Change owner records a decision. |

## Delivery agreement for the exercise

The proposed pilot has 40 person-hours across ten weekdays, including four hours of contingency. No spend is authorised. The coordinator escalates a missed prerequisite or a forecast above 40 hours to the change owner before revising the plan. Review blockers daily at 09:15 Sydney time and circulate a Friday decision note. Stop testing if an extract contains identifiable data.

The [schedule](02-schedule.md) starts only if the sponsor accepts the scope and assigns staff. The earlier snapshot work remains available while the proposal is on hold.
