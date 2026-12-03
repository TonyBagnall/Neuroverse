# Neuroverse

**Neuroverse** is an open benchmark and interactive leaderboard for electroencephalogram (EEG) time series classification. Its primary benchmark contains **90 public problems** across motor imagery, clinical EEG and cognitive EEG, with 30 in each group. The extended study covers 115 scalp EEG problems, and the archive registers 133 datasets. The [16 headline classifiers](docs/primary-16-classifiers.md) are the four from each family in the JNE bake-off. The general time series classifiers are HC2, Arsenal, STC and MR-Hydra. The expanded leaderboard also includes DrCIF, which contributes to HC2.

<p align="center">
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/index.html"><strong>Benchmark website</strong></a>
  &middot;
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html"><strong>Overall Score Matrix (90 / 115 &times; 86)</strong></a>
  &middot;
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html"><strong>Problem Explorer</strong></a>
  &middot;
  <a href="docs/core-90-datasets.md"><strong>Core 90 Table</strong></a>
  &middot;
  <a href="results/neuroverse/paper-core90.csv"><strong>Paper Results</strong></a>
  &middot;
  <a href="docs/cognitive-30-results.md"><strong>Cognitive 30 Results</strong></a>
  &middot;
  <a href="docs/primary-16-classifiers.md"><strong>Primary 16 Classifiers</strong></a>
  &middot;
  <a href="docs/datasets.md">Datasets</a>
  &middot;
  <a href="docs/evaluation.md">Evaluation</a>
  &middot;
  <a href="docs/leaderboard.md">Domain Tables</a>
  &middot;
  <a href="Repositories.md">External Benchmarks</a>
</p>

The original 30 datasets and initial benchmark study are described in [Time Series Machine Learning for Classifying Electroencephalograms](https://data.mlr.press/assets/pdf/v03-8.pdf) (Rushbrooke, Sami, Middlehurst and Bagnall, *Journal of Data-centric Machine Learning Research*, 2026; archived in [`results/neuroverse_paper_2026/`](results/neuroverse_paper_2026/)). If you use the archive or these results, please cite `CITATION.cff`.

### Part of the Multiverse

Neuroverse is part of the [Multiverse](https://github.com/aeon-toolkit/multiverse), the archive for multivariate time series classification described in [The Multiverse of Time Series Machine Learning: an Archive for Multivariate Time Series Classification](https://arxiv.org/abs/2603.20352) (`arXiv:2603.20352`). The published open subset corresponds to `eeg2026` in `aeon`, kept in a dedicated repository because EEG problems have domain-specific montages, protocols, and classifier families.

This repository stands alone (no dependency on the `multiverse` package) while supporting lossless conversion between wide summary matrices (`results/neuroverse/<metric>.csv`) and Multiverse per-estimator directories (`<estimator>/<estimator>_<metric>.csv`).

---

## Leaderboard

<!-- LEADERBOARD:START -->
#### Headline Leaderboard: 16 Primary Study Classifiers on Core 90 (30 MI + 30 Clinical + 30 Cognitive)

| # | Classifier | Paradigm | Family | Cov. | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | Hybrid | 90/90 | **5.38** | **54.95%** | **52.55%** | **0.6604** | **0.897** | 12 |
| 2 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 5.79 | 54.69% | 51.30% | 0.6443 | 4.321 | 5 |
| 3 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 6.18 | 52.83% | 52.32% | 0.6470 | 1.124 | 20 |
| 4 | `STC` | General TSML | ShapeletBased | 90/90 | 6.81 | 53.63% | 50.09% | 0.6374 | 0.934 | 8 |
| 5 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 7.95 | 50.60% | 50.78% | 0.6332 | 0.933 | 10 |
| 6 | `MRHydra` | General TSML | ConvolutionBased | 90/90 | 8.11 | 52.14% | 49.69% | 0.5821 | 17.249 | 8 |
| 7 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 8.20 | 50.41% | 50.64% | 0.6355 | 1.076 | 4 |
| 8 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 8.81 | 50.37% | 48.45% | 0.5949 | 2.205 | 4 |
| 9 | `LUNA-FT` | EEG Foundation | DeepLearning | 90/90 | 9.28 | 48.08% | 48.23% | 0.6116 | 0.982 | 1 |
| 10 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 9.40 | 48.41% | 48.58% | 0.6133 | 0.939 | 2 |
| 11 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 9.41 | 49.41% | 47.85% | 0.6025 | 1.254 | 6 |
| 12 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 9.42 | 50.04% | 47.73% | 0.6035 | 1.584 | 7 |
| 13 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 9.56 | 48.83% | 48.27% | 0.6011 | 1.007 | 3 |
| 14 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 9.88 | 47.68% | 48.55% | 0.6141 | 0.985 | 2 |
| 15 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 10.18 | 47.29% | 47.37% | 0.5931 | 1.004 | 1 |
| 16 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 11.65 | 44.14% | 44.39% | 0.5575 | 1.034 | 2 |

*16 of 16 primary-study classifiers meet &ge;80% coverage (72/90 problems), evaluated strictly on their 90 shared completed problems (resample 0, ordered by mean accuracy rank).*

#### 30 / 30 / 30 Core Benchmark & Extended BCI Summary

| Benchmark Scope | Problems (Common) | #1 Headline | #2 Headline | #3 Headline | Best EEG-Specific (of 86) |
|---|---:|---|---|---|---|
| **Core 90 (30/30/30)** | 90 (90) | `HC2` (54.9%) | `Arsenal` (54.7%) | `REVE-FT` (52.8%) | `REVE-FT` (#3/70, 55.4%) |
| **Motor Imagery** | 30 (30) | `REVE-FT` (57.7%) | `HC2` (56.7%) | `Arsenal` (55.7%) | `REVE-FT` (#1/82, 62.1%) |
| **Clinical** | 30 (30) | `Arsenal` (60.0%) | `STC` (60.2%) | `TSLR-NB` (59.9%) | `EEGInceptionMI-NB` (#2/70, 61.3%) |
| **Cognitive** | 30 (30) | `HC2` (49.3%) | `Arsenal` (48.4%) | `REVE-FT` (47.2%) | `REVE-FT` (#1/78, 50.8%) |
| **All Scalp EEG** | 115 (103) | `HC2` (56.0%) | `Arsenal` (55.2%) | `STC` (54.5%) | `EEGNeX-NB` (#9/73, 52.8%) |
| **BCI (All)** | 54 (43) | `HC2` (58.7%) | `Arsenal` (56.6%) | `STC` (56.0%) | `EEGNeX-NB` (#9/74, 53.5%) |
| **Motor Execution** | 6 (6) | `Arsenal` (60.2%) | `HC2` (61.2%) | `STC` (58.9%) | `TCFormer-NB` (#3/75, 70.2%) |
| **ERP / P300** | 8 (7) | `HC2` (80.9%) | `Arsenal` (80.8%) | `STC` (79.7%) | `TRCSP-LDA-MOABB` (#8/67, 76.2%) |
| **VEP / SSVEP** | 6 (4) | `LaBraM-FT` (67.7%) | `HC2` (36.9%) | `STC` (33.2%) | `XdawnCov-TS-SVM-MOABB` (#2/74, 55.3%) |
| **Speech BCI** | 4 (4) | `STC` (30.1%) | `HC2` (31.0%) | `CoSpectraLR-NB` (26.4%) | `RiemannianKNN-OAS-BP140` (#6/75, 30.2%) |
| **Sleep Staging** | 1 (1) | `HC2` (66.6%) | `CoSpectraLR-NB` (65.0%) | `LaBraM-FT` (63.4%) | `CoSpectraLR-NB` (#3/51, 65.0%) |

#### Full Expanded Classifier Leaderboard: Core 90 (70 Distinct Classifiers on 51 Shared Problems)

| # | Classifier | Paradigm | Family | Cov. | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | Hybrid | 90/90 | **15.09** | **56.11%** | 53.53% | **0.6691** | **0.875** | 4 |
| 2 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 17.28 | 55.73% | 52.46% | 0.6564 | 4.415 | 1 |
| 3 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 18.76 | 55.35% | **54.06%** | 0.6618 | 1.042 | 10 |
| 4 | `DrCIF` | General TSML | IntervalBased | 90/90 | 20.30 | 54.08% | 50.28% | 0.6462 | 0.926 | 2 |
| 5 | `STC` | General TSML | ShapeletBased | 90/90 | 21.74 | 54.05% | 50.74% | 0.6433 | 0.911 | 1 |
| 6 | `QUANT` | General TSML | IntervalBased | 90/90 | 23.20 | 53.76% | 49.99% | 0.6280 | 1.354 | 1 |
| 7 | `RDST` | General TSML | ShapeletBased | 90/90 | 24.08 | 53.18% | 49.84% | 0.5817 | 16.875 | 2 |
| 8 | `MRHydra` | General TSML | ConvolutionBased | 90/90 | 25.38 | 52.92% | 50.33% | 0.5843 | 16.969 | 3 |
| 9 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 26.88 | 51.48% | 51.87% | 0.6382 | 0.917 | 5 |
| 10 | `RotationForest` | Tabular | Tabular | 80/90 | 27.48 | 51.43% | 47.87% | 0.6035 | 0.979 | 4 |
| 11 | `EEGInceptionMI-NB` | EEG Supervised DL | DeepLearning | 90/90 | 27.57 | 51.76% | 50.90% | 0.6332 | 1.047 | 1 |
| 12 | `TSSVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 28.01 | 52.48% | 48.81% | 0.6145 | 1.215 | 1 |
| 13 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 28.52 | 51.68% | 51.09% | 0.6318 | 1.014 | 0 |
| 14 | `TSception-NB` | EEG Supervised DL | DeepLearning | 90/90 | 28.90 | 50.97% | 50.60% | 0.6196 | 0.923 | 1 |
| 15 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 29.43 | 51.22% | 48.81% | 0.6182 | 1.421 | 0 |
| 16 | `DLCSP-shLDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.08 | 51.77% | 47.72% | 0.6026 | 0.953 | 1 |
| 17 | `DE-SVM` | EEG Classical | FeatureBased | 90/90 | 30.30 | 51.11% | 47.59% | 0.6070 | 1.083 | 1 |
| 18 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | FeatureBased | 88/90 | 30.59 | 50.33% | 47.25% | 0.5811 | 1.323 | 0 |
| 19 | `TSLR-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.97 | 51.33% | 48.91% | 0.6192 | 1.602 | 1 |
| 20 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 31.44 | 50.93% | 49.34% | 0.6086 | 2.070 | 1 |
| 21 | `CSP-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 31.65 | 51.41% | 47.51% | 0.5980 | 0.972 | 1 |
| 22 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 31.80 | 49.53% | 48.72% | 0.6018 | 1.015 | 0 |
| 23 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 31.86 | 50.29% | 50.47% | 0.6254 | 0.942 | 0 |
| 24 | `TSEN-MOABB` | EEG Classical | FeatureBased | 90/90 | 31.88 | 51.15% | 48.82% | 0.6155 | 1.538 | 1 |
| 25 | `CSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 31.91 | 52.17% | 48.59% | 0.6121 | 1.051 | 2 |
| 26 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 32.25 | 50.10% | 48.07% | 0.6001 | 1.156 | 0 |
| 27 | `EEGSimpleConv-NB` | EEG Supervised DL | DeepLearning | 89/90 | 32.38 | 50.56% | 49.14% | 0.6113 | 0.964 | 1 |
| 28 | `LUNA-FT` | EEG Foundation | DeepLearning | 90/90 | 32.38 | 49.47% | 49.01% | 0.6100 | 0.959 | 0 |
| 29 | `BrainModule-NB` | EEG Supervised DL | DeepLearning | 90/90 | 32.91 | 50.09% | 49.18% | 0.6011 | 0.972 | 0 |
| 30 | `SPARCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 33.08 | 49.24% | 48.83% | 0.6095 | 1.001 | 0 |
| 31 | `EEGConformer-NB` | EEG Supervised DL | DeepLearning | 87/90 | 33.28 | 49.56% | 49.81% | 0.6210 | 0.963 | 1 |
| 32 | `Catch22` | General TSML | FeatureBased | 88/90 | 34.12 | 49.49% | 45.45% | 0.5771 | 0.932 | 0 |
| 33 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 34.16 | 49.81% | 49.03% | 0.6042 | 0.914 | 1 |
| 34 | `FBCSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 34.17 | 50.35% | 46.83% | 0.5801 | 1.062 | 0 |
| 35 | `Deep4Net-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.66 | 48.74% | 48.73% | 0.6060 | 0.959 | 0 |
| 36 | `FgMDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 34.89 | 49.41% | 47.48% | 0.6020 | 0.947 | 0 |
| 37 | `CTNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 35.21 | 49.58% | 49.06% | 0.6114 | 1.147 | 0 |
| 38 | `TRACE` | EEG Classical | DistanceBased | 81/90 | 35.32 | 49.32% | 47.33% | 0.5830 | 6.817 | 0 |
| 39 | `ShallowFBCSPNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 35.86 | 48.13% | 47.51% | 0.5862 | 1.206 | 0 |
| 40 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 36.70 | 48.50% | 48.20% | 0.5855 | 0.964 | 1 |
| 41 | `LogVar-SVM-MOABB` | EEG Classical | FeatureBased | 89/90 | 37.37 | 48.48% | 45.03% | 0.5724 | 1.479 | 0 |
| 42 | `LogVar-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 37.77 | 48.07% | 45.45% | 0.5703 | 1.847 | 0 |
| 43 | `EEGNet-NB` | EEG Supervised DL | DeepLearning | 87/90 | 37.92 | 47.76% | 48.25% | 0.5931 | 0.923 | 0 |
| 44 | `EEGInceptionERP-NB` | EEG Supervised DL | DeepLearning | 90/90 | 38.48 | 47.53% | 48.17% | 0.5902 | 0.926 | 0 |
| 45 | `LITETime-MV` | General TSML | DeepLearning | 76/90 | 38.97 | 48.26% | 46.24% | 0.5884 | 3.063 | 1 |
| 46 | `CNN` | General TSML | DeepLearning | 83/90 | 39.48 | 47.55% | 44.47% | 0.5446 | 3.397 | 0 |
| 47 | `EEGPT-FT` | EEG Foundation | DeepLearning | 90/90 | 39.59 | 47.00% | 45.98% | 0.5811 | 1.028 | 1 |
| 48 | `MDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 40.00 | 48.53% | 47.02% | 0.6018 | 2.933 | 1 |
| 49 | `SVM` | Tabular | Tabular | 86/90 | 40.58 | 46.51% | 42.63% | 0.5343 | 1.127 | 0 |
| 50 | `ERPCov-MDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 40.64 | 48.24% | 47.01% | 0.5924 | 4.240 | 0 |
| 51 | `InceptionTime` | General TSML | DeepLearning | 90/90 | 40.67 | 47.11% | 45.58% | 0.5689 | 3.227 | 2 |
| 52 | `ATCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.50 | 47.75% | 47.33% | 0.5817 | 0.934 | 0 |
| 53 | `BIOT-FT` | EEG Foundation | DeepLearning | 90/90 | 41.69 | 47.43% | 46.80% | 0.5838 | 1.000 | 1 |
| 54 | `AttentionBaseNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.71 | 47.20% | 47.25% | 0.5768 | 0.939 | 0 |
| 55 | `RandomForest` | Tabular | Tabular | 86/90 | 41.91 | 46.49% | 42.92% | 0.5368 | 1.216 | 0 |
| 56 | `XdawnCov-MDM-MOABB` | EEG Classical | DistanceBased | 89/90 | 42.11 | 47.80% | 46.76% | 0.5892 | 1.269 | 2 |
| 57 | `MSCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 42.94 | 45.86% | 46.41% | 0.5612 | 0.963 | 0 |
| 58 | `LogisticRegression` | Tabular | Tabular | 86/90 | 43.06 | 45.54% | 44.42% | 0.5487 | 5.508 | 1 |
| 59 | `EEGITNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.41 | 45.07% | 46.65% | 0.5753 | 0.948 | 0 |
| 60 | `RiemannianKNN-OAS-BP140` | EEG Classical | DistanceBased | 90/90 | 43.74 | 46.34% | 45.15% | 0.5531 | 7.401 | 1 |
| 61 | `BDTCN-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.78 | 45.26% | 45.13% | 0.5482 | 0.956 | 0 |
| 62 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 44.76 | 45.88% | 45.45% | 0.5523 | 0.990 | 0 |
| 63 | `MSVTNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 45.77 | 45.55% | 46.13% | 0.5628 | 0.995 | 0 |
| 64 | `xDAWN-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 47.75 | 44.17% | 42.28% | 0.5131 | 8.733 | 0 |
| 65 | `EEGMiner-NB` | EEG Supervised DL | DeepLearning | 90/90 | 47.90 | 44.17% | 44.48% | 0.5415 | 0.995 | 0 |
| 66 | `EEGTCNet-NB` | EEG Supervised DL | DeepLearning | 77/90 | 49.15 | 43.91% | 43.70% | 0.5369 | 0.954 | 0 |
| 67 | `TRCA-BP640` | EEG Classical | DistanceBased | 90/90 | 49.87 | 42.24% | 42.40% | 0.5143 | 1.199 | 0 |
| 68 | `SyncNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 50.42 | 43.21% | 42.37% | 0.5017 | 0.983 | 0 |
| 69 | `FBTRCA` | EEG Classical | DistanceBased | 90/90 | 51.98 | 42.17% | 42.28% | 0.5205 | 1.528 | 2 |
| 70 | `TemplateCCA-BP640` | EEG Classical | DistanceBased | 90/90 | 53.58 | 41.56% | 42.11% | 0.5120 | 0.972 | 0 |

*Full distinct-classifier pool (86 canonical classifiers; 119 total configurations including preprocessing, probe, and random-weight controls in the interactive dashboard).*
<!-- LEADERBOARD:END -->

### Interactive Views

Rebuilt automatically via `python -m neuroverse.experiments.tables`, which generates three self-contained interactive HTML dashboards in [`results/neuroverse/`](results/neuroverse/) (each including an interactive **Download Results** modal in the top navigation bar):

- **[Leaderboard](results/neuroverse/leaderboard.html)** opens with the 16 paper classifiers on the Core90 benchmark. Choose a problem group or classifier pool to expand the comparison. Open **Ranking and filters** for coverage and column options.
- **[`results/neuroverse/matrix.html`](results/neuroverse/matrix.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html)): Interactive **90 (or 115) Problems &times; 16 / 86 / 119 Classifiers** score matrix grouped by problem type and algorithm paradigm, with metric switching (`Balanced Accuracy`, `Accuracy`, `AUROC`, `Log Loss`), row-normalised or baseline-gain heatmap shading, and multi-metric hover tooltips.
- **[`results/neuroverse/datasets.html`](results/neuroverse/datasets.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html)): Per-problem explorer comparing the training-majority `Default` baseline, median, ceiling, winning algorithm, and spread across the Core 90 and Extended 115 tasks.
- Full Headline and Expanded Top-15 Markdown tables per problem type are also written to [`docs/leaderboard.md`](docs/leaderboard.md).

---

## Installation

```bash
pip install neuroverse
```

Or install from source:

```bash
git clone https://github.com/TonyBagnall/Neuroverse.git
cd Neuroverse
pip install -e .
```

## Quick start

### Download & query benchmark results interactively

Results can be queried directly in Python, exported via an interactive CLI wizard (`neuroverse-results`), or downloaded from the **Download Results** button in any dashboard HTML page. When installed standalone via `pip`, `neuroverse` automatically fetches and caches the published CSVs from GitHub:

```python
import neuroverse as nv

# 1. Load the 16 headline classifiers on the primary 30/30/30 (90-problem) split
balacc = nv.load_results(metric="balacc", split="core90", estimators="headline")

# 2. Load a ranked league table or tidy long-form table across all 86 distinct classifiers
league = nv.load_results(metric="balacc", split="MI", estimators="canonical", format="league")
tidy = nv.load_results(metric="all", split="core90", estimators="canonical", format="long")

# 3. Export a filtered directory of wide CSVs, Multiverse folders, or JSON to disk
nv.download_results("my_eeg_results", format="wide", split="core90", estimators="headline")
```

From the terminal, launch the interactive selector or pass flags directly:

```bash
neuroverse-results                                                                          # interactive wizard
neuroverse-results --list                                                                   # list splits & pools
neuroverse-results --split core90 --estimators headline --preview                           # print ranked table
neuroverse-results --split MI --estimators canonical --format long --out mi_results.csv     # save tidy CSV
```

### Explore datasets by problem type

The repository registers 133 problems in `neuroverse.datasets.neuroverse`:
- **`neuroverse_study` / `neuroverse_90`** (`90` primary open-access scalp EEG problems, listed in [`eeg.txt`](eeg.txt) with full dimensions and upstream source links in [`docs/core-90-datasets.md`](docs/core-90-datasets.md)): symmetric **`30 / 30 / 30`** split across **Motor Imagery** (`30`), **Clinical** (`30`), and **Cognitive** (`30`).
- **`neuroverse_114` / `neuroverse_extended`** (`115` open-access scalp EEG problems, listed in [`eeg_114.txt`](eeg_114.txt)): adds the remaining `24` BCI tasks (`ME` `6`, `ERP` `8`, `VEP` `6`, `Speech` `4`) plus `1` Sleep staging task (`HaaglandenSleepStages`), excluding MEG (`4`), ECoG (`1`), restricted-access files (`FibroLiverpool`, `FibroUEA`), and excluded legacy/single-subject/duplicate scalp EEG tasks.
- **`neuroverse_paper`** (`30` problems): the Rushbrooke et al. (2026) DMLR benchmark (`28` open on Zenodo as `neuroverse_open` / `aeon`'s `eeg2026`, plus `2` restricted fibromyalgia cohorts archived in [`results/neuroverse_paper_2026/`](results/neuroverse_paper_2026/)).

```python
from aeon.datasets import load_classification
from neuroverse.datasets import by_type, metadata, neuroverse_114, neuroverse_study

print(len(neuroverse_study), len(by_type("MI")), len(by_type("Clinical")), len(by_type("Cognitive")))
print(len(neuroverse_114))
print(metadata().loc["ImaginedFeetHands"])

X_train, y_train = load_classification("ImaginedFeetHands", split="train")
X_test, y_test = load_classification("ImaginedFeetHands", split="test")
```

For local preparations (across `D:/Data/EEG/` and overflow storage `C:/Data/EEG/`), load `.ts` files directly via `aeon.datasets.load_from_ts_file`, e.g. `load_from_ts_file("D:/Data/EEG/ImaginedLeftRightHand/ImaginedLeftRightHand_TRAIN.ts")`. Always use the supplied fixed train/test split (`resample 0`); see [`docs/datasets.md`](docs/datasets.md) and [`docs/dataset-provenance.md`](docs/dataset-provenance.md).

### Rebuild a problem from public source

RestingEyeState, ArithmeticDifficulty and NBackDifficulty can be rebuilt from
pinned public releases, saved in the Neuroverse archive format, or passed
directly to a classifier in memory.
See [source loading](docs/source-loading.md) for the commands and hash checks.
The [EEG classification notebook](examples/eeg_classification_pipeline.ipynb)
runs offline with a bundled 20-case sample, then shows how to rebuild and
evaluate the full RestingEyeState problem.

### Train and test a classifier

```python
from aeon.classification.convolution_based import MultiRocketHydraClassifier

clf = MultiRocketHydraClassifier(random_state=0)
clf.fit(X_train, y_train)
print(clf.score(X_test, y_test))
```

Neuroverse holds benchmark metadata and results only (no classifier implementation code belongs in this repository):
- EEG-specific classifiers (Riemannian pipelines, CSP/xDAWN/CCA/TRCA, Braindecode wrappers, and pretrained EEG foundation models) live in [`aeon-neuro`](https://github.com/aeon-toolkit/aeon-neuro).
- Ports of general multivariate time series classifiers outside `aeon` live in [`multiverse.classification`](https://github.com/aeon-toolkit/multiverse/tree/main/multiverse/classification).
- General time series classifiers (`HC2`, `MRHydra`, `Arsenal`, `QUANT`, `DrCIF`, `STC`, `RDST`, `TDE`, `Catch22`, `FreshPRINCE`, `InceptionTime`, `RotationForest`) live in [`aeon`](https://github.com/aeon-toolkit/aeon).

### Query individual metric series

```python
from neuroverse.experiments.tables import compute_league_table, load_metric

print(load_metric("HC2", "balacc")["ImaginedFeetHands"])
```

### Refresh results and rebuild the dashboard

Results are generated on fixed `testResample0.csv` splits with [`tsml_eval`](https://github.com/time-series-machine-learning/tsml-eval):

```bash
python -m neuroverse.experiments.run_benchmark                        # run tsml-eval experiments
python -m neuroverse.experiments.ingest --wide-from D:/Results/EEG    # export wide summary CSVs
python -m neuroverse.experiments.tables                               # rebuild HTML + Markdown tables
```

See [`docs/evaluation.md`](docs/evaluation.md) for metric definitions, baseline rules, and Multiverse export options.

## Repository layout

```text
Neuroverse/
├── docs/                        # Dataset provenance, taxonomy, evaluation & domain tables
├── results/
│   ├── neuroverse/              # Wide CSVs (86 distinct classifiers, 119 configs; 16 headline) & HTML suite
│   ├── neuroverse_paper_2026/   # Archived 30-problem DMLR 2026 Multiverse CSVs & pages
│   └── tsml-eval-20261111/      # Dated tsml-eval wide snapshot export
├── neuroverse/                  # Python package (metadata, result downloader & leaderboard tooling)
│   ├── datasets.py              # Archive registry (133 total, 90 open Core 30/30/30, 115 open scalp EEG)
│   ├── estimators.py            # Classifier metadata (16 headline -> 86 canonical -> 119 configs)
│   ├── results.py               # Python API & interactive CLI (`neuroverse-results`) result downloader
│   └── experiments/             # Benchmark runners, wide/Multiverse ingest, HTML builders
└── tools/                       # Dataset import, validation & cluster collation utilities
```

---

### Ongoing Archive References

- Dataset conversion handover & live progress: [`DATASET_CONVERSION_HANDOVER.md`](DATASET_CONVERSION_HANDOVER.md) and [`docs/assimilation-progress.json`](docs/assimilation-progress.json).
- Restored motor imagery preparations: [`docs/temp-c-mi-preparations.md`](docs/temp-c-mi-preparations.md).
- Primary 90-problem (`30/30/30`) & extended 115-problem scalp EEG lists: [`docs/core-90-datasets.md`](docs/core-90-datasets.md), [`eeg.txt`](eeg.txt), [`eeg_114.txt`](eeg_114.txt), and [`docs/problem-taxonomy.md`](docs/problem-taxonomy.md).
- External dataset & algorithm benchmark surveys: [`Repositories.md`](Repositories.md) and [`docs/benchmark_algorithms_survey.md`](docs/benchmark_algorithms_survey.md).
