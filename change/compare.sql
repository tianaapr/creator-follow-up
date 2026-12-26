-- CR01. Load report/creator.sql first in a disposable SQLite database.
-- Compare queue membership only. The official seven-day views stay intact.
CREATE TEMP VIEW cr01 AS
WITH options(days) AS (VALUES(7),(5))
SELECT d.visit_id,d.brand,d.age_days,days,
 CASE WHEN d.confirmed=0 OR d.age_days IS NULL OR d.age_days<0 THEN 'Review'
      WHEN d.published=1 THEN 'Complete'
      WHEN d.age_days>=days THEN 'Follow up'
      ELSE 'Wait' END AS outcome
FROM decisions d CROSS JOIN options;
CREATE TEMP VIEW cr01_delta AS
SELECT b.visit_id,b.brand,b.age_days,b.outcome AS baseline,p.outcome AS proposed
FROM cr01 b JOIN cr01 p USING(visit_id)
WHERE b.days=7 AND p.days=5 AND b.outcome<>p.outcome;
SELECT * FROM cr01_delta ORDER BY visit_id;
