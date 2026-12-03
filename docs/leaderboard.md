# Leaderboards

`python -m neuroverse.experiments.tables` builds the [benchmark home](../results/neuroverse/index.html)
and the three interactive tools in `results/neuroverse/`. It also updates the summary tables in
`README.md` and this document.

## Interactive Dashboard Pages

| Page | Purpose | Scope |
|---|---|---|
| [Leaderboard](../results/neuroverse/leaderboard.html) | One table for the selected problem group and classifier pool. Ranking options, coverage filters and statistical diagrams are available on demand. | 16 headline, 86 distinct, or 119 configurations across 90 core and 115 extended scalp EEG problems |
| [`results/neuroverse/matrix.html`](../results/neuroverse/matrix.html) | Interactive problem-by-classifier score heatmap grouped under paradigm banners, with pool switcher (`16` / `86` / `119`), metric selector, multi-metric hover tooltips, and CSV/JSON export | 90 Core (115 Extended) problems &times; 16 / 86 / 119 classifiers |
| [`results/neuroverse/datasets.html`](../results/neuroverse/datasets.html) | Per-problem explorer comparing the `Default` floor, median, best score, winning paradigm, gain over floor, and spread | 90 Core (`30 MI + 30 Clinical + 30 Cognitive`) &amp; 115 Extended scalp EEG problems |
| [`results/neuroverse_paper_2026/leaderboard.html`](../results/neuroverse_paper_2026/leaderboard.html) | Archived Rushbrooke et al. (2026) DMLR paper leaderboard | 20 estimators across 30 archive problems |

## Benchmark Scope & Three-Tier Classifier Hierarchy

The primary benchmark scope is **`Core 90`** (`neuroverse_study` / `neuroverse_90`, listed in `eeg.txt`): a symmetric **`30 / 30 / 30`** design comprising **30 Motor Imagery**, **30 Clinical**, and **30 Cognitive** scalp-EEG classification problems. The remaining **24** non-MI BCI tasks (`6` Motor Execution, `8` ERP/P300, `6` VEP/SSVEP, and `4` Speech BCI) plus `1` Sleep staging task (`HaaglandenSleepStages`) remain available in the extended **115-problem** tabs (`All Scalp EEG`, `BCI`, `ME`, `ERP`, `VEP`, `Speech`, `Sleep`, listed in `eeg_114.txt`).

The result CSVs contain **119 classifier configurations** organised into three explicit pools (see [`docs/primary-16-classifiers.md`](primary-16-classifiers.md)):

1. **Headline Leaderboard (`HEADLINE_ESTIMATORS`, 16 primary-study classifiers, primary default)**:
   - **General TSML (`4`)**: `HC2`, `Arsenal`, `STC`, `MRHydra`
   - **EEG Classical (`4`)**: `CoSpectraLR-NB`, `XdawnTSLR-NB`, `TSLR-NB`, `DE-LR`
   - **EEG Supervised DL (`4`)**: `EEGNeX-NB`, `TMSANet-NB`, `TCFormer-NB`, `GCNsNet-NB`
   - **EEG Foundation (`4`, end-to-end fine-tuned)**: `LaBraM-FT`, `CBraMod-FT`, `REVE-FT`, `LUNA-FT`
2. **Expanded Distinct Classifiers (`CANONICAL_ESTIMATORS`, 86 classifiers)**:
   - One canonical representative per underlying algorithm across all five paradigms (15 General TSML, 27 EEG Classical, 34 EEG Supervised DL, 6 EEG Foundation, and 4 Tabular), avoiding clone bias in Friedman/Wilcoxon rank tests.
3. **All Configurations (`BAKEOFF_ESTIMATORS`, 119 configurations)**:
   - Adds **33 preprocessing, probe, tree-count, and random-weight ablation controls** (`VARIANT_ESTIMATORS`, such as `-BP140`/`-BP830` band-pass variants, `HC2-500-pc`, `DrCIF-200`, frozen linear probes `CBraMod`/`LaBraM`, the `CBraMod-FT-enc` head-placement check, and `*-random` architectural controls).

Because extended cluster experiments include computationally intensive hybrids (`HC2`, `FreshPRINCE`) as well as structurally restricted EEG methods (such as `TRCSP-LDA-MOABB` on binary tasks and `LaBraM-FT` on standard 10-20 channel labels), requiring 100% completion across all problems would exclude key methods while newly assimilated datasets finish running.

The [paper results](../results/neuroverse/paper-core90.csv) use all 90 problems
and rank the 16 headline classifiers with the training-majority baseline.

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

#### Core 90 (30/30/30) - Headline Pool (90 problems; 90 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | Hybrid | 90/90 | 5.38 | 54.95% | 52.55% | 0.6604 | 0.897 | 12 | 58 |
| 2 | `Arsenal` | ConvolutionBased | 90/90 | 5.79 | 54.69% | 51.30% | 0.6443 | 4.321 | 5 | 48 |
| 3 | `REVE-FT` | DeepLearning | 90/90 | 6.18 | 52.83% | 52.32% | 0.6470 | 1.124 | 20 | 49 |
| 4 | `STC` | ShapeletBased | 90/90 | 6.81 | 53.63% | 50.09% | 0.6374 | 0.934 | 8 | 36 |
| 5 | `EEGNeX-NB` | DeepLearning | 90/90 | 7.95 | 50.60% | 50.78% | 0.6332 | 0.933 | 10 | 30 |
| 6 | `MRHydra` | ConvolutionBased | 90/90 | 8.11 | 52.14% | 49.69% | 0.5821 | 17.249 | 8 | 29 |
| 7 | `LaBraM-FT` | DeepLearning | 90/90 | 8.20 | 50.41% | 50.64% | 0.6355 | 1.076 | 4 | 29 |
| 8 | `CoSpectraLR-NB` | FeatureBased | 90/90 | 8.81 | 50.37% | 48.45% | 0.5949 | 2.205 | 4 | 24 |
| 9 | `LUNA-FT` | DeepLearning | 90/90 | 9.28 | 48.08% | 48.23% | 0.6116 | 0.982 | 1 | 23 |
| 10 | `TCFormer-NB` | DeepLearning | 90/90 | 9.40 | 48.41% | 48.58% | 0.6133 | 0.939 | 2 | 23 |
| 11 | `TSLR-NB` | FeatureBased | 90/90 | 9.41 | 49.41% | 47.85% | 0.6025 | 1.254 | 6 | 21 |
| 12 | `DE-LR` | FeatureBased | 90/90 | 9.42 | 50.04% | 47.73% | 0.6035 | 1.584 | 7 | 20 |
| 13 | `XdawnTSLR-NB` | FeatureBased | 90/90 | 9.56 | 48.83% | 48.27% | 0.6011 | 1.007 | 3 | 15 |
| 14 | `TMSANet-NB` | DeepLearning | 90/90 | 9.88 | 47.68% | 48.55% | 0.6141 | 0.985 | 2 | 12 |
| 15 | `CBraMod-FT` | DeepLearning | 90/90 | 10.18 | 47.29% | 47.37% | 0.5931 | 1.004 | 1 | 14 |
| 16 | `GCNsNet-NB` | DeepLearning | 90/90 | 11.65 | 44.14% | 44.39% | 0.5575 | 1.034 | 2 | 13 |

#### Motor Imagery - Headline Pool (30 problems; 30 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `REVE-FT` | DeepLearning | 30/30 | 3.48 | 57.70% | 57.49% | 0.7096 | 1.006 | 13 | 24 |
| 2 | `HC2` | Hybrid | 30/30 | 4.73 | 56.72% | 54.67% | 0.7065 | 0.894 | 2 | 22 |
| 3 | `Arsenal` | ConvolutionBased | 30/30 | 5.85 | 55.67% | 53.60% | 0.6860 | 3.823 | 0 | 16 |
| 4 | `EEGNeX-NB` | DeepLearning | 30/30 | 7.12 | 52.73% | 51.87% | 0.6552 | 0.936 | 4 | 12 |
| 5 | `STC` | ShapeletBased | 30/30 | 7.73 | 54.12% | 51.41% | 0.6673 | 0.918 | 2 | 8 |
| 6 | `LaBraM-FT` | DeepLearning | 30/30 | 8.00 | 51.82% | 51.80% | 0.6519 | 1.030 | 2 | 9 |
| 7 | `MRHydra` | ConvolutionBased | 30/30 | 8.35 | 53.01% | 51.30% | 0.6076 | 16.937 | 2 | 8 |
| 8 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 8.95 | 50.43% | 49.52% | 0.6231 | 2.552 | 2 | 6 |
| 9 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.08 | 50.42% | 50.16% | 0.6404 | 1.026 | 2 | 6 |
| 10 | `TMSANet-NB` | DeepLearning | 30/30 | 9.25 | 50.14% | 50.44% | 0.6387 | 0.981 | 0 | 3 |
| 11 | `TCFormer-NB` | DeepLearning | 30/30 | 9.32 | 49.68% | 49.43% | 0.6220 | 0.947 | 0 | 9 |
| 12 | `LUNA-FT` | DeepLearning | 30/30 | 9.40 | 49.41% | 48.70% | 0.6167 | 0.954 | 0 | 8 |
| 13 | `DE-LR` | FeatureBased | 30/30 | 10.05 | 50.04% | 48.37% | 0.6288 | 1.296 | 1 | 6 |
| 14 | `TSLR-NB` | FeatureBased | 30/30 | 10.42 | 47.55% | 47.02% | 0.6016 | 1.239 | 1 | 5 |
| 15 | `CBraMod-FT` | DeepLearning | 30/30 | 11.15 | 46.35% | 47.34% | 0.6010 | 0.986 | 0 | 3 |
| 16 | `GCNsNet-NB` | DeepLearning | 30/30 | 13.12 | 42.91% | 43.69% | 0.5444 | 1.050 | 0 | 1 |

#### Clinical - Headline Pool (30 problems; 30 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `Arsenal` | ConvolutionBased | 30/30 | 6.42 | 59.99% | 54.67% | 0.6044 | 5.207 | 3 | 15 |
| 2 | `STC` | ShapeletBased | 30/30 | 6.57 | 60.20% | 55.25% | 0.6147 | 0.802 | 4 | 13 |
| 3 | `TSLR-NB` | FeatureBased | 30/30 | 7.00 | 59.91% | 56.84% | 0.6302 | 1.113 | 5 | 12 |
| 4 | `MRHydra` | ConvolutionBased | 30/30 | 7.17 | 58.83% | 54.93% | 0.5695 | 14.838 | 5 | 15 |
| 5 | `HC2` | Hybrid | 30/30 | 7.42 | 58.77% | 55.77% | 0.6121 | 0.749 | 1 | 13 |
| 6 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 7.75 | 57.51% | 53.80% | 0.5777 | 2.168 | 0 | 9 |
| 7 | `LaBraM-FT` | DeepLearning | 30/30 | 8.58 | 55.15% | 55.32% | 0.6206 | 0.940 | 2 | 8 |
| 8 | `DE-LR` | FeatureBased | 30/30 | 8.78 | 57.18% | 54.39% | 0.5983 | 1.974 | 2 | 6 |
| 9 | `EEGNeX-NB` | DeepLearning | 30/30 | 8.78 | 56.04% | 57.13% | 0.6265 | 0.747 | 2 | 7 |
| 10 | `LUNA-FT` | DeepLearning | 30/30 | 9.15 | 52.22% | 53.17% | 0.6087 | 0.864 | 0 | 9 |
| 11 | `TCFormer-NB` | DeepLearning | 30/30 | 9.27 | 53.62% | 54.68% | 0.6176 | 0.742 | 1 | 10 |
| 12 | `CBraMod-FT` | DeepLearning | 30/30 | 9.35 | 52.94% | 52.25% | 0.5681 | 0.875 | 1 | 7 |
| 13 | `REVE-FT` | DeepLearning | 30/30 | 9.72 | 53.63% | 52.65% | 0.5827 | 1.062 | 2 | 9 |
| 14 | `GCNsNet-NB` | DeepLearning | 30/30 | 9.87 | 50.22% | 51.04% | 0.5731 | 0.849 | 2 | 8 |
| 15 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.92 | 55.06% | 54.05% | 0.5803 | 0.800 | 0 | 4 |
| 16 | `TMSANet-NB` | DeepLearning | 30/30 | 10.27 | 50.99% | 52.86% | 0.5947 | 0.825 | 1 | 5 |

#### Cognitive - Headline Pool (30 problems; 30 shared completed)

| # | Classifier | Family | Coverage | Mean Rank | Accuracy | Balanced Acc | AUROC | Log Loss &darr; | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | Hybrid | 30/30 | 3.98 | 49.35% | 47.22% | 0.6625 | 1.050 | 9 | 23 |
| 2 | `Arsenal` | ConvolutionBased | 30/30 | 5.10 | 48.39% | 45.65% | 0.6426 | 3.934 | 2 | 17 |
| 3 | `REVE-FT` | DeepLearning | 30/30 | 5.33 | 47.16% | 46.83% | 0.6487 | 1.303 | 5 | 16 |
| 4 | `STC` | ShapeletBased | 30/30 | 6.13 | 46.57% | 43.61% | 0.6302 | 1.083 | 2 | 15 |
| 5 | `EEGNeX-NB` | DeepLearning | 30/30 | 7.95 | 43.02% | 43.34% | 0.6178 | 1.115 | 4 | 11 |
| 6 | `LaBraM-FT` | DeepLearning | 30/30 | 8.02 | 44.25% | 44.82% | 0.6341 | 1.259 | 0 | 12 |
| 7 | `MRHydra` | ConvolutionBased | 30/30 | 8.80 | 44.59% | 42.83% | 0.5691 | 19.973 | 1 | 6 |
| 8 | `LUNA-FT` | DeepLearning | 30/30 | 9.30 | 42.60% | 42.83% | 0.6093 | 1.126 | 1 | 6 |
| 9 | `DE-LR` | FeatureBased | 30/30 | 9.42 | 42.90% | 40.41% | 0.5834 | 1.482 | 4 | 8 |
| 10 | `TCFormer-NB` | DeepLearning | 30/30 | 9.62 | 41.94% | 41.61% | 0.6004 | 1.129 | 1 | 4 |
| 11 | `XdawnTSLR-NB` | FeatureBased | 30/30 | 9.68 | 41.00% | 40.60% | 0.5827 | 1.193 | 1 | 5 |
| 12 | `CoSpectraLR-NB` | FeatureBased | 30/30 | 9.72 | 43.16% | 42.02% | 0.5837 | 1.895 | 2 | 9 |
| 13 | `CBraMod-FT` | DeepLearning | 30/30 | 10.05 | 42.59% | 42.52% | 0.6103 | 1.153 | 0 | 4 |
| 14 | `TMSANet-NB` | DeepLearning | 30/30 | 10.13 | 41.92% | 42.37% | 0.6089 | 1.148 | 1 | 4 |
| 15 | `TSLR-NB` | FeatureBased | 30/30 | 10.80 | 40.77% | 39.70% | 0.5757 | 1.409 | 0 | 4 |
| 16 | `GCNsNet-NB` | DeepLearning | 30/30 | 11.97 | 39.30% | 38.43% | 0.5551 | 1.202 | 0 | 4 |

*See [`docs/cognitive-30-results.md`](cognitive-30-results.md) for the multi-metric rank comparison and the full `30 x 16` per-problem accuracy matrix.*

### Expanded 86-Classifier Leaderboards (Top 15 per Scope)

#### Core 90 (30/30/30) (90 problems; 51 common; 70 classifiers &ge;72/90)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 90/90 | 15.09 | 56.11% | 53.53% | 4 | 20 |
| 2 | `Arsenal` | General TSML | 90/90 | 17.28 | 55.73% | 52.46% | 1 | 14 |
| 3 | `REVE-FT` | EEG Foundation | 90/90 | 18.76 | 55.35% | 54.06% | 10 | 17 |
| 4 | `DrCIF` | General TSML | 90/90 | 20.30 | 54.08% | 50.28% | 2 | 10 |
| 5 | `STC` | General TSML | 90/90 | 21.74 | 54.05% | 50.74% | 1 | 8 |
| 6 | `QUANT` | General TSML | 90/90 | 23.20 | 53.76% | 49.99% | 1 | 7 |
| 7 | `RDST` | General TSML | 90/90 | 24.08 | 53.18% | 49.84% | 2 | 6 |
| 8 | `MRHydra` | General TSML | 90/90 | 25.38 | 52.92% | 50.33% | 3 | 5 |
| 9 | `EEGNeX-NB` | EEG Supervised DL | 90/90 | 26.88 | 51.48% | 51.87% | 5 | 9 |
| 10 | `RotationForest` | Tabular | 80/90 | 27.48 | 51.43% | 47.87% | 4 | 6 |
| 11 | `EEGInceptionMI-NB` | EEG Supervised DL | 90/90 | 27.57 | 51.76% | 50.90% | 1 | 4 |
| 12 | `TSSVM-MOABB` | EEG Classical | 90/90 | 28.01 | 52.48% | 48.81% | 1 | 3 |
| 13 | `LaBraM-FT` | EEG Foundation | 90/90 | 28.52 | 51.68% | 51.09% | 0 | 7 |
| 14 | `TSception-NB` | EEG Supervised DL | 90/90 | 28.90 | 50.97% | 50.60% | 1 | 3 |
| 15 | `DE-LR` | EEG Classical | 90/90 | 29.43 | 51.22% | 48.81% | 0 | 6 |
| 16 | `DLCSP-shLDA-MOABB` | EEG Classical | 90/90 | 30.08 | 51.77% | 47.72% | 1 | 2 |
| 17 | `DE-SVM` | EEG Classical | 90/90 | 30.30 | 51.11% | 47.59% | 1 | 5 |
| 18 | `XdawnCov-TS-SVM-MOABB` | EEG Classical | 88/90 | 30.59 | 50.33% | 47.25% | 0 | 3 |
| 19 | `TSLR-MOABB` | EEG Classical | 90/90 | 30.97 | 51.33% | 48.91% | 1 | 3 |
| 20 | `CoSpectraLR-NB` | EEG Classical | 90/90 | 31.44 | 50.93% | 49.34% | 1 | 5 |
| 21 | `CSP-LDA-MOABB` | EEG Classical | 90/90 | 31.65 | 51.41% | 47.51% | 1 | 4 |
| 22 | `XdawnTSLR-NB` | EEG Classical | 90/90 | 31.80 | 49.53% | 48.72% | 0 | 5 |
| 23 | `TMSANet-NB` | EEG Supervised DL | 90/90 | 31.86 | 50.29% | 50.47% | 0 | 3 |
| 24 | `TSEN-MOABB` | EEG Classical | 90/90 | 31.88 | 51.15% | 48.82% | 1 | 3 |
| 25 | `CSP-SVM-MOABB` | EEG Classical | 90/90 | 31.91 | 52.17% | 48.59% | 2 | 5 |
| 26 | `TSLR-NB` | EEG Classical | 90/90 | 32.25 | 50.10% | 48.07% | 0 | 2 |
| 27 | `EEGSimpleConv-NB` | EEG Supervised DL | 89/90 | 32.38 | 50.56% | 49.14% | 1 | 2 |
| 28 | `LUNA-FT` | EEG Foundation | 90/90 | 32.38 | 49.47% | 49.01% | 0 | 5 |
| 29 | `BrainModule-NB` | EEG Supervised DL | 90/90 | 32.91 | 50.09% | 49.18% | 0 | 5 |
| 30 | `SPARCNet-NB` | EEG Supervised DL | 90/90 | 33.08 | 49.24% | 48.83% | 0 | 1 |
| 31 | `EEGConformer-NB` | EEG Supervised DL | 87/90 | 33.28 | 49.56% | 49.81% | 1 | 2 |
| 32 | `Catch22` | General TSML | 88/90 | 34.12 | 49.49% | 45.45% | 0 | 4 |
| 33 | `TCFormer-NB` | EEG Supervised DL | 90/90 | 34.16 | 49.81% | 49.03% | 1 | 3 |
| 34 | `FBCSP-SVM-MOABB` | EEG Classical | 90/90 | 34.17 | 50.35% | 46.83% | 0 | 5 |
| 35 | `Deep4Net-NB` | EEG Supervised DL | 88/90 | 34.66 | 48.74% | 48.73% | 0 | 5 |
| 36 | `FgMDM-MOABB` | EEG Classical | 90/90 | 34.89 | 49.41% | 47.48% | 0 | 2 |
| 37 | `CTNet-NB` | EEG Supervised DL | 88/90 | 35.21 | 49.58% | 49.06% | 0 | 0 |
| 38 | `TRACE` | EEG Classical | 81/90 | 35.32 | 49.32% | 47.33% | 0 | 1 |
| 39 | `ShallowFBCSPNet-NB` | EEG Supervised DL | 88/90 | 35.86 | 48.13% | 47.51% | 0 | 1 |
| 40 | `CBraMod-FT` | EEG Foundation | 90/90 | 36.70 | 48.50% | 48.20% | 1 | 2 |
| 41 | `LogVar-SVM-MOABB` | EEG Classical | 89/90 | 37.37 | 48.48% | 45.03% | 0 | 0 |
| 42 | `LogVar-LDA-MOABB` | EEG Classical | 90/90 | 37.77 | 48.07% | 45.45% | 0 | 0 |
| 43 | `EEGNet-NB` | EEG Supervised DL | 87/90 | 37.92 | 47.76% | 48.25% | 0 | 0 |
| 44 | `EEGInceptionERP-NB` | EEG Supervised DL | 90/90 | 38.48 | 47.53% | 48.17% | 0 | 2 |
| 45 | `LITETime-MV` | General TSML | 76/90 | 38.97 | 48.26% | 46.24% | 1 | 3 |
| 46 | `CNN` | General TSML | 83/90 | 39.48 | 47.55% | 44.47% | 0 | 2 |
| 47 | `EEGPT-FT` | EEG Foundation | 90/90 | 39.59 | 47.00% | 45.98% | 1 | 4 |
| 48 | `MDM-MOABB` | EEG Classical | 90/90 | 40.00 | 48.53% | 47.02% | 1 | 3 |
| 49 | `SVM` | Tabular | 86/90 | 40.58 | 46.51% | 42.63% | 0 | 2 |
| 50 | `ERPCov-MDM-MOABB` | EEG Classical | 90/90 | 40.64 | 48.24% | 47.01% | 0 | 3 |
| 51 | `InceptionTime` | General TSML | 90/90 | 40.67 | 47.11% | 45.58% | 2 | 4 |
| 52 | `ATCNet-NB` | EEG Supervised DL | 90/90 | 41.50 | 47.75% | 47.33% | 0 | 0 |
| 53 | `BIOT-FT` | EEG Foundation | 90/90 | 41.69 | 47.43% | 46.80% | 1 | 3 |
| 54 | `AttentionBaseNet-NB` | EEG Supervised DL | 90/90 | 41.71 | 47.20% | 47.25% | 0 | 0 |
| 55 | `RandomForest` | Tabular | 86/90 | 41.91 | 46.49% | 42.92% | 0 | 1 |
| 56 | `XdawnCov-MDM-MOABB` | EEG Classical | 89/90 | 42.11 | 47.80% | 46.76% | 2 | 2 |
| 57 | `MSCFormer-NB` | EEG Supervised DL | 90/90 | 42.94 | 45.86% | 46.41% | 0 | 0 |
| 58 | `LogisticRegression` | Tabular | 86/90 | 43.06 | 45.54% | 44.42% | 1 | 1 |
| 59 | `EEGITNet-NB` | EEG Supervised DL | 90/90 | 43.41 | 45.07% | 46.65% | 0 | 3 |
| 60 | `RiemannianKNN-OAS-BP140` | EEG Classical | 90/90 | 43.74 | 46.34% | 45.15% | 1 | 2 |
| 61 | `BDTCN-NB` | EEG Supervised DL | 90/90 | 43.78 | 45.26% | 45.13% | 0 | 2 |
| 62 | `GCNsNet-NB` | EEG Supervised DL | 90/90 | 44.76 | 45.88% | 45.45% | 0 | 0 |
| 63 | `MSVTNet-NB` | EEG Supervised DL | 90/90 | 45.77 | 45.55% | 46.13% | 0 | 0 |
| 64 | `xDAWN-LDA-MOABB` | EEG Classical | 90/90 | 47.75 | 44.17% | 42.28% | 0 | 1 |
| 65 | `EEGMiner-NB` | EEG Supervised DL | 90/90 | 47.90 | 44.17% | 44.48% | 0 | 0 |
| 66 | `EEGTCNet-NB` | EEG Supervised DL | 77/90 | 49.15 | 43.91% | 43.70% | 0 | 0 |
| 67 | `TRCA-BP640` | EEG Classical | 90/90 | 49.87 | 42.24% | 42.40% | 0 | 0 |
| 68 | `SyncNet-NB` | EEG Supervised DL | 90/90 | 50.42 | 43.21% | 42.37% | 0 | 0 |
| 69 | `FBTRCA` | EEG Classical | 90/90 | 51.98 | 42.17% | 42.28% | 2 | 2 |
| 70 | `TemplateCCA-BP640` | EEG Classical | 90/90 | 53.58 | 41.56% | 42.11% | 0 | 1 |

#### Motor Imagery (30 problems; 21 common; 82 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `REVE-FT` | EEG Foundation | 30/30 | 14.55 | 62.06% | 62.06% | 7 | 11 |
| 2 | `HC2` | General TSML | 30/30 | 15.17 | 60.73% | 59.57% | 0 | 7 |
| 3 | `DrCIF` | General TSML | 30/30 | 19.12 | 59.96% | 57.57% | 1 | 6 |
| 4 | `Arsenal` | General TSML | 30/30 | 19.17 | 59.57% | 58.37% | 0 | 4 |
| 5 | `QUANT` | General TSML | 30/30 | 24.88 | 58.80% | 56.52% | 0 | 2 |
| 6 | `STC` | General TSML | 30/30 | 24.88 | 58.39% | 56.31% | 0 | 2 |
| 7 | `RDST` | General TSML | 30/30 | 25.14 | 57.61% | 55.71% | 2 | 3 |
| 8 | `MRHydra` | General TSML | 30/30 | 26.45 | 57.04% | 56.02% | 1 | 2 |
| 9 | `RotationForest` | Tabular | 26/30 | 27.12 | 57.34% | 55.10% | 2 | 3 |
| 10 | `EEGNeX-NB` | EEG Supervised DL | 30/30 | 27.90 | 56.70% | 56.40% | 2 | 5 |
| 11 | `TSLR-MOABB` | EEG Classical | 30/30 | 28.52 | 56.29% | 55.19% | 0 | 1 |
| 12 | `TSEN-MOABB` | EEG Classical | 30/30 | 29.50 | 56.22% | 55.04% | 0 | 2 |
| 13 | `LaBraM-FT` | EEG Foundation | 30/30 | 29.93 | 56.54% | 56.19% | 0 | 2 |
| 14 | `AUG-TANG-SVM-MOABB` | EEG Classical | 25/30 | 30.29 | 56.80% | 54.71% | 2 | 5 |
| 15 | `TSSVM-MOABB` | EEG Classical | 30/30 | 30.57 | 56.15% | 53.92% | 1 | 2 |

#### Clinical (30 problems; 12 common; 70 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `Arsenal` | General TSML | 30/30 | 20.29 | 61.67% | 56.47% | 0 | 3 |
| 2 | `EEGInceptionMI-NB` | EEG Supervised DL | 30/30 | 21.58 | 61.32% | 56.94% | 0 | 1 |
| 3 | `HC2` | General TSML | 30/30 | 21.88 | 59.94% | 56.49% | 0 | 2 |
| 4 | `DE-SVM` | EEG Classical | 30/30 | 24.46 | 60.04% | 56.17% | 0 | 4 |
| 5 | `AUG-TANG-SVM-MOABB` | EEG Classical | 24/30 | 24.96 | 59.75% | 53.90% | 1 | 3 |
| 6 | `TSSVM-MOABB` | EEG Classical | 30/30 | 25.12 | 58.67% | 53.12% | 0 | 1 |
| 7 | `CTNet-NB` | EEG Supervised DL | 30/30 | 25.17 | 58.91% | 57.30% | 0 | 0 |
| 8 | `MRHydra` | General TSML | 30/30 | 25.25 | 59.38% | 54.97% | 1 | 2 |
| 9 | `TSLR-NB` | EEG Classical | 30/30 | 26.12 | 59.86% | 55.83% | 0 | 0 |
| 10 | `STC` | General TSML | 30/30 | 26.79 | 59.89% | 56.18% | 1 | 2 |
| 11 | `QUANT` | General TSML | 30/30 | 28.75 | 57.58% | 52.74% | 0 | 2 |
| 12 | `ATCNet-NB` | EEG Supervised DL | 30/30 | 29.21 | 59.94% | 59.18% | 0 | 0 |
| 13 | `MSVTNet-NB` | EEG Supervised DL | 30/30 | 29.46 | 58.20% | 60.10% | 0 | 0 |
| 14 | `TSception-NB` | EEG Supervised DL | 30/30 | 29.50 | 57.74% | 56.00% | 1 | 1 |
| 15 | `Catch22` | General TSML | 29/30 | 29.58 | 58.01% | 52.76% | 0 | 0 |

#### Cognitive (30 problems; 14 common; 78 classifiers &ge;24/30)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `REVE-FT` | EEG Foundation | 30/30 | 13.96 | 50.76% | 49.82% | 1 | 3 |
| 2 | `DrCIF` | General TSML | 30/30 | 16.75 | 50.68% | 45.58% | 0 | 2 |
| 3 | `HC2` | General TSML | 30/30 | 17.39 | 51.13% | 47.91% | 3 | 5 |
| 4 | `FreshPRINCE` | General TSML | 27/30 | 19.86 | 49.81% | 45.42% | 0 | 2 |
| 5 | `Arsenal` | General TSML | 30/30 | 20.54 | 50.32% | 46.21% | 0 | 4 |
| 6 | `STC` | General TSML | 30/30 | 21.07 | 49.26% | 45.10% | 0 | 3 |
| 7 | `QUANT` | General TSML | 30/30 | 21.64 | 49.86% | 45.05% | 1 | 2 |
| 8 | `RotationForest` | Tabular | 29/30 | 21.75 | 48.88% | 43.80% | 1 | 2 |
| 9 | `RDST` | General TSML | 30/30 | 22.75 | 49.42% | 45.78% | 0 | 1 |
| 10 | `LaBraM-FT` | EEG Foundation | 30/30 | 24.82 | 48.19% | 48.71% | 0 | 3 |
| 11 | `DE-LR` | EEG Classical | 30/30 | 27.25 | 49.13% | 44.95% | 0 | 3 |
| 12 | `TSception-NB` | EEG Supervised DL | 30/30 | 27.71 | 45.85% | 46.44% | 0 | 0 |
| 13 | `EEGNeX-NB` | EEG Supervised DL | 30/30 | 28.00 | 45.86% | 46.62% | 2 | 3 |
| 14 | `TIDNet-NB` | EEG Supervised DL | 27/30 | 28.29 | 46.06% | 45.84% | 0 | 0 |
| 15 | `CBraMod-FT` | EEG Foundation | 30/30 | 28.39 | 47.41% | 46.62% | 0 | 1 |

#### All Scalp EEG (115 problems; 55 common; 73 classifiers &ge;92/114 evaluated)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 112/115 | 13.47 | 58.70% | 55.02% | 6 | 25 |
| 2 | `Arsenal` | General TSML | 114/115 | 15.51 | 58.04% | 53.73% | 2 | 20 |
| 3 | `DrCIF` | General TSML | 113/115 | 19.15 | 56.57% | 51.67% | 2 | 9 |
| 4 | `STC` | General TSML | 112/115 | 21.05 | 56.81% | 52.44% | 1 | 10 |
| 5 | `QUANT` | General TSML | 114/115 | 23.07 | 56.11% | 51.26% | 0 | 7 |
| 6 | `RDST` | General TSML | 113/115 | 24.33 | 55.67% | 51.29% | 2 | 7 |
| 7 | `MRHydra` | General TSML | 113/115 | 25.88 | 54.99% | 51.69% | 3 | 4 |
| 8 | `RotationForest` | Tabular | 100/115 | 25.98 | 54.84% | 49.98% | 3 | 6 |
| 9 | `EEGNeX-NB` | EEG Supervised DL | 113/115 | 27.96 | 52.78% | 53.81% | 6 | 11 |
| 10 | `TSSVM-MOABB` | EEG Classical | 113/115 | 28.04 | 54.23% | 49.38% | 2 | 3 |
| 11 | `EEGInceptionMI-NB` | EEG Supervised DL | 113/115 | 28.38 | 54.46% | 53.91% | 1 | 5 |
| 12 | `DLCSP-shLDA-MOABB` | EEG Classical | 114/115 | 29.38 | 53.81% | 48.79% | 1 | 2 |
| 13 | `LaBraM-FT` | EEG Foundation | 104/115 | 29.71 | 55.25% | 55.04% | 0 | 8 |
| 14 | `TIDNet-NB` | EEG Supervised DL | 94/115 | 29.96 | 51.88% | 52.19% | 0 | 2 |
| 15 | `DE-LR` | EEG Classical | 114/115 | 30.23 | 53.24% | 49.43% | 0 | 6 |

#### BCI (All) (54 problems; 30 common; 74 classifiers &ge;43/53 evaluated)

| # | Classifier | Paradigm | Coverage | Mean Rank | Accuracy | Balanced Acc | Wins | Top-5 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `HC2` | General TSML | 51/54 | 12.15 | 57.82% | 56.93% | 2 | 13 |
| 2 | `Arsenal` | General TSML | 53/54 | 15.40 | 56.35% | 55.45% | 1 | 8 |
| 3 | `DrCIF` | General TSML | 52/54 | 16.98 | 56.35% | 54.57% | 1 | 6 |
| 4 | `STC` | General TSML | 51/54 | 19.58 | 56.14% | 54.61% | 0 | 4 |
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
| 15 | `TSLR-MOABB` | EEG Classical | 53/54 | 29.07 | 51.51% | 50.65% | 0 | 4 |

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
