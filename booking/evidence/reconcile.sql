-- SQLite • run in a new empty database. All times local to the venue.
BEGIN;
CREATE TABLE bookings (booking_id TEXT PRIMARY KEY, room TEXT, status TEXT, payment TEXT, starts_at TEXT NOT NULL);
INSERT INTO bookings VALUES ('B001', 'A', 'confirmed', 'card', '2027-02-01 10:00');
INSERT INTO bookings VALUES ('B002', 'A', 'confirmed', 'card', '2027-02-01 12:00');
INSERT INTO bookings VALUES ('B003', 'B', 'confirmed', 'invoice', '2027-02-01 10:00');
INSERT INTO bookings VALUES ('B004', 'B', 'confirmed', 'card', '2027-02-01 12:00');
INSERT INTO bookings VALUES ('B005', 'A', 'cancelled', 'card', '2027-02-02 10:00');
INSERT INTO bookings VALUES ('B006', 'A', 'confirmed', 'invoice', '2027-02-02 12:00');
INSERT INTO bookings VALUES ('B007', 'B', 'pending', 'card', '2027-02-02 10:00');
INSERT INTO bookings VALUES ('B008', 'B', 'confirmed', 'card', '2027-02-02 12:00');
INSERT INTO bookings VALUES ('B009', 'A', 'cancelled', 'invoice', '2027-02-03 10:00');
INSERT INTO bookings VALUES ('B010', 'A', 'confirmed', 'card', '2027-02-03 12:00');
INSERT INTO bookings VALUES ('B011', 'B', 'confirmed', 'card', '2027-02-03 10:00');
INSERT INTO bookings VALUES ('B012', 'B', 'confirmed', 'invoice', '2027-02-03 12:00');
INSERT INTO bookings VALUES ('B013', 'A', 'confirmed', 'card', '2027-02-04 10:00');
INSERT INTO bookings VALUES ('B014', 'A', 'confirmed', 'card', '2027-02-04 12:00');
INSERT INTO bookings VALUES ('B015', 'B', 'confirmed', 'invoice', '2027-02-04 10:00');
INSERT INTO bookings VALUES ('B016', 'B', 'confirmed', 'card', '2027-02-04 12:00');
INSERT INTO bookings VALUES ('B017', 'A', 'confirmed', 'card', '2027-02-05 10:00');
INSERT INTO bookings VALUES ('B018', 'A', 'confirmed', 'invoice', '2027-02-05 12:00');
INSERT INTO bookings VALUES ('B019', 'B', 'pending', 'card', '2027-02-05 10:00');
INSERT INTO bookings VALUES ('B020', 'B', 'cancelled', 'card', '2027-02-05 12:00');
INSERT INTO bookings VALUES ('B021', 'A', 'confirmed', 'invoice', '2027-02-06 10:00');
INSERT INTO bookings VALUES ('B022', 'A', 'confirmed', 'card', '2027-02-06 12:00');
INSERT INTO bookings VALUES ('B023', 'B', 'confirmed', 'card', '2027-02-06 10:00');
INSERT INTO bookings VALUES ('B024', 'B', 'confirmed', 'invoice', '2027-02-06 12:00');
CREATE TABLE calendar (event_id TEXT PRIMARY KEY, booking_id TEXT NOT NULL, starts_at TEXT NOT NULL);
INSERT INTO calendar VALUES ('E001', 'B001', '2027-02-01 10:00');
INSERT INTO calendar VALUES ('E002', 'B002', '2027-02-01 12:00');
INSERT INTO calendar VALUES ('E004', 'B004', '2027-02-01 12:00');
INSERT INTO calendar VALUES ('E005', 'B005', '2027-02-02 10:00');
INSERT INTO calendar VALUES ('E006', 'B006', '2027-02-02 12:00');
INSERT INTO calendar VALUES ('E008', 'B008', '2027-02-02 12:00');
INSERT INTO calendar VALUES ('E010', 'B010', '2027-02-03 12:00');
INSERT INTO calendar VALUES ('E011', 'B011', '2027-02-03 10:00');
INSERT INTO calendar VALUES ('E111', 'B011', '2027-02-03 10:00');
INSERT INTO calendar VALUES ('E012', 'B012', '2027-02-03 12:00');
INSERT INTO calendar VALUES ('E013', 'B013', '2027-02-04 10:00');
INSERT INTO calendar VALUES ('E014', 'B014', '2027-02-01 12:00');
INSERT INTO calendar VALUES ('E015', 'B015', '2027-02-04 10:00');
INSERT INTO calendar VALUES ('E016', 'B016', '2027-02-04 12:00');
INSERT INTO calendar VALUES ('E017', 'B017', '2027-02-05 10:00');
INSERT INTO calendar VALUES ('E021', 'B021', '2027-02-06 10:00');
INSERT INTO calendar VALUES ('E022', 'B022', '2027-02-06 12:00');
INSERT INTO calendar VALUES ('E023', 'B023', '2027-02-06 10:00');
INSERT INTO calendar VALUES ('E024', 'B024', '2027-02-06 12:00');
CREATE VIEW audit AS
WITH counts AS (
  SELECT b.booking_id, b.status, b.payment, b.starts_at,
         COUNT(c.event_id) AS events, MIN(c.starts_at) AS calendar_time
  FROM bookings b LEFT JOIN calendar c ON b.booking_id=c.booking_id
  GROUP BY b.booking_id, b.status, b.payment, b.starts_at
)
SELECT *, CASE
  WHEN status <> 'confirmed' AND events > 0 THEN 'unexpected'
  WHEN status <> 'confirmed' THEN 'ok'
  WHEN events = 0 THEN 'missing'
  WHEN events > 1 THEN 'duplicate'
  WHEN calendar_time <> starts_at THEN 'time mismatch'
  ELSE 'ok' END AS finding
FROM counts;
COMMIT;
-- Orphans are a separate event-level check.
SELECT c.* FROM calendar c LEFT JOIN bookings b USING(booking_id)
WHERE b.booking_id IS NULL;
SELECT * FROM audit WHERE finding <> 'ok' ORDER BY booking_id;
-- Simulate corrections in this example only. Roll back after inspection.
BEGIN;
INSERT INTO calendar SELECT 'E003',booking_id,starts_at FROM bookings WHERE booking_id='B003';
INSERT INTO calendar SELECT 'E018',booking_id,starts_at FROM bookings WHERE booking_id='B018';
DELETE FROM calendar WHERE event_id IN ('E005','E111');
UPDATE calendar SET starts_at=(SELECT starts_at FROM bookings WHERE booking_id='B014') WHERE event_id='E014';
SELECT finding,COUNT(*) AS bookings FROM audit GROUP BY finding;
ROLLBACK;
