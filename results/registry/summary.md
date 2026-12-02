# Results registry

Built 2026-12-02 08:37 from `D:/Results/EEG` by `tools/results_registry.py build`. Regenerate rather than edit.

Cluster snapshots: hali 2026-11-20 09:05, iridis 2026-12-02 08:37

- Expected cells: 11600
- On the desktop: 9014 (77.7%)
- Missing: 2586

## Missing cells by state

`pull`: done on a cluster, not yet copied. `running`/`pending`: in the Slurm queue.
`submitted`: submitted, not in the queue at snapshot time (finishing or lost; the
runner resolves it next cycle). `waiting`: due for resubmission (e.g. a higher memory
tier). `queued`: in an experiment, not yet submitted. `failed`: the runner gave up
(reason in missing.csv). `unscheduled`: no started experiment on a snapshotted
cluster runs it (Hali experiments count only after `refresh hali`).

| state | cells |
| :--- | ---: |
| queued | 2004 |
| unscheduled | 337 |
| pending | 120 |
| failed | 73 |
| running | 47 |
| submitted | 3 |
| waiting | 2 |

## Classifiers with missing cells

| classifier | on desktop | expected | running | pending | submitted | waiting | queued | failed | unscheduled |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AttnSleep-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| EEGNet | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| EEGConformer | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| DeepConvNet | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| DeepSleepNet-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| SleepStagerBlanco2020-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| SeizureTransformer-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| USleep-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| MultiRocketHydra | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| MEDFormer-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| HybridNet-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| TCN-NB | 0 | 90 | 0 | 0 | 0 | 0 | 90 | 0 | 0 |
| ROCKET | 13 | 90 | 0 | 0 | 0 | 0 | 77 | 0 | 0 |
| MiniROCKET | 14 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 76 |
| LaBraM-random | 34 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 56 |
| LaBraM | 34 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 56 |
| CBraMod-random | 39 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| CBraMod | 39 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 51 |
| RiemannianMDM | 40 | 90 | 0 | 0 | 0 | 1 | 49 | 0 | 0 |
| CSP+LDA | 43 | 90 | 0 | 0 | 0 | 0 | 47 | 0 | 0 |
| CSP+SVM | 43 | 90 | 0 | 0 | 0 | 0 | 47 | 0 | 0 |
| RiemannianKNN | 43 | 90 | 0 | 0 | 0 | 1 | 46 | 0 | 0 |
| XDAWN | 44 | 90 | 0 | 0 | 0 | 0 | 46 | 0 | 0 |
| FCNN | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| LITETime-MV-norm | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| DisjointCNN | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| CNN-norm | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| IT-norm | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| MLP | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| H-InceptionTime | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| Encoder | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| ResNet | 0 | 44 | 0 | 0 | 0 | 0 | 44 | 0 | 0 |
| FreshPRINCE | 51 | 90 | 35 | 0 | 1 | 0 | 0 | 1 | 2 |
| HC2 | 6 | 44 | 0 | 0 | 0 | 0 | 38 | 0 | 0 |
| AUG-TANG-SVM-MOABB | 65 | 90 | 3 | 5 | 0 | 0 | 0 | 17 | 0 |
| HC2-500-pc | 70 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 20 |
| SCCNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| EEGTCNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| TDE | 71 | 90 | 0 | 0 | 0 | 0 | 2 | 17 | 0 |
| FBMSNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| ContraWR-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| BrainModule-NB | 71 | 90 | 0 | 13 | 0 | 0 | 6 | 0 | 0 |
| FBCNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| TIDNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| IFNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| SincShallowNet-NB | 71 | 90 | 0 | 0 | 0 | 0 | 19 | 0 | 0 |
| LITETime-MV | 73 | 90 | 4 | 5 | 0 | 0 | 4 | 4 | 0 |
| DrCIF | 73 | 90 | 0 | 0 | 0 | 0 | 2 | 13 | 2 |
| TRACE | 75 | 90 | 5 | 3 | 0 | 0 | 0 | 7 | 0 |
| EEGSimpleConv-NB | 77 | 90 | 0 | 9 | 0 | 0 | 4 | 0 | 0 |
| LaBraM-FT-random | 77 | 90 | 0 | 2 | 0 | 0 | 8 | 0 | 3 |
| RotationForest | 80 | 90 | 0 | 0 | 2 | 0 | 0 | 8 | 0 |
| CNN | 83 | 90 | 0 | 7 | 0 | 0 | 0 | 0 | 0 |
| XdawnCov-TS-SVM-MOABB | 84 | 90 | 0 | 4 | 0 | 0 | 0 | 2 | 0 |
| RiemannianKNN-OAS | 85 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |
| TemplateCCA-BP640 | 85 | 90 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| TRCA-BP640 | 85 | 90 | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-OAS | 85 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 4 |
| XdawnCov-MDM-MOABB | 85 | 90 | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| xDAWN-LDA-MOABB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| TSLR-MOABB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| EEGMiner-NB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| SVM | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| LogisticRegression | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| RandomForest | 86 | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| ERPCov-MDM-MOABB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| MDM-MOABB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| CSP-LDA-MOABB | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| CBraMod-FT-random | 86 | 90 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| EEGNet-NB | 87 | 90 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| EEGConformer-NB | 87 | 90 | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| CTNet-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Deep4Net-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| Catch22 | 88 | 90 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| SPARCNet-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| ShallowFBCSPNet-NB | 88 | 90 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| CSP+SVM-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| CSP+LDA-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| CSP+LDA-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| CSP+SVM-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| LogVar-SVM-MOABB | 89 | 90 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| RiemannianKNN-LWF | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-OAS-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianKNN-LWF-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-LWF-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-OAS-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianKNN-LWF-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianKNN-OAS-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianKNN-OAS-BP830 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-LWF | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| RiemannianMDM-LWF-BP140 | 89 | 90 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

## Use

```
python tools/results_registry.py refresh iridis   # or hali: snapshot task states
python tools/results_registry.py pull iridis      # refresh, fetch ready cells, rebuild
python tools/results_registry.py build            # offline rebuild
```

`pull` fetches only the files of cells the cluster reports as done and the desktop
lacks: test files for this registry, train files for registry/train. It never changes anything remote and never overwrites a local file.
