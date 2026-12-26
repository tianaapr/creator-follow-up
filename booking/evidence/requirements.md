# Booking calendar reconciliation
Business requirements document · v1.0 · 26 December 2026

Personal BA exercise by Tiana Liu, prepared with AI assistance. Fictional data, proposed roles and an unsigned change decision.

## Decision needed
Can venue staff use the calendar alone to confirm room availability? **Hold**. Use the booking export to check availability until the integration tests and operational sign-off are complete.

## Why the totals mislead
Of 24 bookings, 19 are confirmed. There are also 19 calendar entries. Two missing entries are offset by one stale event and one extra duplicate. A fifth booking sits at the wrong time. Matching totals would hide all five exceptions.

## Current process
A coordinator compares the number of confirmations with the number of events. Equal totals can hide individual failures. This is the starting assumption for the exercise, not a documented production process.

## Proposed process
1. Venue operations exports both snapshots over the same reporting window. The booking system is authoritative for status and start time. Compare timestamps in Sydney local time.
2. Support groups events by booking ID, checks for orphan events separately and applies the decision table below. Unknown statuses and missing identifiers go to manual review.
3. Integration staff investigate exceptions by ID, preserve the original export and record an approved correction. Never infer the cause of a duplicate from a snapshot alone.
4. The analyst reruns the checks, verifies unrelated bookings and attaches evidence. The venue lead confirms availability. The change owner decides whether to release.

|Booking state|Events|Decision|
|---|---|---|
|Confirmed|0|Create one at the booked time, including invoice confirmations|
|Confirmed|1|Keep if correct or move the existing event|
|Confirmed|More than 1|Hold for review, identify the canonical event and reconcile|
|Cancelled or pending|Any|No linked event may remain on this operational calendar|
|No matching booking|Any|Review separately before any removal|

## Scope and controls
The lab covers booking IDs, status, payment route, event counts and start times. It does not test room conflicts, temporary holds outside this calendar, payment collection, production access, live retries or concurrent delivery. The calendar export has no room field, so a correct start cannot prove the correct room.

Use synthetic IDs in evidence. No customer details, booking changes or payment requests. Preserve the baseline, record the before and after for each exception, and roll back the test transaction. Unknown inputs need separate validation before comparing snapshots.

## Measures and approval
Target zero exceptions across the 24 records, zero orphan events and seven passing snapshot cases. The corrected copy meets those targets. Keep the operational change on hold until staging demonstrates retry safety, preservation of event identity after a move, a clean scheduled cycle and venue approval. If a rollout fails, pause sync, restore the approved version and reconcile before replay.

## Open questions
- Venue lead — does a temporary hold need its own calendar, and when does it expire?
- Integration owner — what is the source of event identity and which events may arrive out of order?
- Change owner — what sync delay is acceptable and who authorises a replay?

## Story catalogue
All four are required for the proposed change. References below are local work item labels. The seven cases test snapshots, which provide only partial evidence for BR-03 and BR-04.

### BR-01 / US-01 · Show confirmed bookings on the calendar
As a venue coordinator, I want to see every confirmed booking, including unpaid invoices so I can keep reserved rooms off the market.

Given a confirmed booking with no event, when the sync runs, then create one event at the booked time. Preserve an existing correct event on either payment path.

Proposed owner — Venue operations. Check T01 T02 T07.

### BR-02 / US-02 · Clear cancelled bookings and exclude pending holds
As a duty manager, I want to exclude cancelled and pending records from this calendar so I can avoid blocking a room with a stale event.

Given a cancelled or pending booking, when the sync runs, then there are zero linked events. Remove a stale entry without changing another booking.

Proposed owner — Venue operations. Check T03 T06.

### BR-03 / US-03 · Move an event when a booking changes time
As a venue coordinator, I want to see a reschedule reflected in the existing event so I can prepare the room at the right time.

Given one event at the old time, when the booking moves, then retain its event ID, update its start and leave no event in the old slot for this booking.

Proposed owner — Integration team. Check T04.

### BR-04 / US-04 · Process repeat notifications once
As a support analyst, I want to replay the same notification safely so I can avoid duplicate calendar entries.

Given a confirmed booking already on the calendar, when the same update arrives twice, then retain one event with the same ID and start. Flag pre-existing duplicates for review.

Proposed owner — Integration team. Check T05.
