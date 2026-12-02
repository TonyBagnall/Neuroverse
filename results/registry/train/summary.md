# Train file registry

`trainResample0.csv` for Arsenal, DrCIF, DrCIF-500, STC-aeon, TDE, TRACE on every dataset. Only experiments
with train_files = true count. The test registry is one level up.

Built 2026-12-02 08:37 from `D:/Results/EEG` by `tools/results_registry.py build`. Regenerate rather than edit.

Cluster snapshots: hali 2026-11-20 09:05, iridis 2026-12-02 08:37

- Expected cells: 540
- On the desktop: 489 (90.6%)
- Missing: 51

## Missing cells by state

`pull`: done on a cluster, not yet copied. `running`/`pending`: in the Slurm queue.
`submitted`: submitted, not in the queue at snapshot time (finishing or lost; the
runner resolves it next cycle). `waiting`: due for resubmission (e.g. a higher memory
tier). `queued`: in an experiment, not yet submitted. `failed`: the runner gave up
(reason in missing.csv). `unscheduled`: no started experiment on a snapshotted
cluster runs it (Hali experiments count only after `refresh hali`).

| state | cells |
| :--- | ---: |
| failed | 37 |
| running | 5 |
| queued | 4 |
| pending | 3 |
| unscheduled | 2 |

## Classifiers with missing cells

| classifier | on desktop | expected | running | pending | queued | failed | unscheduled |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TDE | 71 | 90 | 0 | 0 | 2 | 17 | 0 |
| DrCIF | 73 | 90 | 0 | 0 | 2 | 13 | 2 |
| TRACE | 75 | 90 | 5 | 3 | 0 | 7 | 0 |

## Use

```
python tools/results_registry.py refresh iridis   # or hali: snapshot task states
python tools/results_registry.py pull iridis      # refresh, fetch ready cells, rebuild
python tools/results_registry.py build            # offline rebuild
```

`pull` fetches only the files of cells the cluster reports as done and the desktop
lacks: test files for this registry, train files for registry/train. It never changes anything remote and never overwrites a local file.
