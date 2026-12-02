# Leaderboards

`python -m neuroverse.experiments.tables` builds the three-page interactive dashboard in `results/neuroverse/` and updates the summary tables in `README.md` and this document.

## Interactive Dashboard Pages

| Page | Purpose | Scope |
|---|---|---|
| [`results/neuroverse/leaderboard.html`](../results/neuroverse/leaderboard.html) | Classifier leaderboard opening on the **16 Primary-Study Headline Classifiers** across the **Core 90 (`30/30/30`)** split with the **full 86-classifier Expanded Leaderboard** directly below and switching to **118 configurations**, with problem-type tabs, Split-by-Problem-Type columns, coverage switches, critical difference diagrams, and interactive result export | 16 headline &rarr; 86 distinct &rarr; 118 configs across 90 Core (115 Extended) scalp EEG problems |
| [`results/neuroverse/matrix.html`](../results/neuroverse/matrix.html) | Interactive problem-by-classifier score heatmap grouped under paradigm banners, with pool switcher (`16` / `86` / `118`), metric selector, multi-metric hover tooltips, and CSV/JSON export | 90 Core (115 Extended) problems &times; 16 / 86 / 118 classifiers |
| [`results/neuroverse/datasets.html`](../results/neuroverse/datasets.html) | Per-problem explorer comparing the `Default` floor, median, best score, winning paradigm, gain over floor, and spread | 90 Core (`30 MI + 30 Clinical + 30 Cognitive`) &amp; 115 Extended scalp EEG problems |
| [`results/neuroverse_paper_2026/leaderboard.html`](../results/neuroverse_paper_2026/leaderboard.html) | Archived Rushbrooke et al. (2026) DMLR paper leaderboard | 20 estimators across 30 archive problems |

## Benchmark Scope & Three-Tier Classifier Hierarchy

The primary benchmark scope is **`Core 90`** (`neuroverse_study` / `neuroverse_90`, listed in `eeg.txt`): a symmetric **`30 / 30 / 30`** design comprising **30 Motor Imagery**, **30 Clinical**, and **30 Cognitive** scalp-EEG classification problems. The remaining **24** non-MI BCI tasks (`6` Motor Execution, `8` ERP/P300, `6` VEP/SSVEP, and `4` Speech BCI) plus `1` Sleep staging task (`HaaglandenSleepStages`) remain available in the extended **115-problem** tabs (`All Scalp EEG`, `BCI`, `ME`, `ERP`, `VEP`, `Speech`, `Sleep`, listed in `eeg_114.txt`).

The result CSVs contain **118 classifier configurations** organised into three explicit pools (see [`docs/primary-16-classifiers.md`](primary-16-classifiers.md)):

1. **Headline Leaderboard (`HEADLINE_ESTIMATORS`, 16 primary-study classifiers, primary default)**:
   - **General TSML (`4`)**: `HC2`, `Arsenal`, `STC`, `DrCIF`
   - **EEG Classical (`4`)**: `CoSpectraLR-NB`, `XdawnTSLR-NB`, `TSLR-NB`, `DE-LR`
   - **EEG Supervised DL (`4`)**: `EEGNeX-NB`, `TMSANet-NB`, `TCFormer-NB`, `GCNsNet-NB`
   - **EEG Foundation (`4`, end-to-end fine-tuned)**: `LaBraM-FT`, `CBraMod-FT`, `REVE-FT`, `LUNA-FT`
2. **Expanded Distinct Classifiers (`CANONICAL_ESTIMATORS`, 86 classifiers)**:
   - One canonical representative per underlying algorithm across all five paradigms (15 General TSML, 27 EEG Classical, 34 EEG Supervised DL, 6 EEG Foundation, and 4 Tabular), avoiding clone bias in Friedman/Wilcoxon rank tests.
3. **All Configurations (`BAKEOFF_ESTIMATORS`, 118 configurations)**:
   - Adds **32 preprocessing, probe, tree-count, and random-weight ablation controls** (`VARIANT_ESTIMATORS`, such as `-BP140`/`-BP830` band-pass variants, `HC2-500-pc`, `DrCIF-200`, frozen linear probes `CBraMod`/`LaBraM`, and `*-random` architectural controls).

Because extended cluster experiments include computationally intensive hybrids (`HC2`, `FreshPRINCE`) as well as structurally restricted EEG methods (such as `TRCSP-LDA-MOABB` on binary tasks and `LaBraM-FT` on standard 10-20 channel labels), requiring 100% completion across all problems would exclude key methods while newly assimilated datasets finish running.

The leaderboard therefore provides two explicit ranking modes in the UI and Python API:

1. **Common Block (`>=80%` coverage, primary default)**:
   - For a selected problem scope of $N$ problems ($N_{\text{eval}}$ with at least one competitive score while newly assimilated problems await cluster runs), every classifier in the active pool with results on at least $\lceil 0.8 N_{\text{eval}} \rceil$ problems is admitted.
   - Admitted classifiers are then evaluated strictly on their **shared completed problem intersection** (`common_problems`), so mean ranks, mean balanced accuracy, mean accuracy, AUROC, log loss, wins (ties included), and Wilcoxon-Holm critical difference cliques are paired on the exact same problems.
   - Tighter common-block thresholds (`>=90%` and `100%`) can be selected directly in `leaderboard.html`.
2. **All Available (No coverage gate, descriptive mode)**:
   - Admits every classifier in the active pool with at least one result on the selected tab, normalising within-problem ranks to $[1, M]$ so partially completed or restricted pipelines (such as `FreshPRINCE` while cluster runs complete) can be inspected alongside full-archive methods.

## Downloading & Querying Results Interactively

Users can download or slice benchmark results in three ways:

1. **In the browser**: Click **Download Results** in the top bar of `leaderboard.html`, `matrix.html`, or `datasets.html` to pick a problem split, classifier pool, metric set, and export layout (`Wide CSV`, `Tidy Long CSV`, `Ranked League CSV`, or `JSON`), plus a copyable Python/CLI command.
2. **In Python (`neuroverse.load_results` / `neuroverse.download_results`)**:

```python
import neuroverse as nv

# Wide DataFrame (90 Core problems x 16 Headline classifiers)
core_balacc = nv.load_results(metric="balacc", split="core90", estimators="headline")

# Ranked league table across all 86 distinct classifiers on Motor Imagery
mi_league = nv.load_results(metric="balacc", split="MI", estimators="canonical", format="league")

# Export Multiverse per-estimator directories or tidy long CSVs
nv.download_results("export_mv", format="multiverse", split="core90", estimators="headline")
```

3. **From the terminal (`neuroverse-results` / `python -m neuroverse.results`)**:

```bash
neuroverse-results                                                                      # interactive wizard
neuroverse-results --split core90 --estimators headline --format league --out core.csv  # direct export
```

For custom HTML single-table generation, `leaderboard()` also works directly with both wide summary CSVs and Multiverse directories:

```python
from neuroverse.datasets import by_type
from neuroverse.experiments.tables import complete_estimators, leaderboard

erp_problems = by_type("ERP")
candidates = ["Deep4Net-NB", "EEGNeX-NB", "HC2", "MRHydra", "XdawnCov-TS-SVM-MOABB"]
leaderboard(
    datasets=erp_problems,
    estimators=complete_estimators(erp_problems, candidates, metric="balacc"),
    metrics=["balacc", "accuracy", "auroc", "logloss"],
    sort_by="balacc",
    critical_difference=True,
    output_path="erp_leaderboard.html",
)
```

---

## Domain Leaderboards (Top 15 per Problem Type)

<!-- LEADERBOARD_BY_TYPE:START -->
### Headline Classifiers on Core 90 & 30/30/30 Domains

#### Core 90 (30/30/30) - Headline Pool (90 problems; 83 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | Hybrid | 89/90 | 5.66 | 53.71% | 51.64% | 0.6579 | 0.924 | 11 | 49 |
| 2 | `Arsenal` | ConvolutionBased | 90/90 | 6.02 | 53.56% | 50.50% | 0.6412 | 4.290 | 4 | 42 |
| 3 | `REVE-FT` | DeepLearning | 90/90 | 6.07 | 51.90% | 51.75% | 0.6480 | 1.145 | 18 | 45 |
| 4 | `STC` | ShapeletBased | 89/90 | 6.84 | 52.68% | 49.46% | 0.6395 | 0.954 | 6 | 34 |
| 5 | `DrCIF` | IntervalBased | 89/90 | 7.14 | 51.04% | 47.92% | 0.6235 | 0.987 | 8 | 37 |
| 6 | `EEGNeX-NB` | DeepLearning | 90/90 | 7.69 | 49.86% | 49.94% | 0.6317 | 0.957 | 9 | 31 |
| 7 | `LaBraM-FT` | DeepLearning | 90/90 | 8.46 | 49.05% | 49.60% | 0.6309 | 1.104 | 4 | 25 |
| 8 | `CoSpectraLR-NB` | FeatureBased | 90/90 | 8.83 | 49.29% | 47.54% | 0.5912 | 2.226 | 4 | 20 |
| 9 | `LUNA-FT` | DeepLearning | 84/90 | 9.27 | 47.18% | 47.26% | 0.6078 | 1.006 | 2 | 20 |
| 10 | `DE-LR` | FeatureBased | 90/90 | 9.34 | 49.10% | 46.99% | 0.6034 | 1.592 | 8 | 17 |
| 11 | `TCFormer-NB` | DeepLearning | 90/90 | 9.39 | 47.53% | 47.78% | 0.6144 | 0.963 | 3 | 21 |
| 12 | `TSLR-NB` | FeatureBased | 90/90 | 9.42 | 48.38% | 47.20% | 0.6039 | 1.271 | 6 | 20 |
| 13 | `XdawnTSLR-NB` | FeatureBased | 90/90 | 9.62 | 47.81% | 47.35% | 0.5989 | 1.036 | 3 | 15 |
| 14 | `TMSANet-NB` | DeepLearning | 90/90 | 10.14 | 46.38% | 47.42% | 0.6113 | 1.014 | 1 | 10 |
| 15 | `CBraMod-FT` | DeepLearning | 90/90 | 10.37 | 46.04% | 46.42% | 0.5889 | 1.024 | 0 | 10 |
| 16 | `GCNsNet-NB` | DeepLearning | 90/90 | 11.73 | 42.83% | 43.26% | 0.5520 | 1.063 | 3 | 13 |

#### Motor Imagery - Headline Pool (30 problems; 28 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `REVE-FT` | DeepLearning | 30/30 | 3.75 | 56.43% | 56.21% | 0.7005 | 1.035 | 11 | 21 |
| 2 | `HC2` | Hybrid | 29/30 | 4.98 | 55.75% | 53.55% | 0.6989 | 0.919 | 2 | 19 |
| 3 | `DrCIF` | IntervalBased | 29/30 | 5.80 | 55.02% | 51.89% | 0.6852 | 0.938 | 3 | 13 |
| 4 | `Arsenal` | ConvolutionBased | 30/30 | 6.16 | 54.83% | 52.60% | 0.6796 | 3.841 | 0 | 14 |
| 5 | `EEGNeX-NB` | DeepLearning | 30/30 | 7.16 | 52.08% | 51.16% | 0.6545 | 0.962 | 4 | 11 |
| 6 | `STC` | ShapeletBased | 29/30 | 8.00 | 53.38% | 50.48% | 0.6637 | 0.942 | 1 | 8 |
| 7 | `LaBraM-FT` | DeepLearning | 30/30 | 8.29 | 50.77% | 50.75% | 0.6466 | 1.057 | 2 | 8 |
| 8 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 8.88 | 49.55% | 48.58% | 0.6209 | 2.658 | 2 | 6 |
| 9 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.23 | 49.60% | 49.33% | 0.6365 | 1.055 | 1 | 6 |
| 10 | `LUNA-FT` | DeepLearning | 29/30 | 9.46 | 48.62% | 47.83% | 0.6145 | 0.979 | 0 | 7 |
| 11 | `TCFormer-NB` | DeepLearning | 30/30 | 9.54 | 48.74% | 48.50% | 0.6190 | 0.973 | 1 | 9 |
| 12 | `TMSANet-NB` | DeepLearning | 30/30 | 9.61 | 49.07% | 49.39% | 0.6352 | 1.008 | 0 | 2 |
| 13 | `DE-LR` | FeatureBased | 30/30 | 10.12 | 49.10% | 47.33% | 0.6256 | 1.339 | 2 | 5 |
| 14 | `TSLR-NB` | FeatureBased | 30/30 | 10.52 | 46.64% | 46.06% | 0.5971 | 1.282 | 1 | 5 |
| 15 | `CBraMod-FT` | DeepLearning | 30/30 | 11.25 | 45.61% | 46.69% | 0.5987 | 1.009 | 0 | 3 |
| 16 | `GCNsNet-NB` | DeepLearning | 30/30 | 13.25 | 41.84% | 42.65% | 0.5382 | 1.080 | 0 | 2 |

#### Clinical - Headline Pool (30 problems; 25 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `STC` | ShapeletBased | 30/30 | 6.06 | 59.21% | 55.35% | 0.6206 | 0.815 | 4 | 13 |
| 2 | `TSLR-NB` | FeatureBased | 30/30 | 6.26 | 59.46% | 57.49% | 0.6422 | 1.094 | 5 | 11 |
| 3 | `Arsenal` | ConvolutionBased | 30/30 | 6.60 | 58.33% | 53.97% | 0.5964 | 5.369 | 2 | 12 |
| 4 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 7.52 | 56.36% | 53.00% | 0.5654 | 2.142 | 0 | 7 |
| 5 | `EEGNeX-NB` | DeepLearning | 30/30 | 7.82 | 55.59% | 56.49% | 0.6217 | 0.763 | 1 | 9 |
| 6 | `DE-LR` | FeatureBased | 30/30 | 8.16 | 56.52% | 54.51% | 0.6048 | 2.009 | 2 | 6 |
| 7 | `HC2` | Hybrid | 30/30 | 8.22 | 56.66% | 54.80% | 0.6034 | 0.779 | 1 | 8 |
| 8 | `TCFormer-NB` | DeepLearning | 30/30 | 8.62 | 52.89% | 54.37% | 0.6249 | 0.752 | 1 | 8 |
| 9 | `LUNA-FT` | DeepLearning | 25/30 | 8.86 | 51.04% | 51.94% | 0.5963 | 0.892 | 1 | 7 |
| 10 | `LaBraM-FT` | DeepLearning | 30/30 | 9.02 | 52.89% | 54.06% | 0.6081 | 0.972 | 2 | 6 |
| 11 | `REVE-FT` | DeepLearning | 30/30 | 9.26 | 52.51% | 52.65% | 0.5861 | 1.079 | 2 | 10 |
| 12 | `CBraMod-FT` | DeepLearning | 30/30 | 9.66 | 50.65% | 50.79% | 0.5527 | 0.886 | 0 | 3 |
| 13 | `GCNsNet-NB` | DeepLearning | 30/30 | 9.66 | 48.18% | 49.74% | 0.5629 | 0.876 | 3 | 9 |
| 14 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.72 | 53.97% | 53.23% | 0.5741 | 0.825 | 1 | 4 |
| 15 | `DrCIF` | IntervalBased | 30/30 | 10.12 | 50.78% | 48.40% | 0.5338 | 0.927 | 2 | 7 |
| 16 | `TMSANet-NB` | DeepLearning | 30/30 | 10.44 | 48.74% | 51.27% | 0.5852 | 0.859 | 0 | 4 |

#### Cognitive - Headline Pool (30 problems; 30 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | Hybrid | 30/30 | 4.15 | 49.35% | 47.22% | 0.6650 | 1.050 | 8 | 22 |
| 2 | `Arsenal` | ConvolutionBased | 30/30 | 5.42 | 48.39% | 45.65% | 0.6428 | 3.809 | 2 | 16 |
| 3 | `REVE-FT` | DeepLearning | 30/30 | 5.57 | 47.16% | 46.83% | 0.6506 | 1.303 | 5 | 14 |
| 4 | `DrCIF` | IntervalBased | 30/30 | 5.90 | 47.55% | 43.80% | 0.6407 | 1.083 | 3 | 17 |
| 5 | `STC` | ShapeletBased | 30/30 | 6.42 | 46.57% | 43.61% | 0.6327 | 1.083 | 1 | 13 |
| 6 | `EEGNeX-NB` | DeepLearning | 30/30 | 8.08 | 43.02% | 43.34% | 0.6187 | 1.115 | 4 | 11 |
| 7 | `LaBraM-FT` | DeepLearning | 30/30 | 8.15 | 44.25% | 44.82% | 0.6352 | 1.259 | 0 | 11 |
| 8 | `LUNA-FT` | DeepLearning | 30/30 | 9.43 | 42.60% | 42.83% | 0.6113 | 1.126 | 1 | 6 |
| 9 | `DE-LR` | FeatureBased | 30/30 | 9.60 | 42.90% | 40.41% | 0.5815 | 1.482 | 4 | 6 |
| 10 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 9.88 | 43.16% | 42.02% | 0.5849 | 1.893 | 2 | 7 |
| 11 | `TCFormer-NB` | DeepLearning | 30/30 | 9.88 | 41.94% | 41.61% | 0.6015 | 1.129 | 1 | 4 |
| 12 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.90 | 41.00% | 40.60% | 0.5844 | 1.193 | 1 | 5 |
| 13 | `CBraMod-FT` | DeepLearning | 30/30 | 10.15 | 42.59% | 42.52% | 0.6099 | 1.153 | 0 | 4 |
| 14 | `TMSANet-NB` | DeepLearning | 30/30 | 10.40 | 41.92% | 42.37% | 0.6108 | 1.148 | 1 | 4 |
| 15 | `TSLR-NB` | FeatureBased | 30/30 | 11.03 | 40.77% | 39.70% | 0.5782 | 1.409 | 0 | 4 |
| 16 | `GCNsNet-NB` | DeepLearning | 30/30 | 12.03 | 39.30% | 38.43% | 0.5557 | 1.202 | 0 | 2 |

*See [`docs/cognitive-30-results.md`](cognitive-30-results.md) for the multi-metric rank comparison and the full `30 x 16` per-problem accuracy matrix.*

### Expanded 86-Classifier Leaderboards (Top 15 per Scope)

#### Core 90 (30/30/30) (90 problems; 43 common; 66 classifiers &ge;72/90)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 89/90 | 14.59 | 54.97% | 52.88% | 4 | 17 |
| 2 | `REVE-FT` | EEG Foundation | 90/90 | 14.88 | 55.44% | 54.76% | 9 | 15 |
| 3 | `Arsenal` | General TSML | 90/90 | 16.30 | 54.76% | 52.15% | 1 | 13 |
| 4 | `DrCIF` | General TSML | 89/90 | 20.15 | 52.68% | 49.36% | 1 | 8 |
| 5 | `STC` | General TSML | 89/90 | 20.53 | 53.06% | 50.18% | 1 | 8 |
| 6 | `RDST` | General TSML | 90/90 | 22.40 | 52.27% | 49.53% | 2 | 5 |
| 7 | `QUANT` | General TSML | 90/90 | 22.91 | 52.30% | 49.00% | 1 | 5 |
| 8 | `EEGNeX-NB` | EEG Supervised DL | 90/90 | 24.74 | 50.62% | 50.78% | 4 | 8 |
| 9 | `RotationForest` | Tabular | 80/90 | 25.15 | 50.59% | 47.22% | 3 | 5 |
| 10 | `MRHydra` | General TSML | 90/90 | 25.38 | 51.43% | 49.51% | 3 | 4 |
| 11 | `TSSVM-MOABB` | EEG Classical | 90/90 | 26.36 | 51.24% | 48.13% | 1 | 2 |
| 12 | `DE-LR` | EEG Classical | 90/90 | 26.81 | 50.56% | 48.51% | 0 | 6 |
| 13 | `EEGInceptionMI-NB` | EEG Supervised DL | 90/90 | 27.27 | 50.15% | 49.97% | 1 | 3 |
| 14 | `LaBraM-FT` | EEG Foundation | 90/90 | 27.30 | 50.52% | 50.29% | 0 | 6 |
| 15 | `XdawnTSLR-NB` | EEG Classical | 90/90 | 27.50 | 49.30% | 48.51% | 0 | 6 |
| 16 | `TSception-NB` | EEG Supervised DL | 90/90 | 27.92 | 49.57% | 49.47% | 1 | 4 |
| 17 | `TSLR-MOABB` | EEG Classical | 86/90 | 28.22 | 50.57% | 48.68% | 1 | 4 |
| 18 | `DLCSP-shLDA-MOABB` | EEG Classical | 90/90 | 28.48 | 50.64% | 47.04% | 1 | 2 |
| 19 | `DE-SVM` | EEG Classical | 90/90 | 28.87 | 49.69% | 46.57% | 1 | 2 |
| 20 | `TSEN-MOABB` | EEG Classical | 90/90 | 29.14 | 50.36% | 48.43% | 1 | 4 |
| 21 | `CoSpectraLR-NB` | EEG Classical | 90/90 | 29.45 | 50.01% | 48.84% | 1 | 4 |
| 22 | `TMSANet-NB` | EEG Supervised DL | 90/90 | 30.05 | 49.26% | 49.60% | 0 | 2 |
| 23 | `CSP-SVM-MOABB` | EEG Classical | 90/90 | 30.22 | 51.14% | 47.80% | 2 | 6 |
| 24 | `CSP-LDA-MOABB` | EEG Classical | 86/90 | 30.29 | 50.19% | 46.75% | 1 | 4 |
| 25 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | 84/90 | 30.31 | 48.52% | 45.70% | 0 | 2 |
| 26 | `Deep4Net-NB` | EEG Supervised DL | 88/90 | 30.49 | 48.70% | 48.37% | 0 | 4 |
| 27 | `LUNA-FT` | EEG Foundation | 84/90 | 30.78 | 49.03% | 48.37% | 0 | 3 |
| 28 | `FgMDM-MOABB` | EEG Classical | 90/90 | 31.53 | 48.94% | 47.59% | 0 | 2 |
| 29 | `TSLR-NB` | EEG Classical | 90/90 | 31.67 | 48.50% | 47.04% | 0 | 2 |
| 30 | `TCFormer-NB` | EEG Supervised DL | 90/90 | 32.19 | 48.88% | 48.01% | 0 | 4 |
| 31 | `SPARCNet-NB` | EEG Supervised DL | 88/90 | 32.72 | 47.60% | 47.45% | 0 | 2 |
| 32 | `TRACE` | EEG Classical | 75/90 | 32.79 | 48.64% | 47.35% | 0 | 1 |
| 33 | `EEGSimpleConv-NB` | EEG Supervised DL | 77/90 | 32.92 | 48.58% | 47.30% | 1 | 1 |
| 34 | `FBCSP-SVM-MOABB` | EEG Classical | 90/90 | 33.16 | 48.98% | 46.03% | 0 | 5 |
| 35 | `EEGConformer-NB` | EEG Supervised DL | 87/90 | 33.52 | 47.73% | 48.65% | 1 | 2 |
| 36 | `LogVar-LDA-MOABB` | EEG Classical | 90/90 | 33.60 | 47.92% | 45.58% | 0 | 1 |
| 37 | `Catch22` | General TSML | 88/90 | 33.88 | 47.49% | 43.94% | 0 | 3 |
| 38 | `LogVar-SVM-MOABB` | EEG Classical | 89/90 | 34.40 | 48.10% | 44.83% | 0 | 0 |
| 39 | `ShallowFBCSPNet-NB` | EEG Supervised DL | 88/90 | 34.41 | 46.81% | 46.37% | 0 | 1 |
| 40 | `CTNet-NB` | EEG Supervised DL | 88/90 | 34.95 | 48.07% | 47.65% | 0 | 0 |
| 41 | `EEGInceptionERP-NB` | EEG Supervised DL | 90/90 | 35.94 | 47.29% | 47.33% | 0 | 2 |
| 42 | `EEGNet-NB` | EEG Supervised DL | 87/90 | 36.33 | 46.71% | 47.22% | 0 | 0 |
| 43 | `CNN` | General TSML | 83/90 | 36.63 | 46.78% | 43.94% | 0 | 2 |
| 44 | `MDM-MOABB` | EEG Classical | 86/90 | 36.88 | 47.78% | 46.56% | 1 | 3 |
| 45 | `CBraMod-FT` | EEG Foundation | 90/90 | 37.01 | 46.55% | 46.89% | 0 | 1 |
| 46 | `InceptionTime` | General TSML | 90/90 | 37.83 | 46.12% | 44.39% | 1 | 3 |
| 47 | `SVM` | Tabular | 86/90 | 37.92 | 45.32% | 41.79% | 0 | 2 |
| 48 | `LITETime-MV` | General TSML | 73/90 | 38.14 | 46.58% | 44.85% | 1 | 4 |
| 49 | `ERPCov-MDM-MOABB` | EEG Classical | 86/90 | 38.78 | 47.06% | 45.93% | 0 | 2 |
| 50 | `AttentionBaseNet-NB` | EEG Supervised DL | 90/90 | 39.56 | 46.17% | 45.93% | 0 | 0 |
| 51 | `ATCNet-NB` | EEG Supervised DL | 90/90 | 40.40 | 46.35% | 45.77% | 0 | 0 |
| 52 | `XdawnCov-MDM-MOABB` | EEG Classical | 85/90 | 40.47 | 46.53% | 45.57% | 1 | 1 |
| 53 | `EEGITNet-NB` | EEG Supervised DL | 90/90 | 40.48 | 44.86% | 46.05% | 0 | 1 |
| 54 | `RandomForest` | Tabular | 86/90 | 40.48 | 44.84% | 41.89% | 0 | 1 |
| 55 | `LogisticRegression` | Tabular | 86/90 | 40.64 | 44.19% | 43.14% | 1 | 1 |
| 56 | `MSCFormer-NB` | EEG Supervised DL | 90/90 | 41.95 | 44.03% | 45.05% | 0 | 0 |
| 57 | `BDTCN-NB` | EEG Supervised DL | 90/90 | 42.08 | 43.96% | 43.83% | 0 | 2 |
| 58 | `RiemannianKNN-OAS-BP140` | EEG Classical | 89/90 | 42.72 | 44.69% | 44.02% | 1 | 2 |
| 59 | `GCNsNet-NB` | EEG Supervised DL | 90/90 | 43.91 | 43.96% | 44.04% | 0 | 0 |
| 60 | `EEGMiner-NB` | EEG Supervised DL | 86/90 | 44.87 | 43.40% | 43.99% | 0 | 0 |
| 61 | `xDAWN-LDA-MOABB` | EEG Classical | 86/90 | 45.59 | 43.10% | 41.36% | 0 | 1 |
| 62 | `MSVTNet-NB` | EEG Supervised DL | 90/90 | 46.60 | 43.16% | 43.49% | 0 | 0 |
| 63 | `TRCA-BP640` | EEG Classical | 85/90 | 48.03 | 41.06% | 41.24% | 0 | 0 |
| 64 | `SyncNet-NB` | EEG Supervised DL | 90/90 | 48.37 | 42.05% | 40.85% | 0 | 0 |
| 65 | `FBTRCA` | EEG Classical | 90/90 | 50.03 | 41.04% | 41.10% | 2 | 2 |
| 66 | `TemplateCCA-BP640` | EEG Classical | 85/90 | 51.09 | 40.93% | 41.10% | 0 | 0 |

#### Motor Imagery (30 problems; 21 common; 80 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `REVE-FT` | EEG Foundation | 30/30 | 14.26 | 62.06% | 62.06% | 7 | 11 |
| 2 | `HC2` | General TSML | 29/30 | 14.93 | 60.73% | 59.57% | 0 | 7 |
| 3 | `Arsenal` | General TSML | 30/30 | 18.74 | 59.57% | 58.37% | 0 | 4 |
| 4 | `DrCIF` | General TSML | 29/30 | 18.79 | 59.96% | 57.57% | 1 | 6 |
| 5 | `QUANT` | General TSML | 30/30 | 24.52 | 58.80% | 56.52% | 0 | 2 |
| 6 | `STC` | General TSML | 29/30 | 24.52 | 58.39% | 56.31% | 0 | 2 |
| 7 | `RDST` | General TSML | 30/30 | 24.83 | 57.61% | 55.71% | 2 | 3 |
| 8 | `MRHydra` | General TSML | 30/30 | 26.10 | 57.04% | 56.02% | 1 | 2 |
| 9 | `RotationForest` | Tabular | 26/30 | 26.64 | 57.34% | 55.10% | 2 | 3 |
| 10 | `EEGNeX-NB` | EEG Supervised DL | 30/30 | 27.10 | 56.70% | 56.40% | 2 | 5 |
| 11 | `TSLR-MOABB` | EEG Classical | 28/30 | 28.12 | 56.29% | 55.19% | 0 | 3 |
| 12 | `TSEN-MOABB` | EEG Classical | 30/30 | 29.12 | 56.22% | 55.04% | 0 | 3 |
| 13 | `LaBraM-FT` | EEG Foundation | 30/30 | 29.36 | 56.54% | 56.19% | 0 | 2 |
| 14 | `AUG-TANG-SVM-MOABB` | EEG Classical | 24/30 | 29.86 | 56.80% | 54.71% | 2 | 5 |
| 15 | `TSSVM-MOABB` | EEG Classical | 30/30 | 30.10 | 56.15% | 53.92% | 1 | 2 |

#### Clinical (30 problems; 11 common; 64 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `TSLR-NB` | EEG Classical | 30/30 | 17.05 | 57.07% | 54.95% | 0 | 2 |
| 2 | `ERPCov-MDM-MOABB` | EEG Classical | 28/30 | 19.55 | 56.62% | 56.17% | 0 | 3 |
| 3 | `TSSVM-MOABB` | EEG Classical | 30/30 | 19.55 | 54.40% | 50.92% | 0 | 1 |
| 4 | `DE-SVM` | EEG Classical | 30/30 | 19.95 | 55.93% | 53.69% | 0 | 2 |
| 5 | `FgMDM-MOABB` | EEG Classical | 30/30 | 22.36 | 53.96% | 51.89% | 0 | 3 |
| 6 | `Arsenal` | General TSML | 30/30 | 22.95 | 54.96% | 52.43% | 1 | 4 |
| 7 | `TRACE` | EEG Classical | 26/30 | 23.64 | 52.39% | 51.35% | 0 | 1 |
| 8 | `MDM-MOABB` | EEG Classical | 28/30 | 24.27 | 53.78% | 52.84% | 0 | 0 |
| 9 | `TSLR-MOABB` | EEG Classical | 28/30 | 25.09 | 52.04% | 50.49% | 1 | 1 |
| 10 | `EEGNeX-NB` | EEG Supervised DL | 30/30 | 25.95 | 53.60% | 54.63% | 0 | 1 |
| 11 | `MRHydra` | General TSML | 30/30 | 26.50 | 52.99% | 50.70% | 1 | 1 |
| 12 | `HC2` | General TSML | 30/30 | 26.91 | 52.29% | 51.15% | 0 | 2 |
| 13 | `EEGInceptionMI-NB` | EEG Supervised DL | 30/30 | 27.05 | 53.33% | 51.64% | 0 | 0 |
| 14 | `DLCSP-shLDA-MOABB` | EEG Classical | 30/30 | 27.05 | 51.79% | 49.02% | 2 | 2 |
| 15 | `CSP-LDA-MOABB` | EEG Classical | 28/30 | 27.18 | 51.90% | 49.19% | 1 | 3 |

#### Cognitive (30 problems; 22 common; 73 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 30/30 | 13.23 | 50.84% | 48.06% | 4 | 9 |
| 2 | `DrCIF` | General TSML | 30/30 | 13.52 | 50.25% | 45.42% | 1 | 4 |
| 3 | `REVE-FT` | EEG Foundation | 30/30 | 17.20 | 49.31% | 48.91% | 3 | 7 |
| 4 | `Arsenal` | General TSML | 30/30 | 17.43 | 49.73% | 46.13% | 1 | 6 |
| 5 | `STC` | General TSML | 30/30 | 17.95 | 48.91% | 45.05% | 0 | 5 |
| 6 | `RDST` | General TSML | 30/30 | 18.95 | 49.09% | 46.00% | 0 | 4 |
| 7 | `RotationForest` | Tabular | 29/30 | 21.45 | 47.59% | 42.96% | 1 | 3 |
| 8 | `QUANT` | General TSML | 30/30 | 23.93 | 48.28% | 43.79% | 1 | 2 |
| 9 | `EEGNeX-NB` | EEG Supervised DL | 30/30 | 24.50 | 46.18% | 46.53% | 3 | 6 |
| 10 | `LaBraM-FT` | EEG Foundation | 30/30 | 25.73 | 47.18% | 47.96% | 0 | 6 |
| 11 | `TSception-NB` | EEG Supervised DL | 30/30 | 26.41 | 46.00% | 46.51% | 0 | 2 |
| 12 | `TCFormer-NB` | EEG Supervised DL | 30/30 | 27.16 | 45.86% | 45.15% | 0 | 0 |
| 13 | `Catch22` | General TSML | 30/30 | 27.84 | 47.09% | 41.76% | 1 | 4 |
| 14 | `TIDNet-NB` | EEG Supervised DL | 27/30 | 28.20 | 45.59% | 45.81% | 0 | 0 |
| 15 | `LUNA-FT` | EEG Foundation | 30/30 | 29.05 | 45.12% | 45.39% | 0 | 2 |

#### All Scalp EEG (115 problems; 53 common; 73 classifiers &ge;92/114 evaluated)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 111/115 | 13.06 | 58.54% | 54.71% | 6 | 24 |
| 2 | `Arsenal` | General TSML | 114/115 | 14.69 | 58.00% | 53.59% | 2 | 20 |
| 3 | `DrCIF` | General TSML | 112/115 | 19.52 | 56.18% | 51.10% | 1 | 8 |
| 4 | `STC` | General TSML | 111/115 | 20.23 | 56.77% | 52.12% | 1 | 10 |
| 5 | `QUANT` | General TSML | 114/115 | 22.92 | 55.78% | 50.78% | 0 | 7 |
| 6 | `RDST` | General TSML | 113/115 | 23.94 | 55.56% | 51.03% | 2 | 6 |
| 7 | `RotationForest` | Tabular | 100/115 | 24.38 | 55.16% | 50.00% | 3 | 6 |
| 8 | `MRHydra` | General TSML | 113/115 | 25.99 | 54.63% | 51.27% | 3 | 4 |
| 9 | `EEGInceptionMI-NB` | EEG Supervised DL | 113/115 | 27.89 | 54.26% | 53.67% | 1 | 5 |
| 10 | `TSSVM-MOABB` | EEG Classical | 113/115 | 28.04 | 53.90% | 48.96% | 2 | 3 |
| 11 | `EEGNeX-NB` | EEG Supervised DL | 113/115 | 28.17 | 52.35% | 53.40% | 6 | 11 |
| 12 | `DLCSP-shLDA-MOABB` | EEG Classical | 114/115 | 29.15 | 53.61% | 48.36% | 1 | 2 |
| 13 | `LaBraM-FT` | EEG Foundation | 104/115 | 29.31 | 55.18% | 54.91% | 0 | 8 |
| 14 | `DE-LR` | EEG Classical | 114/115 | 29.39 | 53.22% | 49.30% | 0 | 6 |
| 15 | `TIDNet-NB` | EEG Supervised DL | 94/115 | 29.77 | 51.55% | 51.85% | 0 | 2 |

#### BCI (All) (54 problems; 30 common; 74 classifiers &ge;43/53 evaluated)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 50/54 | 12.15 | 57.82% | 56.93% | 2 | 13 |
| 2 | `Arsenal` | General TSML | 53/54 | 15.40 | 56.35% | 55.45% | 1 | 8 |
| 3 | `DrCIF` | General TSML | 51/54 | 16.98 | 56.35% | 54.57% | 1 | 6 |
| 4 | `STC` | General TSML | 50/54 | 19.58 | 56.14% | 54.61% | 0 | 4 |
| 5 | `QUANT` | General TSML | 53/54 | 21.60 | 55.25% | 53.56% | 0 | 4 |
| 6 | `RotationForest` | Tabular | 45/54 | 22.07 | 55.90% | 54.25% | 2 | 4 |
| 7 | `RDST` | General TSML | 52/54 | 22.85 | 54.38% | 53.00% | 2 | 5 |
| 8 | `MRHydra` | General TSML | 52/54 | 23.33 | 53.75% | 52.96% | 2 | 2 |
| 9 | `EEGNeX-NB` | EEG Supervised DL | 53/54 | 24.98 | 53.48% | 53.40% | 5 | 9 |
| 10 | `TIDNet-NB` | EEG Supervised DL | 51/54 | 26.27 | 52.27% | 52.54% | 0 | 1 |
| 11 | `XdawnTSLR-NB` | EEG Classical | 53/54 | 27.23 | 52.21% | 51.81% | 1 | 3 |
| 12 | `LaBraM-FT` | EEG Foundation | 43/54 | 27.35 | 56.47% | 56.32% | 0 | 5 |
| 13 | `TSception-NB` | EEG Supervised DL | 45/54 | 28.70 | 52.16% | 52.17% | 0 | 3 |
| 14 | `EEGInceptionMI-NB` | EEG Supervised DL | 53/54 | 28.73 | 53.77% | 54.20% | 0 | 2 |
| 15 | `TSLR-MOABB` | EEG Classical | 51/54 | 29.07 | 51.51% | 50.65% | 0 | 4 |

#### Motor Execution (6 problems; 4 common; 75 classifiers &ge;5/6)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 6/6 | 9.25 | 72.05% | 72.05% | 0 | 2 |
| 2 | `Arsenal` | General TSML | 6/6 | 10.50 | 70.20% | 70.28% | 0 | 1 |
| 3 | `TCFormer-NB` | EEG Supervised DL | 6/6 | 11.50 | 70.19% | 70.25% | 2 | 2 |
| 4 | `EEGNeX-NB` | EEG Supervised DL | 6/6 | 12.00 | 71.65% | 71.71% | 1 | 3 |
| 5 | `TIDNet-NB` | EEG Supervised DL | 6/6 | 13.75 | 69.94% | 69.94% | 0 | 1 |
| 6 | `TSception-NB` | EEG Supervised DL | 5/6 | 14.12 | 69.39% | 69.48% | 0 | 1 |
| 7 | `SPARCNet-NB` | EEG Supervised DL | 6/6 | 15.88 | 68.14% | 68.29% | 0 | 0 |
| 8 | `RotationForest` | Tabular | 5/6 | 16.75 | 68.78% | 68.87% | 0 | 1 |
| 9 | `STC` | General TSML | 6/6 | 17.00 | 67.90% | 67.98% | 0 | 0 |
| 10 | `Deep4Net-NB` | EEG Supervised DL | 6/6 | 18.00 | 68.22% | 68.28% | 0 | 0 |
| 11 | `CTNet-NB` | EEG Supervised DL | 6/6 | 19.75 | 67.17% | 67.21% | 0 | 1 |
| 12 | `DrCIF` | General TSML | 6/6 | 20.00 | 66.58% | 66.53% | 0 | 0 |
| 13 | `EEGInceptionMI-NB` | EEG Supervised DL | 6/6 | 20.38 | 66.46% | 66.32% | 0 | 1 |
| 14 | `EEGConformer-NB` | EEG Supervised DL | 6/6 | 20.75 | 66.54% | 66.58% | 0 | 2 |
| 15 | `FBMSNet-NB` | EEG Supervised DL | 6/6 | 21.12 | 65.73% | 65.63% | 0 | 0 |

#### ERP / P300 (8 problems; 7 common; 67 classifiers &ge;7/8)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `Arsenal` | General TSML | 8/8 | 7.57 | 80.82% | 57.22% | 0 | 4 |
| 2 | `HC2` | General TSML | 7/8 | 8.57 | 80.94% | 58.68% | 2 | 5 |
| 3 | `DrCIF` | General TSML | 7/8 | 9.93 | 81.12% | 56.40% | 1 | 1 |
| 4 | `SVM` | Tabular | 7/8 | 13.50 | 79.81% | 55.93% | 1 | 1 |
| 5 | `STC` | General TSML | 7/8 | 13.86 | 79.68% | 55.70% | 1 | 3 |
| 6 | `RotationForest` | Tabular | 7/8 | 15.21 | 80.31% | 55.63% | 1 | 2 |
| 7 | `Catch22` | General TSML | 7/8 | 15.71 | 79.23% | 54.74% | 0 | 0 |
| 8 | `TRCSP-LDA-MOABB` | EEG Classical | 8/8 | 16.50 | 76.22% | 51.42% | 1 | 0 |
| 9 | `DE-LR` | EEG Classical | 8/8 | 16.57 | 76.52% | 51.95% | 1 | 0 |
| 10 | `TSEN-MOABB` | EEG Classical | 8/8 | 17.43 | 75.95% | 52.52% | 1 | 0 |
| 11 | `CNN` | General TSML | 8/8 | 17.79 | 79.46% | 58.49% | 0 | 0 |
| 12 | `QUANT` | General TSML | 8/8 | 18.00 | 79.36% | 54.89% | 0 | 0 |
| 13 | `RDST` | General TSML | 7/8 | 18.07 | 80.52% | 57.32% | 0 | 1 |
| 14 | `DLCSP-shLDA-MOABB` | EEG Classical | 8/8 | 18.14 | 75.99% | 51.18% | 1 | 0 |
| 15 | `TSLR-MOABB` | EEG Classical | 8/8 | 18.93 | 75.71% | 52.30% | 1 | 0 |

#### VEP / SSVEP (6 problems; 3 common; 74 classifiers &ge;4/5 evaluated)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `STC` | General TSML | 4/6 | 9.33 | 38.32% | 37.42% | 0 | 1 |
| 2 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | 5/6 | 12.50 | 55.28% | 54.58% | 0 | 0 |
| 3 | `RDST` | General TSML | 5/6 | 13.00 | 31.64% | 31.01% | 0 | 0 |
| 4 | `HC2` | General TSML | 4/6 | 13.33 | 31.92% | 31.15% | 0 | 1 |
| 5 | `DrCIF` | General TSML | 5/6 | 13.33 | 31.59% | 30.50% | 0 | 0 |
| 6 | `AUG-TANG-SVM-MOABB` | EEG Classical | 4/6 | 13.67 | 43.89% | 43.12% | 0 | 1 |
| 7 | `MRHydra` | General TSML | 5/6 | 13.83 | 30.83% | 30.27% | 0 | 0 |
| 8 | `QUANT` | General TSML | 5/6 | 14.00 | 30.33% | 29.36% | 0 | 0 |
| 9 | `XdawnCov-MDM-MOABB` | EEG Classical | 5/6 | 14.83 | 53.90% | 53.80% | 0 | 1 |
| 10 | `xDAWN-LDA-MOABB` | EEG Classical | 4/6 | 15.50 | 47.87% | 47.63% | 0 | 0 |
| 11 | `Arsenal` | General TSML | 5/6 | 17.00 | 28.58% | 27.95% | 0 | 1 |
| 12 | `FBCSP-SVM-MOABB` | EEG Classical | 5/6 | 18.33 | 32.35% | 31.01% | 0 | 0 |
| 13 | `TemplateCCA-BP640` | EEG Classical | 5/6 | 19.00 | 50.29% | 50.29% | 0 | 1 |
| 14 | `ERPCov-MDM-MOABB` | EEG Classical | 4/6 | 19.33 | 49.87% | 49.82% | 0 | 1 |
| 15 | `FBTRCA` | EEG Classical | 5/6 | 19.83 | 63.75% | 63.74% | 1 | 2 |

#### Speech BCI (4 problems; 4 common; 75 classifiers &ge;4/4)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `TDE` | General TSML | 4/4 | 3.50 | 35.70% | 35.75% | 3 | 3 |
| 2 | `QUANT` | General TSML | 4/4 | 12.25 | 33.12% | 33.41% | 0 | 3 |
| 3 | `HC2` | General TSML | 4/4 | 13.62 | 31.04% | 31.03% | 0 | 2 |
| 4 | `RotationForest` | Tabular | 4/4 | 15.25 | 28.88% | 28.95% | 0 | 0 |
| 5 | `STC` | General TSML | 4/4 | 15.75 | 30.12% | 30.07% | 1 | 2 |
| 6 | `RiemannianKNN-OAS-BP140` | EEG Classical | 4/4 | 18.88 | 30.19% | 30.17% | 0 | 0 |
| 7 | `CoSpectraLR-NB` | EEG Classical | 4/4 | 22.88 | 26.39% | 26.40% | 0 | 0 |
| 8 | `TSSVM-MOABB` | EEG Classical | 4/4 | 24.00 | 28.27% | 28.22% | 0 | 0 |
| 9 | `DrCIF` | General TSML | 4/4 | 24.62 | 31.91% | 32.07% | 0 | 2 |
| 10 | `SVM` | Tabular | 4/4 | 27.12 | 26.22% | 25.90% | 0 | 0 |
| 11 | `Arsenal` | General TSML | 4/4 | 27.38 | 26.85% | 26.85% | 0 | 0 |
| 12 | `MRHydra` | General TSML | 4/4 | 27.50 | 27.41% | 27.59% | 0 | 0 |
| 13 | `BrainModule-NB` | EEG Supervised DL | 4/4 | 27.50 | 25.78% | 25.42% | 0 | 0 |
| 14 | `FBCNet-NB` | EEG Supervised DL | 4/4 | 29.50 | 24.90% | 24.77% | 0 | 0 |
| 15 | `TemplateCCA-BP640` | EEG Classical | 4/4 | 30.00 | 24.91% | 24.84% | 0 | 0 |

#### Sleep Staging (1 problems; 1 common; 51 classifiers &ge;1/1)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 1/1 | 1.00 | 66.58% | 60.75% | 1 | 1 |
| 2 | `InceptionTime` | General TSML | 1/1 | 2.00 | 65.26% | 58.49% | 0 | 1 |
| 3 | `CoSpectraLR-NB` | EEG Classical | 1/1 | 3.00 | 65.00% | 62.00% | 0 | 1 |
| 4 | `RDST` | General TSML | 1/1 | 4.00 | 64.61% | 56.37% | 0 | 1 |
| 5 | `DrCIF` | General TSML | 1/1 | 5.00 | 63.95% | 56.36% | 0 | 1 |
| 6 | `LaBraM-FT` | EEG Foundation | 1/1 | 6.00 | 63.42% | 60.14% | 0 | 0 |
| 7 | `MRHydra` | General TSML | 1/1 | 7.00 | 63.16% | 56.88% | 0 | 0 |
| 8 | `DE-LR` | EEG Classical | 1/1 | 8.00 | 63.03% | 56.47% | 0 | 0 |
| 9 | `AUG-TANG-SVM-MOABB` | EEG Classical | 1/1 | 9.00 | 62.76% | 55.84% | 0 | 0 |
| 10 | `Arsenal` | General TSML | 1/1 | 10.00 | 62.11% | 54.63% | 0 | 0 |
| 11 | `DE-SVM` | EEG Classical | 1/1 | 11.50 | 61.45% | 55.00% | 0 | 0 |
| 12 | `QUANT` | General TSML | 1/1 | 11.50 | 61.45% | 54.93% | 0 | 0 |
| 13 | `STC` | General TSML | 1/1 | 13.00 | 60.13% | 50.54% | 0 | 0 |
| 14 | `LITETime-MV` | General TSML | 1/1 | 14.00 | 59.34% | 51.26% | 0 | 0 |
| 15 | `Catch22` | General TSML | 1/1 | 15.00 | 58.16% | 50.29% | 0 | 0 |
<!-- LEADERBOARD_BY_TYPE:END -->
