-- Creator visits | SQLite 3.25+ | synthetic data, Sydney local dates
-- Run in an empty database. The as-of date is inclusive.
PRAGMA foreign_keys=ON;
BEGIN;
CREATE TABLE brand(brand_id INTEGER PRIMARY KEY, brand TEXT NOT NULL UNIQUE);
CREATE TABLE visit(visit_id TEXT PRIMARY KEY, brand_id INTEGER NOT NULL REFERENCES brand,
 visit_date TEXT, confirmed INTEGER NOT NULL CHECK(confirmed IN(0,1)));
CREATE TABLE post_event(event_id INTEGER PRIMARY KEY, visit_id TEXT NOT NULL,
 changed_at TEXT NOT NULL, state TEXT NOT NULL CHECK(state IN('live','removed')));
CREATE TABLE snapshot(as_of TEXT PRIMARY KEY NOT NULL
 CHECK(date(as_of,'+0 days') IS NOT NULL AND date(as_of,'+0 days')=as_of));
CREATE UNIQUE INDEX one_snapshot ON snapshot((1));
CREATE TRIGGER keep_snapshot BEFORE DELETE ON snapshot
BEGIN SELECT RAISE(ABORT,'Update the reporting date in place'); END;
INSERT INTO snapshot VALUES('2026-12-10');
INSERT INTO brand VALUES (1,'Cedar'),(2,'Harbour'),(3,'Juniper'),(4,'Kite'),(5,'Marlow'),(6,'Vale');
INSERT INTO visit VALUES
('V01',1,'2026-12-04',1),('V02',1,'2026-12-03',1),('V03',1,'2026-12-02',1),
('V04',1,'2026-12-03',1),('V05',1,'2026-12-03',0),('V06',1,'2026-11-29',1),
('V07',2,'2026-11-24',1),('V08',2,'2026-12-01',1),('V09',2,'2026-12-06',1),
('V10',2,NULL,1),('V11',2,'2026-12-04',1),('V12',2,'2026-12-02',1),
('V13',3,'2026-12-06',1),('V14',3,'2026-12-09',1),('V15',3,'2026-12-03',1),
('V16',3,'2026-12-05',1),('V17',3,'2026-11-26',1),('V18',3,'2026-12-02',0),
('V19',4,'2026-12-02',1),('V20',4,'2026-11-28',1),('V21',4,'2026-12-10',1),
('V22',4,'2026-11-27',1),('V23',4,'2026-12-03',1),('V24',4,'2026-12-03',1),
('V25',5,'2026-12-03',1),('V26',5,'2026-11-23',1),('V27',5,'2026-12-09',0),
('V28',5,'2026-12-07',1),('V29',5,'2026-12-04',1),('V30',5,'2026-12-03',1),
('V31',6,'2026-12-01',1),('V32',6,'2026-11-30',1),('V33',6,'2026-12-03',1),
('V34',6,'2026-12-06',1),('V35',6,'2026-12-09',1),('V36',6,'2026-11-19',1);
INSERT INTO post_event VALUES
(1,'V04','2026-12-06 09:00','live'),(2,'V04','2026-12-06 09:01','live'),
(3,'V06','2026-12-06 09:00','live'),(4,'V07','2026-11-30 09:00','live'),
(5,'V07','2026-12-09 13:00','removed'),(6,'V11','2026-12-08 09:00','live'),
(7,'V12','2026-12-11 09:00','live'),(8,'V14','2026-12-10 20:10','live'),
(9,'V15','2026-12-10 17:00','removed'),(10,'V15','2026-12-10 17:00','live'),
(11,'V16','2026-12-09 09:00','live'),(12,'V17','2026-12-02 11:00','live'),
(13,'V18','2026-12-05 15:00','live'),(14,'V20','2026-12-02 09:00','live'),
(15,'V22','2026-12-05 09:00','live'),(16,'V22','2026-12-10 10:00','removed'),
(17,'V25','2026-12-07 09:00','live'),(18,'V26','2026-12-01 12:00','live'),
(19,'V30','2026-12-08 09:00','live'),(20,'V32','2026-12-06 09:00','live'),
(21,'V33','2026-12-10 23:59','live'),(22,'V35','2026-12-09 17:00','live'),
(23,'V99','2026-12-01 08:00','live');
-- Quarantine unmatched events rather than turning them into visits.
CREATE VIEW unmatched AS SELECT e.* FROM post_event e CROSS JOIN snapshot s
WHERE e.changed_at < date(s.as_of,'+1 day')
AND NOT EXISTS(SELECT 1 FROM visit v WHERE v.visit_id=e.visit_id);
CREATE VIEW decisions AS
WITH ranked AS (
 SELECT e.*,ROW_NUMBER() OVER(PARTITION BY visit_id ORDER BY changed_at DESC,event_id DESC) AS rn
 FROM post_event e CROSS JOIN snapshot s WHERE changed_at < date(s.as_of,'+1 day')
), grain AS (
 SELECT v.visit_id,b.brand,v.visit_date,v.confirmed,s.as_of,
 CAST(julianday(s.as_of)-julianday(v.visit_date) AS INTEGER) AS age_days,
 COALESCE(r.state='live',0) AS published,r.event_id AS latest_event
 FROM visit v JOIN brand b USING(brand_id) CROSS JOIN snapshot s
 LEFT JOIN ranked r ON v.visit_id=r.visit_id AND r.rn=1
)
SELECT *, CASE WHEN confirmed=0 OR age_days IS NULL OR age_days<0 THEN 'Review'
 WHEN published=1 THEN 'Complete' WHEN age_days>=7 THEN 'Follow up' ELSE 'Wait' END AS action
FROM grain;
CREATE VIEW brand_summary AS
WITH counts AS (
 SELECT brand,count(*) AS visits,sum(action='Complete') AS complete,
 sum(action='Follow up') AS due,sum(action='Wait') AS waiting,sum(action='Review') AS review
 FROM decisions GROUP BY brand
)
SELECT *,DENSE_RANK() OVER(ORDER BY due DESC) AS priority,
 round(100.0*due/NULLIF(sum(due) OVER(),0),1) AS share_of_due_pct FROM counts;
CREATE VIEW work_queue AS
SELECT row_number() OVER(ORDER BY age_days DESC,visit_id) AS position,
 visit_id,brand,age_days FROM decisions WHERE action='Follow up';
COMMIT;
SELECT * FROM brand_summary ORDER BY priority,brand;
SELECT * FROM work_queue ORDER BY position;
SELECT * FROM unmatched;
