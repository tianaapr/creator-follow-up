# Booking calendar | Postman regression

Two totals of 19 hid five errors across 24 fictional bookings. This loopback-only API reconciles a disposable calendar against the [booking fixtures](../booking/evidence). No external calendar, credentials or customer records are used.

## Run the collection

1. From the repository root, run `node api/server.cjs` with Node.js 20 or later.
2. Import [Booking.postman_collection.json](Booking.postman_collection.json) into Postman Desktop. Keep the collection variable baseUrl at `http://127.0.0.1:4317` and clear conflicting environment overrides. Run all requests in order, one iteration, one runner.
3. Alternatively run `npx --yes newman@6.2.1 run api/Booking.postman_collection.json --bail` in a second terminal. Expect 18 requests and 100 assertions. Stop the server with Ctrl+C.

| Request | Expected behaviour |
|---|---|
| POST /reset | Recreate the original five discrepancies in memory |
| GET /audit | Compare IDs, times, duplicates and orphans. Keep release on HOLD |
| GET /bookings/B014 | Inspect the booking and its original event |
| PUT /bookings/B014/sync | Reconcile one ID from the authoritative fixture. No body required |

Requests 03–07 cover confirmed invoice and card bookings, cancellation and a pending hold. Requests 08–09 move E014 from 1 to 4 February at noon. Requests 10–13 inspect both IDs, retain the first event E011 and replay twice without a write. The original is first by fixture convention. An ambiguous real duplicate would need human review. Requests 14–16 check unknown, malformed and wrong-method requests. Request 17 requires 19 events, zero mismatches and zero orphans. Request 18 restores the failing baseline so the next person can repeat the experiment.

For independent coverage, `node api/check.cjs` exercises all 24 IDs in reverse order twice. The [workflow](../.github/workflows/lab.yml) tests HTTP separately with Newman. A passing lab run cannot approve a scheduled integration.

[GitHub Actions run 52005730653](https://github.com/tianaapr/creator-follow-up/actions/runs/52005730653) passed all 18 requests and 100 assertions on commit c0475cf.
