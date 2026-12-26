# A three-minute demonstration

## 0:00–0:35 · Start with a decision

Open report/dashboard.html. “I built a small reporting exercise with fictional creator visits. The question was who needed a follow-up at the end of 10 December. There were 36 visits. Eleven needed follow-up, 14 were complete, seven were still waiting and four needed review.”

## 0:35–1:10 · Show the two priorities

Select Kite. “If I were assigning people to brands, I’d start here. Kite has four outstanding visits. If I were working through individual cases, I’d start with V36 at Vale. It’s the oldest at 21 days.” Reset before comparing brands.

## 1:10–1:50 · Explain an exception

Choose Juniper and switch Queue to Review. “This brand has nothing due, but V18 still needs attention. There’s a live post and no confirmed visit. I’d ask operations to check the record before taking any action.” Reset. In report/unmatched.csv, show why V99 stays outside the 36 visits.

## 1:50–2:30 · Trace a requirement

Open evidence/uat.csv. Find BR04 and compare V01, V02 and V03. “I tested the day before, the exact day and the day after the threshold. I also checked a removed post and two updates with the same timestamp.” In report/creator.sql, point out the cut-off before ROW_NUMBER and the left join.

## 2:30–3:00 · Close with evidence and limitations

Open report/CreatorLocal.pbip in Windows Power BI Desktop, or show the six figures in the report notes. “I compared the DAX decision with SQLite for each visit. After a manual recalculation there were no differences. The completion rate is 14 out of 36, or 38.9%. I used a fixed sample. The local rebuild is a separate exercise. I haven’t connected a production database.”

## Follow-up questions

**What did you do as a BA?** I defined the decision, the unit of analysis and the order of the rules. Then I linked each requirement to examples so someone could challenge it.

**How would you investigate a discrepancy?** I’d confirm the reporting date and filters, compare the visit ID and latest event on both sides, then check the relationship and refresh state. I’d hold the affected queue until the difference was explained.

**What would you report to a project lead?** I’d distinguish the checks that passed from the outstanding business decision. I’d ask the owner to confirm the threshold, assign someone to resolve the exceptions and agree a rollback point before rollout.

**Did AI help?** Yes. I used AI to help develop the code, documentation and tests. I can demonstrate how the rules work and explain the limits of the results.

**What was the impact?** The exercise identified 11 candidates and four review cases. It didn’t measure time saved or customer outcomes. In a pilot I’d track incorrect reminders and average time spent reviewing each queue.
