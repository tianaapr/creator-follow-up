# Desktop verification · 27 December 2026

**PASS** · Windows Power BI Desktop · Fixed fictional sample for 10 December 2026 (Sydney).

After recalculating the local model, I ran the full [audit query](../report/CreatorOps.SemanticModel/DAXQueries/CreatorOps-Audit.dax) in DAX query view on CreatorLocal.pbip. Desktop returned four result sets. The first result showed the following values.

| Result | Visits counted | Due | Done | Review | Rate |
|---|---:|---:|---:|---:|---:|
| PASS | 36 | 11 | 14 | 4 | 38.9% |

The query only returns PASS if all 36 visit identifiers are distinct, the DAX decisions match the expected SQLite rows in both directions, the six brand summaries match and the measures reconcile. Seven visits were waiting (36 minus 11, 14 and 4).

To repeat the check, open the fixed project with its report and semantic model folders in place. Refresh, clear selections and run the entire query. Inspect the verdict first, then the brand totals and the missing and unexpected rows. If the verdict changes, follow the [support notes](../docs/support.md).

The expected rows are embedded in the query. This check tests alignment with the fixed SQL output. It does not validate a live connection, later snapshots, the original Power Query import or business approval. The [SQLite tests](uat.csv) cover the policy boundaries separately.
