# Results registry

Built 2026-12-04 14:13 from `D:/Results/EEG` by `tools/results_registry.py build`. Regenerate rather than edit.

Cluster snapshots: hali 2026-12-03 08:07, iridis 2026-12-03 08:15

- Expected cells: 11777
- On the desktop: 9309 (79.0%)
- Missing: 2468

## Missing cells by state

`pull`: done on a cluster, not yet copied. `running`/`pending`: in the Slurm queue.
`submitted`: submitted, not in the queue at snapshot time (finishing or lost; the
runner resolves it next cycle). `waiting`: due for resubmission (e.g. a higher memory
tier). `queued`: in an experiment, not yet submitted. `failed`: the runner gave up
(reason in missing.csv). `unscheduled`: no started experiment on a snapshotted
cluster runs it (Hali experiments count only after `refresh hali`).

| state | cells |
| :--- | ---: |
| queued | 1985 |
| unscheduled | 337 |
| failed | 86 |
| submitted | 46 |
| pending | 12 |
| waiting | 2 |

## Classifiers with missing cells

| classifier | on desktop | expected | pending | submitted | waiting | queued | failed | unscheduled |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AttnSleep-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| DeepConvNet | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| SeizureTransformer-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| EEGConformer | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| DeepSleepNet-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| EEGNet | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| HybridNet-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| USleep-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| MultiRocketHydra | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| MEDFormer-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| TCN-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| SleepStagerBlanco2020-NB | 0 | 90 | 0 | 0 | 0 | 90 | 0 | 0 |
| ROCKET | 13 | 90 | 0 | 0 | 0 | 77 | 0 | 0 |
| MiniROCKET | 14 | 90 | 0 | 0 | 0 | 0 | 0 | 76 |
| LaBraM | 34 | 90 | 0 | 0 | 0 | 0 | 0 | 56 |
| LaBraM-random | 34 | 90 | 0 | 0 | 0 | 0 | 0 | 56 |
| CBraMod-random | 39 | 90 | 0 | 0 | 0 | 0 | 0 | 51 |
| CBraMod | 39 | 90 | 0 | 0 | 0 | 0 | 0 | 51 |
| RiemannianMDM | 40 | 90 | 0 | 0 | 1 | 49 | 0 | 0 |
| RiemannianKNN | 43 | 90 | 0 | 0 | 1 | 46 | 0 | 0 |
| CSP+LDA | 43 | 90 | 0 | 0 | 0 | 47 | 0 | 0 |
| CSP+SVM | 43 | 90 | 0 | 0 | 0 | 47 | 0 | 0 |
| XDAWN | 44 | 90 | 0 | 0 | 0 | 46 | 0 | 0 |
| LITETime-MV-norm | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| ResNet | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| MLP | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| Encoder | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| FCNN | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| DisjointCNN | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| H-InceptionTime | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| IT-norm | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| CNN-norm | 0 | 44 | 0 | 0 | 0 | 44 | 0 | 0 |
| HC2 | 6 | 44 | 0 | 0 | 0 | 38 | 0 | 0 |
| LaBraM-LP | 55 | 87 | 12 | 0 | 0 | 20 | 0 | 0 |
| FreshPRINCE | 66 | 90 | 0 | 3 | 0 | 0 | 19 | 2 |
| HC2-500-pc | 70 | 90 | 0 | 0 | 0 | 0 | 0 | 20 |
| AUG-TANG-SVM-MOABB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 |
| TIDNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| TDE | 71 | 90 | 0 | 0 | 0 | 2 | 17 | 0 |
| IFNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| SincShallowNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| SCCNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| FBCNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| ContraWR-NB | 71 | 90 | 0 | 2 | 0 | 17 | 0 | 0 |
| FBMSNet-NB | 71 | 90 | 0 | 0 | 0 | 19 | 0 | 0 |
| DrCIF | 73 | 90 | 0 | 0 | 0 | 2 | 13 | 2 |
| LITETime-MV | 76 | 90 | 0 | 8 | 0 | 2 | 4 | 0 |
| EEGTCNet-NB | 77 | 90 | 0 | 11 | 0 | 2 | 0 | 0 |
| RotationForest | 80 | 90 | 0 | 2 | 0 | 0 | 8 | 0 |
| CNN | 83 | 90 | 0 | 7 | 0 | 0 | 0 | 0 |
| SVM | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |
| RiemannianMDM-OAS | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |
| RiemannianKNN-OAS | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |
| RandomForest | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |
| LogisticRegression | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 4 |
| EEGNet-NB | 87 | 90 | 0 | 3 | 0 | 0 | 0 | 0 |
| EEGConformer-NB | 87 | 90 | 0 | 3 | 0 | 0 | 0 | 0 |
| LaBraM-FT-random | 87 | 90 | 0 | 0 | 0 | 0 | 0 | 3 |
| XdawnCov-TS-SVM-MOABB | 88 | 90 | 0 | 0 | 0 | 0 | 2 | 0 |
| CTNet-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 |
| Catch22 | 88 | 90 | 0 | 0 | 0 | 0 | 2 | 0 |
| Deep4Net-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 |
| ShallowFBCSPNet-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 |
| EEGSimpleConv-NB | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 |
| LogVar-SVM-MOABB | 89 | 90 | 0 | 0 | 0 | 0 | 1 | 0 |
| XdawnCov-MDM-MOABB | 89 | 90 | 0 | 0 | 0 | 0 | 1 | 0 |

## Use

```
python tools/results_registry.py refresh iridis   # or hali: snapshot task states
python tools/results_registry.py pull iridis      # refresh, fetch ready cells, rebuild
python tools/results_registry.py build            # offline rebuild
```

`pull` fetches only the files of cells the cluster reports as done and the desktop
lacks: test files for this registry, train files for registry/train. It never changes anything remote and never overwrites a local file.
