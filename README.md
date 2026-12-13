# PR assets

Evidence files linked from pull requests to `harbor-index/adapters`. Not part of any adapter.

## trialagentbench

Oracle run of the TrialAgentBench (TrialEval) adapter on all 84 tasks, 2026-12-09.

- Harbor 0.27.0, local Docker on arm64, one trial at a time.
- 84 trials, 0 exceptions, reward 1.0 on all 84, runtime 2 h 30 min 41 s.
- `trialagentbench/config.yaml`: the job configuration (`run_trialagentbench.yaml` of the adapter).
- `trialagentbench/oracle/trialagentbench-oracle/`: the job folder as Harbor wrote it.
- `trialagentbench/oracle/console.txt`: the closing lines of the run's console log.
- `trialagentbench/oracle/console.png`: the same lines rendered as an image.
