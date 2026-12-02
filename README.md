# Neuroverse

**Neuroverse** is an open benchmark and interactive leaderboard for electroencephalogram (EEG) time series classification. Its primary benchmark contains **90 public problems** across motor imagery, clinical EEG and cognitive EEG, with 30 in each group. The extended study covers 115 scalp EEG problems, and the archive registers 133 datasets. The [16 headline classifiers](docs/primary-16-classifiers.md) are the four from each family in the JNE bake-off. The general time series classifiers are HC2, Arsenal, STC and MR-Hydra. The expanded leaderboard also includes DrCIF, which contributes to HC2.

<p align="center">
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/leaderboard.html"><strong>Algorithm Leaderboard</strong></a>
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
| **Core 90 (30/30/30)** | 90 (90) | `HC2` (54.9%) | `Arsenal` (54.7%) | `REVE-FT` (52.8%) | `REVE-FT` (#3/68, 55.9%) |
| **Motor Imagery** | 30 (30) | `REVE-FT` (57.7%) | `HC2` (56.7%) | `Arsenal` (55.7%) | `REVE-FT` (#1/82, 62.1%) |
| **Clinical** | 30 (30) | `Arsenal` (60.0%) | `STC` (60.2%) | `TSLR-NB` (59.9%) | `TSSVM-MOABB` (#1/66, 58.3%) |
| **Cognitive** | 30 (30) | `HC2` (49.3%) | `Arsenal` (48.4%) | `REVE-FT` (47.2%) | `REVE-FT` (#3/75, 49.3%) |
| **All Scalp EEG** | 115 (103) | `HC2` (56.0%) | `Arsenal` (55.2%) | `STC` (54.5%) | `EEGInceptionMI-NB` (#9/73, 54.3%) |
| **BCI (All)** | 54 (43) | `HC2` (58.7%) | `Arsenal` (56.6%) | `STC` (56.0%) | `EEGNeX-NB` (#9/74, 53.5%) |
| **Motor Execution** | 6 (6) | `Arsenal` (60.2%) | `HC2` (61.2%) | `STC` (58.9%) | `TCFormer-NB` (#3/75, 70.2%) |
| **ERP / P300** | 8 (7) | `HC2` (80.9%) | `Arsenal` (80.8%) | `STC` (79.7%) | `TRCSP-LDA-MOABB` (#8/67, 76.2%) |
| **VEP / SSVEP** | 6 (4) | `LaBraM-FT` (67.7%) | `HC2` (36.9%) | `STC` (33.2%) | `XdawnCov-TS-SVM-MOABB` (#2/74, 55.3%) |
| **Speech BCI** | 4 (4) | `STC` (30.1%) | `HC2` (31.0%) | `CoSpectraLR-NB` (26.4%) | `RiemannianKNN-OAS-BP140` (#6/75, 30.2%) |
| **Sleep Staging** | 1 (1) | `HC2` (66.6%) | `CoSpectraLR-NB` (65.0%) | `LaBraM-FT` (63.4%) | `CoSpectraLR-NB` (#3/51, 65.0%) |

#### Full Expanded Classifier Leaderboard: Core 90 (68 Distinct Classifiers on 46 Shared Problems)

| # | Classifier | Paradigm | Family | Cov. | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | Hybrid | 90/90 | **14.41** | **56.28%** | 53.38% | **0.6754** | **0.880** | 4 |
| 2 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 16.52 | 55.96% | 52.40% | 0.6618 | 4.491 | 1 |
| 3 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 16.99 | 55.89% | **54.54%** | 0.6732 | 1.027 | 9 |
| 4 | `DrCIF` | General TSML | IntervalBased | 90/90 | 19.76 | 54.14% | 49.93% | 0.6513 | 0.931 | 1 |
| 5 | `STC` | General TSML | ShapeletBased | 90/90 | 21.16 | 54.19% | 50.37% | 0.6478 | 0.916 | 1 |
| 6 | `QUANT` | General TSML | IntervalBased | 90/90 | 22.07 | 53.88% | 49.74% | 0.6321 | 1.342 | 1 |
| 7 | `RDST` | General TSML | ShapeletBased | 90/90 | 22.91 | 53.48% | 49.79% | 0.5861 | 16.766 | 2 |
| 8 | `RotationForest` | Tabular | Tabular | 80/90 | 25.01 | 52.14% | 48.07% | 0.6127 | 0.987 | 4 |
| 9 | `MRHydra` | General TSML | ConvolutionBased | 90/90 | 25.20 | 52.81% | 50.03% | 0.5859 | 17.009 | 3 |
| 10 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 26.33 | 51.35% | 51.73% | 0.6438 | 0.915 | 4 |
| 11 | `TSSVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 26.47 | 52.63% | 48.65% | 0.6186 | 1.191 | 1 |
| 12 | `EEGInceptionMI-NB` | EEG Supervised DL | DeepLearning | 90/90 | 27.38 | 51.50% | 50.60% | 0.6324 | 1.056 | 1 |
| 13 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 27.75 | 51.78% | 51.05% | 0.6358 | 1.034 | 0 |
| 14 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 27.98 | 51.49% | 48.85% | 0.6219 | 1.436 | 0 |
| 15 | `DLCSP-shLDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 28.36 | 52.07% | 47.54% | 0.6062 | 0.963 | 1 |
| 16 | `DE-SVM` | EEG Classical | FeatureBased | 90/90 | 28.72 | 51.13% | 47.35% | 0.6086 | 1.086 | 1 |
| 17 | `TSception-NB` | EEG Supervised DL | DeepLearning | 90/90 | 28.76 | 50.69% | 50.32% | 0.6206 | 0.937 | 1 |
| 18 | `TSLR-MOABB` | EEG Classical | FeatureBased | 86/90 | 29.07 | 51.68% | 49.04% | 0.6230 | 1.616 | 1 |
| 19 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 29.11 | 50.18% | 49.18% | 0.6154 | 1.032 | 0 |
| 20 | `TSEN-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.01 | 51.46% | 48.86% | 0.6189 | 1.552 | 1 |
| 21 | `CSP-LDA-MOABB` | EEG Classical | FeatureBased | 86/90 | 30.10 | 51.67% | 47.30% | 0.6013 | 0.983 | 1 |
| 22 | `CSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.13 | 52.51% | 48.48% | 0.6190 | 1.006 | 2 |
| 23 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 30.17 | 50.54% | 50.70% | 0.6316 | 0.943 | 0 |
| 24 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 30.33 | 50.94% | 49.26% | 0.6138 | 2.145 | 1 |
| 25 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | FeatureBased | 84/90 | 30.70 | 49.91% | 46.58% | 0.5776 | 1.315 | 0 |
| 26 | `LUNA-FT` | EEG Foundation | DeepLearning | 90/90 | 31.20 | 49.80% | 49.29% | 0.6203 | 0.953 | 0 |
| 27 | `EEGSimpleConv-NB` | EEG Supervised DL | DeepLearning | 77/90 | 32.48 | 50.09% | 48.58% | 0.6105 | 0.978 | 1 |
| 28 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 32.54 | 49.67% | 47.37% | 0.5976 | 1.190 | 0 |
| 29 | `FBCSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 32.70 | 50.53% | 46.71% | 0.5845 | 1.074 | 0 |
| 30 | `Deep4Net-NB` | EEG Supervised DL | DeepLearning | 88/90 | 32.75 | 49.08% | 49.02% | 0.6161 | 0.958 | 0 |
| 31 | `FgMDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 33.20 | 49.78% | 47.64% | 0.6101 | 0.948 | 0 |
| 32 | `Catch22` | General TSML | FeatureBased | 88/90 | 33.33 | 49.15% | 44.70% | 0.5770 | 0.944 | 0 |
| 33 | `EEGConformer-NB` | EEG Supervised DL | DeepLearning | 87/90 | 33.47 | 49.26% | 49.47% | 0.6235 | 0.955 | 1 |
| 34 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 33.76 | 49.55% | 48.64% | 0.6040 | 0.925 | 0 |
| 35 | `SPARCNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 33.77 | 48.75% | 48.27% | 0.6118 | 0.994 | 0 |
| 36 | `TRACE` | EEG Classical | DistanceBased | 75/90 | 34.10 | 49.64% | 47.37% | 0.5882 | 6.660 | 0 |
| 37 | `CTNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.77 | 49.47% | 48.91% | 0.6143 | 1.147 | 0 |
| 38 | `ShallowFBCSPNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 35.47 | 47.74% | 47.10% | 0.5866 | 1.226 | 0 |
| 39 | `LogVar-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 35.58 | 48.34% | 45.54% | 0.5768 | 1.724 | 0 |
| 40 | `LogVar-SVM-MOABB` | EEG Classical | FeatureBased | 89/90 | 36.63 | 48.38% | 44.66% | 0.5720 | 1.511 | 0 |
| 41 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 36.85 | 48.06% | 47.83% | 0.5884 | 0.976 | 1 |
| 42 | `LITETime-MV` | General TSML | DeepLearning | 73/90 | 37.99 | 48.15% | 45.92% | 0.5897 | 3.136 | 1 |
| 43 | `EEGNet-NB` | EEG Supervised DL | DeepLearning | 87/90 | 38.04 | 47.42% | 48.04% | 0.5947 | 0.935 | 0 |
| 44 | `CNN` | General TSML | DeepLearning | 83/90 | 38.25 | 47.52% | 44.28% | 0.5534 | 3.202 | 0 |
| 45 | `SVM` | Tabular | Tabular | 86/90 | 38.62 | 46.57% | 42.41% | 0.5411 | 1.124 | 0 |
| 46 | `MDM-MOABB` | EEG Classical | DistanceBased | 86/90 | 38.63 | 48.47% | 46.85% | 0.6047 | 2.454 | 1 |
| 47 | `EEGInceptionERP-NB` | EEG Supervised DL | DeepLearning | 90/90 | 38.67 | 47.10% | 47.79% | 0.5901 | 0.937 | 0 |
| 48 | `EEGPT-FT` | EEG Foundation | DeepLearning | 90/90 | 39.18 | 46.66% | 45.62% | 0.5866 | 1.014 | 1 |
| 49 | `InceptionTime` | General TSML | DeepLearning | 90/90 | 39.61 | 46.72% | 45.03% | 0.5737 | 3.194 | 1 |
| 50 | `BIOT-FT` | EEG Foundation | DeepLearning | 90/90 | 39.78 | 47.53% | 46.73% | 0.5899 | 1.004 | 1 |
| 51 | `ERPCov-MDM-MOABB` | EEG Classical | DistanceBased | 86/90 | 40.28 | 47.83% | 46.45% | 0.5915 | 3.880 | 0 |
| 52 | `RandomForest` | Tabular | Tabular | 86/90 | 40.80 | 46.30% | 42.36% | 0.5367 | 1.191 | 0 |
| 53 | `XdawnCov-MDM-MOABB` | EEG Classical | DistanceBased | 85/90 | 40.98 | 47.90% | 46.82% | 0.5918 | 1.261 | 2 |
| 54 | `AttentionBaseNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.11 | 47.06% | 47.09% | 0.5796 | 0.951 | 0 |
| 55 | `ATCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.15 | 47.52% | 47.04% | 0.5844 | 0.942 | 0 |
| 56 | `LogisticRegression` | Tabular | Tabular | 86/90 | 41.62 | 45.46% | 44.28% | 0.5528 | 5.640 | 1 |
| 57 | `MSCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 42.17 | 45.64% | 46.13% | 0.5635 | 0.967 | 0 |
| 58 | `EEGITNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.14 | 44.76% | 46.47% | 0.5789 | 0.962 | 0 |
| 59 | `BDTCN-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.54 | 44.68% | 44.55% | 0.5465 | 0.970 | 0 |
| 60 | `RiemannianKNN-OAS-BP140` | EEG Classical | DistanceBased | 89/90 | 43.92 | 45.69% | 44.42% | 0.5504 | 7.297 | 1 |
| 61 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 44.65 | 45.28% | 45.02% | 0.5499 | 1.001 | 0 |
| 62 | `MSVTNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 46.76 | 44.71% | 45.34% | 0.5619 | 0.997 | 0 |
| 63 | `EEGMiner-NB` | EEG Supervised DL | DeepLearning | 86/90 | 46.90 | 44.05% | 44.50% | 0.5467 | 1.002 | 0 |
| 64 | `xDAWN-LDA-MOABB` | EEG Classical | FeatureBased | 86/90 | 47.49 | 43.85% | 41.77% | 0.5134 | 8.403 | 0 |
| 65 | `SyncNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 49.89 | 42.86% | 42.09% | 0.5097 | 0.994 | 0 |
| 66 | `TRCA-BP640` | EEG Classical | DistanceBased | 85/90 | 49.98 | 41.65% | 41.83% | 0.5132 | 1.233 | 0 |
| 67 | `FBTRCA` | EEG Classical | DistanceBased | 90/90 | 51.72 | 41.76% | 41.88% | 0.5209 | 1.546 | 2 |
| 68 | `TemplateCCA-BP640` | EEG Classical | DistanceBased | 85/90 | 53.14 | 41.08% | 41.72% | 0.5125 | 0.986 | 0 |

*Full distinct-classifier pool (86 canonical classifiers; 118 total configurations including preprocessing, probe, and random-weight controls in the interactive dashboard).*
<!-- LEADERBOARD:END -->

### Interactive Views

Rebuilt automatically via `python -m neuroverse.experiments.tables`, which generates three self-contained interactive HTML dashboards in [`results/neuroverse/`](results/neuroverse/) (each including an interactive **Download Results** modal in the top navigation bar):

- **[`results/neuroverse/leaderboard.html`](results/neuroverse/leaderboard.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/leaderboard.html)): Opens on the **16-classifier Primary-Study Headline Leaderboard** across the **Core 90 (`30 MI + 30 Clinical + 30 Cognitive`)** benchmark with the **full 86-classifier Expanded Leaderboard** directly below, one-click switching to **all 118 configurations**, tabs for every Core and Extended domain (`All Scalp EEG`, `BCI`, `Motor Execution`, `ERP`, `VEP`, `Speech`, `Sleep`), Standard Metrics vs Split-by-Problem-Type views, and Wilcoxon-Holm critical difference diagrams.
- **[`results/neuroverse/matrix.html`](results/neuroverse/matrix.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html)): Interactive **90 (or 115) Problems &times; 16 / 86 / 118 Classifiers** score matrix grouped by problem type and algorithm paradigm, with metric switching (`Balanced Accuracy`, `Accuracy`, `AUROC`, `Log Loss`), row-normalised or baseline-gain heatmap shading, and multi-metric hover tooltips.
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
│   ├── neuroverse/              # Wide CSVs (86 distinct classifiers, 118 configs; 16 headline) & HTML suite
│   ├── neuroverse_paper_2026/   # Archived 30-problem DMLR 2026 Multiverse CSVs & pages
│   └── tsml-eval-20261111/      # Dated tsml-eval wide snapshot export
├── neuroverse/                  # Python package (metadata, result downloader & leaderboard tooling)
│   ├── datasets.py              # Archive registry (133 total, 90 open Core 30/30/30, 115 open scalp EEG)
│   ├── estimators.py            # Classifier metadata (16 headline -> 86 canonical -> 118 configs)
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
