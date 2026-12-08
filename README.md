# Neuroverse

**Neuroverse** is an open benchmark and interactive leaderboard for electroencephalogram (EEG) time series classification. Its primary benchmark contains **90 public problems** across motor imagery, clinical EEG and cognitive EEG, with 30 in each group. The extended study covers 115 scalp EEG problems, and the archive registers 133 datasets. The [16 headline classifiers](docs/primary-16-classifiers.md) are the four from each family in the JNE bake-off. The general time series classifiers are HC2, Arsenal, STC and MR-Hydra. The expanded leaderboard also includes DrCIF, which contributes to HC2.

<p align="center">
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/index.html"><strong>Benchmark website</strong></a>
  &middot;
  <a href="https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/matrix.html"><strong>Overall Score Matrix (90 / 115 &times; 85)</strong></a>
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

| Benchmark Scope | Problems (Common) | #1 Headline | #2 Headline | #3 Headline | Best EEG-Specific (of 85) |
|---|---:|---|---|---|---|
| **Core 90 (30/30/30)** | 90 (90) | `HC2` (54.9%) | `Arsenal` (54.7%) | `REVE-FT` (52.8%) | `REVE-FT` (#3/69, 55.2%) |
| **Motor Imagery** | 30 (30) | `REVE-FT` (57.7%) | `HC2` (56.7%) | `Arsenal` (55.7%) | `REVE-FT` (#1/81, 62.1%) |
| **Clinical** | 30 (30) | `Arsenal` (60.0%) | `STC` (60.2%) | `TSLR-NB` (59.9%) | `EEGInceptionMI-NB` (#2/69, 61.3%) |
| **Cognitive** | 30 (30) | `HC2` (49.3%) | `Arsenal` (48.4%) | `REVE-FT` (47.2%) | `REVE-FT` (#2/77, 51.0%) |
| **All Scalp EEG** | 115 (103) | `HC2` (56.0%) | `Arsenal` (55.2%) | `STC` (54.5%) | `TSSVM-MOABB` (#9/72, 54.0%) |
| **BCI (All)** | 54 (43) | `HC2` (58.7%) | `Arsenal` (56.6%) | `STC` (56.0%) | `EEGNeX-NB` (#9/73, 52.5%) |
| **Motor Execution** | 6 (6) | `Arsenal` (60.2%) | `HC2` (61.2%) | `STC` (58.9%) | `TCFormer-NB` (#3/74, 70.2%) |
| **ERP / P300** | 8 (7) | `HC2` (80.9%) | `Arsenal` (80.8%) | `STC` (79.7%) | `TRCSP-LDA-MOABB` (#8/67, 76.2%) |
| **VEP / SSVEP** | 6 (4) | `LaBraM-FT` (67.7%) | `HC2` (36.9%) | `STC` (33.2%) | `XdawnCov-TS-SVM-MOABB` (#2/73, 55.3%) |
| **Speech BCI** | 4 (4) | `STC` (30.1%) | `HC2` (31.0%) | `CoSpectraLR-NB` (26.4%) | `RiemannianKNN-OAS-BP140` (#6/75, 30.2%) |
| **Sleep Staging** | 1 (1) | `HC2` (66.6%) | `CoSpectraLR-NB` (65.0%) | `LaBraM-FT` (63.4%) | `CoSpectraLR-NB` (#3/50, 65.0%) |

#### Full Expanded Classifier Leaderboard: Core 90 (69 Distinct Classifiers on 55 Shared Problems)

| # | Classifier | Paradigm | Family | Cov. | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | Hybrid | 90/90 | **14.07** | **56.36%** | 53.75% | **0.6711** | **0.869** | 5 |
| 2 | `Arsenal` | General TSML | ConvolutionBased | 90/90 | 16.50 | 55.88% | 52.55% | 0.6582 | 4.326 | 2 |
| 3 | `REVE-FT` | EEG Foundation | DeepLearning | 90/90 | 18.99 | 55.16% | **54.04%** | 0.6617 | 1.055 | 11 |
| 4 | `DrCIF` | General TSML | IntervalBased | 90/90 | 19.08 | 54.33% | 50.30% | 0.6479 | 0.916 | 2 |
| 5 | `STC` | General TSML | ShapeletBased | 90/90 | 20.50 | 54.33% | 50.91% | 0.6453 | 0.904 | 1 |
| 6 | `QUANT` | General TSML | IntervalBased | 90/90 | 22.37 | 53.97% | 49.96% | 0.6288 | 1.316 | 1 |
| 7 | `RDST` | General TSML | ShapeletBased | 90/90 | 23.22 | 53.44% | 50.09% | 0.5832 | 16.780 | 2 |
| 8 | `MRHydra` | General TSML | ConvolutionBased | 90/90 | 24.13 | 53.27% | 50.56% | 0.5860 | 16.842 | 4 |
| 9 | `RotationForest` | Tabular | Tabular | 80/90 | 26.60 | 51.68% | 47.89% | 0.6049 | 0.968 | 4 |
| 10 | `EEGNeX-NB` | EEG Supervised DL | DeepLearning | 90/90 | 26.80 | 51.47% | 51.79% | 0.6378 | 0.912 | 5 |
| 11 | `TSSVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 26.85 | 52.68% | 48.76% | 0.6134 | 1.216 | 1 |
| 12 | `EEGInceptionMI-NB` | EEG Supervised DL | DeepLearning | 90/90 | 27.36 | 51.91% | 51.09% | 0.6350 | 1.043 | 1 |
| 13 | `LaBraM-FT` | EEG Foundation | DeepLearning | 90/90 | 28.72 | 51.62% | 51.18% | 0.6333 | 1.040 | 0 |
| 14 | `DE-LR` | EEG Classical | FeatureBased | 90/90 | 28.96 | 51.23% | 48.78% | 0.6152 | 1.408 | 0 |
| 15 | `TSception-NB` | EEG Supervised DL | DeepLearning | 90/90 | 29.55 | 50.97% | 50.63% | 0.6202 | 0.923 | 1 |
| 16 | `CoSpectraLR-NB` | EEG Classical | FeatureBased | 90/90 | 29.87 | 51.20% | 49.46% | 0.6092 | 2.038 | 1 |
| 17 | `DLCSP-shLDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.03 | 51.84% | 47.54% | 0.6003 | 0.948 | 1 |
| 18 | `DE-SVM` | EEG Classical | FeatureBased | 90/90 | 30.04 | 51.30% | 47.57% | 0.6048 | 1.089 | 1 |
| 19 | `TSLR-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.08 | 51.40% | 48.86% | 0.6170 | 1.682 | 1 |
| 20 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | FeatureBased | 88/90 | 30.25 | 50.46% | 47.07% | 0.5790 | 1.317 | 0 |
| 21 | `TSEN-MOABB` | EEG Classical | FeatureBased | 90/90 | 30.76 | 51.27% | 48.78% | 0.6136 | 1.600 | 1 |
| 22 | `TSLR-NB` | EEG Classical | FeatureBased | 90/90 | 31.38 | 50.21% | 48.08% | 0.5996 | 1.189 | 0 |
| 23 | `CSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 31.50 | 52.20% | 48.34% | 0.6067 | 1.047 | 2 |
| 24 | `XdawnTSLR-NB` | EEG Classical | FeatureBased | 90/90 | 31.59 | 49.63% | 48.83% | 0.6031 | 1.007 | 0 |
| 25 | `CSP-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 31.71 | 51.49% | 47.32% | 0.5961 | 0.966 | 1 |
| 26 | `TMSANet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 31.86 | 50.22% | 50.52% | 0.6255 | 0.940 | 0 |
| 27 | `LUNA-FT` | EEG Foundation | DeepLearning | 90/90 | 32.03 | 49.60% | 49.25% | 0.6130 | 0.954 | 0 |
| 28 | `SPARCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 32.05 | 49.46% | 49.10% | 0.6120 | 0.996 | 0 |
| 29 | `EEGSimpleConv-NB` | EEG Supervised DL | DeepLearning | 89/90 | 32.07 | 50.47% | 49.22% | 0.6119 | 0.963 | 1 |
| 30 | `BrainModule-NB` | EEG Supervised DL | DeepLearning | 90/90 | 32.58 | 50.20% | 49.41% | 0.6047 | 0.974 | 0 |
| 31 | `Catch22` | General TSML | FeatureBased | 88/90 | 32.65 | 49.94% | 45.66% | 0.5802 | 0.924 | 0 |
| 32 | `EEGConformer-NB` | EEG Supervised DL | DeepLearning | 87/90 | 32.96 | 49.65% | 49.89% | 0.6208 | 0.957 | 1 |
| 33 | `TCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 33.50 | 49.92% | 49.24% | 0.6068 | 0.911 | 1 |
| 34 | `FBCSP-SVM-MOABB` | EEG Classical | FeatureBased | 90/90 | 33.63 | 50.58% | 46.78% | 0.5776 | 1.049 | 0 |
| 35 | `Deep4Net-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.19 | 48.91% | 48.91% | 0.6086 | 0.964 | 0 |
| 36 | `CTNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 34.43 | 49.71% | 49.27% | 0.6132 | 1.131 | 0 |
| 37 | `FgMDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 35.01 | 49.35% | 47.50% | 0.6003 | 0.942 | 0 |
| 38 | `ShallowFBCSPNet-NB` | EEG Supervised DL | DeepLearning | 88/90 | 36.00 | 48.15% | 47.68% | 0.5878 | 1.314 | 0 |
| 39 | `CBraMod-FT` | EEG Foundation | DeepLearning | 90/90 | 36.79 | 48.54% | 48.34% | 0.5895 | 0.967 | 1 |
| 40 | `LogVar-SVM-MOABB` | EEG Classical | FeatureBased | 89/90 | 36.98 | 48.69% | 45.05% | 0.5717 | 1.439 | 0 |
| 41 | `LogVar-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 37.39 | 48.16% | 45.48% | 0.5697 | 1.788 | 0 |
| 42 | `LITETime-MV` | General TSML | DeepLearning | 76/90 | 37.47 | 48.49% | 46.36% | 0.5873 | 3.068 | 1 |
| 43 | `EEGInceptionERP-NB` | EEG Supervised DL | DeepLearning | 90/90 | 38.05 | 47.73% | 48.31% | 0.5934 | 0.926 | 0 |
| 44 | `EEGNet-NB` | EEG Supervised DL | DeepLearning | 87/90 | 38.17 | 47.90% | 48.38% | 0.5943 | 0.918 | 0 |
| 45 | `CNN` | General TSML | DeepLearning | 83/90 | 38.23 | 47.95% | 44.51% | 0.5437 | 3.358 | 0 |
| 46 | `InceptionTime` | General TSML | DeepLearning | 90/90 | 39.15 | 47.58% | 45.62% | 0.5684 | 3.245 | 2 |
| 47 | `SVM` | Tabular | Tabular | 86/90 | 39.23 | 47.04% | 42.89% | 0.5355 | 1.115 | 0 |
| 48 | `EEGPT-FT` | EEG Foundation | DeepLearning | 90/90 | 39.63 | 47.08% | 46.12% | 0.5817 | 1.028 | 1 |
| 49 | `MDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 39.93 | 48.04% | 46.94% | 0.5987 | 3.056 | 1 |
| 50 | `AttentionBaseNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 40.27 | 47.49% | 47.58% | 0.5818 | 0.934 | 0 |
| 51 | `ERPCov-MDM-MOABB` | EEG Classical | DistanceBased | 90/90 | 40.82 | 47.77% | 46.90% | 0.5891 | 4.673 | 0 |
| 52 | `ATCNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.02 | 47.53% | 47.32% | 0.5816 | 0.931 | 0 |
| 53 | `RandomForest` | Tabular | Tabular | 86/90 | 41.10 | 45.96% | 43.20% | 0.5387 | 1.197 | 0 |
| 54 | `BIOT-FT` | EEG Foundation | DeepLearning | 90/90 | 41.37 | 47.48% | 46.78% | 0.5817 | 0.996 | 1 |
| 55 | `MSCFormer-NB` | EEG Supervised DL | DeepLearning | 90/90 | 41.95 | 46.28% | 46.74% | 0.5665 | 0.956 | 0 |
| 56 | `XdawnCov-MDM-MOABB` | EEG Classical | DistanceBased | 89/90 | 42.17 | 47.51% | 46.63% | 0.5859 | 1.288 | 2 |
| 57 | `LogisticRegression` | Tabular | Tabular | 86/90 | 42.56 | 45.85% | 44.24% | 0.5455 | 5.308 | 1 |
| 58 | `RiemannianKNN-OAS-BP140` | EEG Classical | DistanceBased | 90/90 | 43.27 | 46.61% | 45.01% | 0.5512 | 7.582 | 1 |
| 59 | `EEGITNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.50 | 45.30% | 46.80% | 0.5774 | 0.945 | 0 |
| 60 | `BDTCN-NB` | EEG Supervised DL | DeepLearning | 90/90 | 43.99 | 45.28% | 45.33% | 0.5536 | 0.952 | 0 |
| 61 | `GCNsNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 44.08 | 46.13% | 45.49% | 0.5529 | 0.995 | 0 |
| 62 | `MSVTNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 45.31 | 45.66% | 46.33% | 0.5661 | 0.992 | 0 |
| 63 | `EEGMiner-NB` | EEG Supervised DL | DeepLearning | 90/90 | 46.79 | 44.49% | 44.69% | 0.5442 | 0.990 | 0 |
| 64 | `xDAWN-LDA-MOABB` | EEG Classical | FeatureBased | 90/90 | 47.55 | 44.44% | 42.32% | 0.5141 | 8.417 | 0 |
| 65 | `EEGTCNet-NB` | EEG Supervised DL | DeepLearning | 77/90 | 48.83 | 44.09% | 43.89% | 0.5390 | 0.950 | 0 |
| 66 | `TRCA-BP640` | EEG Classical | DistanceBased | 90/90 | 49.68 | 42.40% | 42.46% | 0.5152 | 1.183 | 0 |
| 67 | `SyncNet-NB` | EEG Supervised DL | DeepLearning | 90/90 | 50.43 | 43.20% | 42.55% | 0.5050 | 0.980 | 0 |
| 68 | `FBTRCA` | EEG Classical | DistanceBased | 90/90 | 51.75 | 42.20% | 42.27% | 0.5192 | 1.506 | 2 |
| 69 | `TemplateCCA-BP640` | EEG Classical | DistanceBased | 90/90 | 53.63 | 41.12% | 42.07% | 0.5107 | 0.967 | 0 |

*Full distinct-classifier pool (85 canonical classifiers; 118 total configurations including preprocessing, probe, and random-weight controls in the interactive dashboard).*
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

# 2. Load a ranked league table or tidy long-form table across all 85 distinct classifiers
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
python -m neuroverse.experiments.reproduce --help                     # run and verify the JNE experiments
python -m neuroverse.experiments.ingest --wide-from D:/Results/EEG    # export wide summary CSVs
python -m neuroverse.experiments.tables                               # rebuild HTML + Markdown tables
```

The [paper reproduction guide](docs/reproducing-paper.md) covers the fixed splits,
dependencies, classifier runs and manuscript reports.

See [`docs/evaluation.md`](docs/evaluation.md) for metric definitions, baseline rules, and Multiverse export options.

## Repository layout

```text
Neuroverse/
├── docs/                        # Dataset provenance, taxonomy, evaluation & domain tables
├── results/
│   ├── neuroverse/              # Wide CSVs (85 distinct classifiers, 118 configs; 16 headline) & HTML suite
│   ├── neuroverse_paper_2026/   # Archived 30-problem DMLR 2026 Multiverse CSVs & pages
│   └── tsml-eval-20261111/      # Dated tsml-eval wide snapshot export
├── neuroverse/                  # Python package (metadata, result downloader & leaderboard tooling)
│   ├── datasets.py              # Archive registry (133 total, 90 open Core 30/30/30, 115 open scalp EEG)
│   ├── estimators.py            # Classifier metadata (16 headline -> 85 canonical -> 118 configs)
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
