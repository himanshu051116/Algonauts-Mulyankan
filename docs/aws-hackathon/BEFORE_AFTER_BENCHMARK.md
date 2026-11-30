# Before and after benchmark

On 30 November 2026, an isolated PostgreSQL container ran the catalog-only comparison and the new restore verification against the same synthetic archives. The runner used the same PostgreSQL 16 image ID as the AWS workload. It had no network, listened on no TCP socket, and used disposable storage. No production records or backup artifacts were accessed. [Raw test results](evidence/recovery-benchmark.csv)

The catalog-only method runs `pg_restore --list`. It is a reproduced comparison of what an archive inventory can establish. The AWS pilot had no verified restore routine before the audit, so these results do not represent historic production measurements.

| Metric | Baseline | Improved result | Absolute change | Percentage change | Evidence | Test conditions |
| --- | --- | --- | --- | --- | --- | --- |
| Invalid inputs accepted | 6/9 (66.7%) | 0/9 (0%) | −66.7 percentage points | −100% relative | CSV, wrong-data, truncated and missing rows | Same image, synthetic inputs and three repetitions |
| Correct verdicts | 6/12 (50%) | 12/12 (100%) | +50 percentage points | +100% relative | All CSV rows against expected | Four cases per repetition |
| Valid-input restore verification duration | Not applicable | Median 235 ms, range 197–259 ms | — | — | Valid CSV rows | Starts after the isolated destination is created. Measures restore and digest verification only. |

The successful fixture included two synthetic proposals and 46 criterion outcomes. The wrong-data archive was structurally readable with one outcome changed. The truncated archive preserved the readable catalog while losing data. The missing case had no input. The timings verify the synthetic runner's restore step and exclude whole-application recovery.

```sh
docker pull postgres:16-alpine
bash scripts/backup/verify-postgres-recovery.sh
```

The AWS experiment verified that no rehearsal container remained.
