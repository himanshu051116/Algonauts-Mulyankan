# Recovery regression — independent CI reproduction

Source: [actual GitHub Actions job log](https://github.com/himanshu051116/Algonauts-Mulyankan/actions/runs/46535871242/job/142261551991) on [main commit 651ebf5a03efec02660f1e783cc7037f622358aa](https://github.com/himanshu051116/Algonauts-Mulyankan/tree/651ebf5a03efec02660f1e783cc7037f622358aa). Job conclusion: success. Output rows were extracted from the job log without rewriting their values. PostgreSQL runner image: `sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d`.

[Extracted CSV](recovery-ci-reproduction.csv)

```csv
run,case,expected,catalog_only,verified_restore,restore_verification_ms
1,valid,accept,accept,accept,186
1,wrong-data,reject,accept,reject,158
1,truncated,reject,accept,reject,70
1,missing,reject,reject,reject,
2,valid,accept,accept,accept,185
2,wrong-data,reject,accept,reject,185
2,truncated,reject,accept,reject,98
2,missing,reject,reject,reject,
3,valid,accept,accept,accept,181
3,wrong-data,reject,accept,reject,187
3,truncated,reject,accept,reject,99
3,missing,reject,reject,reject,
```

The catalog comparator was correct in 6/12 trials, the restore verifier in 12/12. All three valid inputs were accepted; all nine invalid inputs were rejected by the verifier. Valid restore verification durations: 186, 185 and 181 ms (median 185 ms). This is a separate CI environment, not a repeat measurement on the live AWS host. Do not compare the two timing medians as a performance gain. The original AWS results remain unchanged in [recovery-benchmark.csv](recovery-benchmark.csv).

Scope: synthetic tables and records only; no actual production backup, service recovery, or RTO/RPO verification.
