# Neuroverse

**Neuroverse** is an open benchmark and interactive leaderboard for electroencephalogram (EEG) time series classification. Its primary benchmark is a symmetric, 100% open-access **90-problem `30 / 30 / 30` split** (**30 Motor Imagery + 30 Clinical + 30 Cognitive** scalp EEG tasks), within an extended **115-problem open scalp EEG study** (`+ 24` Motor Execution, ERP/P300, VEP/SSVEP, and Speech BCI tasks, plus `1` Sleep staging task; `133` registered datasets in total). A curated **16-classifier Headline Leaderboard** ([`docs/primary-16-classifiers.md`](docs/primary-16-classifiers.md)) compares four leading representatives from each major modelling paradigm (**4 General TSML**: `HC2`, `Arsenal`, `STC`, `DrCIF`; **4 EEG Classical**: `CoSpectraLR-NB`, `XdawnTSLR-NB`, `TSLR-NB`, `DE-LR`; **4 EEG Deep Learning**: `EEGNeX-NB`, `TMSANet-NB`, `TCFormer-NB`, `GCNsNet-NB`; **4 Fine-Tuned EEG Foundation Models**: `LaBraM-FT`, `CBraMod-FT`, `REVE-FT`, `LUNA-FT`), with the **full 86-classifier Expanded Leaderboard** directly below (across **118 total configurations** including band-pass, covariance-shrinkage, frozen-probe, and random-weight controls).

<p align="center">
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/leaderboard.html"><strong>Algorithm Leaderboard</strong></a>
  &middot;
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html"><strong>Overall Score Matrix (90 / 115 &times; 86)</strong></a>
  &middot;
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html"><strong>Problem Explorer</strong></a>
  &middot;
  <a href="docs/core-90-datasets.md"><strong>Core 90 Table</strong></a>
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
| 1 | `HC2` | General TSML | Hybrid | 89/90 | **5.66** | **53.71%** | 51.64% | **0.6579** | **0.924** | 11 |
| 2 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 6.02 | 53.56% | 50.50% | 0.6412 | 4.290 | 4 |
| 3 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 6.07 | 51.90% | **51.75%** | 0.6480 | 1.145 | 18 |
| 4 | `STC` | General TSML | ShapeletBased | 89/90 | 6.84 | 52.68% | 49.46% | 0.6395 | 0.954 | 6 |
| 5 | `DrCIF` | General TSML | IntervalBased | 89/90 | 7.14 | 51.04% | 47.92% | 0.6235 | 0.987 | 8 |
| 6 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 7.69 | 49.86% | 49.94% | 0.6317 | 0.957 | 9 |
| 7 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 8.46 | 49.05% | 49.60% | 0.6309 | 1.104 | 4 |
| 8 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 8.83 | 49.29% | 47.54% | 0.5912 | 2.226 | 4 |
| 9 | `LUNA-FT` | EEG Foundation | DeepLearning | 84/90 | 9.27 | 47.18% | 47.26% | 0.6078 | 1.006 | 2 |
| 10 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 9.34 | 49.10% | 46.99% | 0.6034 | 1.592 | 8 |
| 11 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 9.39 | 47.53% | 47.78% | 0.6144 | 0.963 | 3 |
| 12 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 9.42 | 48.38% | 47.20% | 0.6039 | 1.271 | 6 |
| 13 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 9.62 | 47.81% | 47.35% | 0.5989 | 1.036 | 3 |
| 14 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 10.14 | 46.38% | 47.42% | 0.6113 | 1.014 | 1 |
| 15 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 10.37 | 46.04% | 46.42% | 0.5889 | 1.024 | 0 |
| 16 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 11.73 | 42.83% | 43.26% | 0.5520 | 1.063 | 3 |

*16 of 16 primary-study classifiers meet &ge;80% coverage (72/90 problems), evaluated strictly on their 83 shared completed problems (resample 0, ordered by mean accuracy rank).*

#### 30 / 30 / 30 Core Benchmark & Extended BCI Summary

| Benchmark Scope | Problems (Common) | #1 Headline | #2 Headline | #3 Headline | Best EEG-Specific (of 86) |
|---|---:|---|---|---|---|
| **Core 90 (30/30/30)** | 90 (83) | `HC2` (53.7%) | `Arsenal` (53.6%) | `REVE-FT` (51.9%) | `REVE-FT` (#2/66, 55.4%) |
| **Motor Imagery** | 30 (28) | `REVE-FT` (56.4%) | `HC2` (55.8%) | `DrCIF` (55.0%) | `REVE-FT` (#1/80, 62.1%) |
| **Clinical** | 30 (25) | `STC` (59.2%) | `TSLR-NB` (59.5%) | `Arsenal` (58.3%) | `TSLR-NB` (#1/64, 57.1%) |
| **Cognitive** | 30 (30) | `HC2` (49.3%) | `Arsenal` (48.4%) | `REVE-FT` (47.2%) | `REVE-FT` (#3/73, 49.3%) |
| **All Scalp EEG** | 115 (102) | `HC2` (55.9%) | `Arsenal` (55.1%) | `STC` (54.4%) | `EEGInceptionMI-NB` (#9/73, 54.3%) |
| **BCI (All)** | 54 (42) | `HC2` (58.6%) | `Arsenal` (56.5%) | `DrCIF` (57.6%) | `EEGNeX-NB` (#9/74, 53.5%) |
| **Motor Execution** | 6 (6) | `Arsenal` (60.2%) | `HC2` (61.2%) | `STC` (58.9%) | `TCFormer-NB` (#3/75, 70.2%) |
| **ERP / P300** | 8 (7) | `HC2` (80.9%) | `Arsenal` (80.8%) | `DrCIF` (81.1%) | `TRCSP-LDA-MOABB` (#8/67, 76.2%) |
| **VEP / SSVEP** | 6 (4) | `LaBraM-FT` (67.7%) | `STC` (33.2%) | `DrCIF` (37.2%) | `XdawnCov-TS-SVM-MOABB` (#2/74, 55.3%) |
| **Speech BCI** | 4 (4) | `STC` (30.1%) | `HC2` (31.0%) | `DrCIF` (31.9%) | `RiemannianKNN-OAS-BP140` (#6/75, 30.2%) |
| **Sleep Staging** | 1 (1) | `HC2` (66.6%) | `CoSpectraLR-NB` (65.0%) | `DrCIF` (63.9%) | `CoSpectraLR-NB` (#3/51, 65.0%) |

#### Full Expanded Classifier Leaderboard: Core 90 (66 Distinct Classifiers on 43 Shared Problems)

| # | Classifier | Paradigm | Family | Cov. | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | Hybrid | 89/90 | **14.59** | 54.97% | 52.88% | 0.6766 | **0.904** | 4 |
| 2 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 14.88 | **55.44%** | **54.76%** | **0.6839** | 1.036 | 9 |
| 3 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 16.30 | 54.76% | 52.15% | 0.6637 | 4.385 | 1 |
| 4 | `DrCIF` | General TSML | IntervalBased | 89/90 | 20.15 | 52.68% | 49.36% | 0.6497 | 0.959 | 1 |
| 5 | `STC` | General TSML | ShapeletBased | 89/90 | 20.53 | 53.06% | 50.18% | 0.6515 | 0.934 | 1 |
| 6 | `RDST` | General TSML | ShapeletBased | 90/90 | 22.40 | 52.27% | 49.53% | 0.5895 | 16.485 | 2 |
| 7 | `QUANT` | General TSML | IntervalBased | 90/90 | 22.91 | 52.30% | 49.00% | 0.6311 | 1.379 | 1 |
| 8 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 24.74 | 50.62% | 50.78% | 0.6397 | 0.933 | 4 |
| 9 | `RotationForest` | Tabular | Tabular | 80/90 | 25.15 | 50.59% | 47.22% | 0.6050 | 1.018 | 3 |
| 10 | `MRHydra` | General TSML | ConvolutionBased | 90/90 | 25.38 | 51.43% | 49.51% | 0.5863 | 16.775 | 3 |
| 11 | `TSSVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 26.36 | 51.24% | 48.13% | 0.6206 | 1.174 | 1 |
| 12 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 26.81 | 50.56% | 48.51% | 0.6238 | 1.391 | 0 |
| 13 | `EEGInceptionMI-NB` | EEG Supervised DL | DeepLearning | 90/90 | 27.27 | 50.15% | 49.97% | 0.6312 | 1.085 | 1 |
| 14 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 27.30 | 50.52% | 50.29% | 0.6332 | 1.057 | 0 |
| 15 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 27.50 | 49.30% | 48.51% | 0.6146 | 1.058 | 0 |
| 16 | `TSception-NB` | EEG Supervised DL | DeepLearning | 90/90 | 27.92 | 49.57% | 49.47% | 0.6205 | 0.951 | 1 |
| 17 | `TSLR-MOABB` | EEG Classical | FeatureBased | 86/90 | 28.22 | 50.57% | 48.68% | 0.6254 | 1.608 | 1 |
| 18 | `DLCSP-shLDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 28.48 | 50.64% | 47.04% | 0.6032 | 0.990 | 1 |
| 19 | `DE-SVM` | EEG Classical | FeatureBased | 90/90 | 28.87 | 49.69% | 46.57% | 0.6072 | 1.028 | 1 |
| 20 | `TSEN-MOABB` | EEG Classical | FeatureBased | 90/90 | 29.14 | 50.36% | 48.43% | 0.6217 | 1.543 | 1 |
| 21 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 29.45 | 50.01% | 48.84% | 0.6131 | 2.129 | 1 |
| 22 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 30.05 | 49.26% | 49.60% | 0.6274 | 0.966 | 0 |
| 23 | `CSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.22 | 51.14% | 47.80% | 0.6127 | 1.032 | 2 |
| 24 | `CSP-LDA-MOABB` | EEG Classical | FeatureBased | 86/90 | 30.29 | 50.19% | 46.75% | 0.5990 | 1.011 | 1 |
| 25 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | FeatureBased | 84/90 | 30.31 | 48.52% | 45.70% | 0.5740 | 1.280 | 0 |
| 26 | `Deep4Net-NB` | EEG Supervised DL | DeepLearning | 88/90 | 30.49 | 48.70% | 48.37% | 0.6134 | 0.973 | 0 |
| 27 | `LUNA-FT` | EEG Foundation | DeepLearning | 84/90 | 30.78 | 49.03% | 48.37% | 0.6147 | 0.968 | 0 |
| 28 | `FgMDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 31.53 | 48.94% | 47.59% | 0.6162 | 0.968 | 0 |
| 29 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 31.67 | 48.50% | 47.04% | 0.6018 | 1.211 | 0 |
| 30 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 32.19 | 48.88% | 48.01% | 0.6051 | 0.940 | 0 |
| 31 | `SPARCNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 32.72 | 47.60% | 47.45% | 0.6104 | 1.005 | 0 |
| 32 | `TRACE` | EEG Classical | DistanceBased | 75/90 | 32.79 | 48.64% | 47.35% | 0.5950 | 6.325 | 0 |
| 33 | `EEGSimpleConv-NB` | EEG Supervised DL | DeepLearning | 77/90 | 32.92 | 48.58% | 47.30% | 0.6048 | 1.005 | 1 |
| 34 | `FBCSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 33.16 | 48.98% | 46.03% | 0.5840 | 1.104 | 0 |
| 35 | `EEGConformer-NB` | EEG Supervised DL | DeepLearning | 87/90 | 33.52 | 47.73% | 48.65% | 0.6214 | 0.966 | 1 |
| 36 | `LogVar-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 33.60 | 47.92% | 45.58% | 0.5831 | 1.668 | 0 |
| 37 | `Catch22` | General TSML | FeatureBased | 88/90 | 33.88 | 47.49% | 43.94% | 0.5682 | 0.973 | 0 |
| 38 | `LogVar-SVM-MOABB` | EEG Classical | FeatureBased | 89/90 | 34.40 | 48.10% | 44.83% | 0.5795 | 1.309 | 0 |
| 39 | `ShallowFBCSPNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.41 | 46.81% | 46.37% | 0.5864 | 1.246 | 0 |
| 40 | `CTNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.95 | 48.07% | 47.65% | 0.6081 | 1.182 | 0 |
| 41 | `EEGInceptionERP-NB` | EEG Supervised DL | DeepLearning | 90/90 | 35.94 | 47.29% | 47.33% | 0.5907 | 0.945 | 0 |
| 42 | `EEGNet-NB` | EEG Supervised DL | DeepLearning | 87/90 | 36.33 | 46.71% | 47.22% | 0.5921 | 0.955 | 0 |
| 43 | `CNN` | General TSML | DeepLearning | 83/90 | 36.63 | 46.78% | 43.94% | 0.5553 | 3.273 | 0 |
| 44 | `MDM-MOABB` | EEG Classical | DistanceBased | 86/90 | 36.88 | 47.78% | 46.56% | 0.6069 | 2.170 | 1 |
| 45 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 37.01 | 46.55% | 46.89% | 0.5850 | 0.987 | 0 |
| 46 | `InceptionTime` | General TSML | DeepLearning | 90/90 | 37.83 | 46.12% | 44.39% | 0.5714 | 3.132 | 1 |
| 47 | `SVM` | Tabular | Tabular | 86/90 | 37.92 | 45.32% | 41.79% | 0.5364 | 1.127 | 0 |
| 48 | `LITETime-MV` | General TSML | DeepLearning | 73/90 | 38.14 | 46.58% | 44.85% | 0.5854 | 3.147 | 1 |
| 49 | `ERPCov-MDM-MOABB` | EEG Classical | DistanceBased | 86/90 | 38.78 | 47.06% | 45.93% | 0.5926 | 3.603 | 0 |
| 50 | `AttentionBaseNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 39.56 | 46.17% | 45.93% | 0.5713 | 0.971 | 0 |
| 51 | `ATCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 40.40 | 46.35% | 45.77% | 0.5742 | 0.961 | 0 |
| 52 | `XdawnCov-MDM-MOABB` | EEG Classical | DistanceBased | 85/90 | 40.47 | 46.53% | 45.57% | 0.5831 | 1.293 | 1 |
| 53 | `EEGITNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 40.48 | 44.86% | 46.05% | 0.5813 | 0.968 | 0 |
| 54 | `RandomForest` | Tabular | Tabular | 86/90 | 40.48 | 44.84% | 41.89% | 0.5371 | 1.196 | 0 |
| 55 | `LogisticRegression` | Tabular | Tabular | 86/90 | 40.64 | 44.19% | 43.14% | 0.5461 | 5.647 | 1 |
| 56 | `MSCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.95 | 44.03% | 45.05% | 0.5607 | 0.992 | 0 |
| 57 | `BDTCN-NB` | EEG Supervised DL | DeepLearning | 90/90 | 42.08 | 43.96% | 43.83% | 0.5413 | 0.990 | 0 |
| 58 | `RiemannianKNN-OAS-BP140` | EEG Classical | DistanceBased | 89/90 | 42.72 | 44.69% | 44.02% | 0.5548 | 6.787 | 1 |
| 59 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.91 | 43.96% | 44.04% | 0.5442 | 1.027 | 0 |
| 60 | `EEGMiner-NB` | EEG Supervised DL | DeepLearning | 86/90 | 44.87 | 43.40% | 43.99% | 0.5489 | 1.013 | 0 |
| 61 | `xDAWN-LDA-MOABB` | EEG Classical | FeatureBased | 86/90 | 45.59 | 43.10% | 41.36% | 0.5155 | 8.255 | 0 |
| 62 | `MSVTNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 46.60 | 43.16% | 43.49% | 0.5455 | 1.024 | 0 |
| 63 | `TRCA-BP640` | EEG Classical | DistanceBased | 85/90 | 48.03 | 41.06% | 41.24% | 0.5127 | 1.249 | 0 |
| 64 | `SyncNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 48.37 | 42.05% | 40.85% | 0.5040 | 1.016 | 0 |
| 65 | `FBTRCA` | EEG Classical | DistanceBased | 90/90 | 50.03 | 41.04% | 41.10% | 0.5190 | 1.508 | 2 |
| 66 | `TemplateCCA-BP640` | EEG Classical | DistanceBased | 85/90 | 51.09 | 40.93% | 41.10% | 0.5126 | 1.002 | 0 |

*Full distinct-classifier pool (86 canonical classifiers; 118 total configurations including preprocessing, probe, and random-weight controls in the interactive dashboard).*
<!-- LEADERBOARD:END -->

### Interactive Views

Rebuilt automatically via `python -m neuroverse.experiments.tables`, which generates three self-contained interactive HTML dashboards in [`results/neuroverse/`](results/neuroverse/) (each including an interactive **Download Results** modal in the top navigation bar):

- **[`results/neuroverse/leaderboard.html`](results/neuroverse/leaderboard.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/leaderboard.html)): Opens on the **16-classifier Primary-Study Headline Leaderboard** across the **Core 90 (`30 MI + 30 Clinical + 30 Cognitive`)** benchmark with the **full 86-classifier Expanded Leaderboard** directly below, one-click switching to **all 118 configurations**, tabs for every Core and Extended domain (`All Scalp EEG`, `BCI`, `Motor Execution`, `ERP`, `VEP`, `Speech`, `Sleep`), Standard Metrics vs Split-by-Problem-Type views, and Wilcoxon-Holm critical difference diagrams.
- **[`results/neuroverse/matrix.html`](results/neuroverse/matrix.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html)): Interactive **90 (or 115) Problems &times; 16 / 86 / 118 Classifiers** score matrix grouped by problem type and algorithm paradigm, with metric switching (`Balanced Accuracy`, `Accuracy`, `AUROC`, `Log Loss`), row-normalised or baseline-gain heatmap shading, and multi-metric hover tooltips.
- **[`results/neuroverse/datasets.html`](results/neuroverse/datasets.html)** ([live preview](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html)): Per-problem explorer comparing the constant test-majority `Default` floor, median, ceiling, winning algorithm, and spread across the Core 90 and Extended 115 tasks.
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
