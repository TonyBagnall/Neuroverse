# Primary Study Classifiers (16-Classifier Headline Selection)

Agreed on 18 November 2026 for the primary **Core 90 (`30 Motor Imagery + 30 Clinical + 30 Cognitive`)** cross-subject EEG bake-off (`sections/tables/t_classifiers.tex` in the *Journal of Neural Engineering* manuscript; registered as `HEADLINE_ESTIMATORS` in [`neuroverse/estimators.py`](../neuroverse/estimators.py)).

Four representative classifiers are selected from each of the four main modelling paradigms (`4 x 4 = 16`). All four EEG foundation models are evaluated under end-to-end encoder + linear-head fine-tuning (`finetune_mean` recipe; `LaBraM-FT` uses middle-16 s cropping via `LaBraM-FT-mid16` on the three Core problems longer than `16 s`); randomly initialised foundation-model controls (`*-FT-random`) and frozen linear probes are retained separately in the 118-configuration `BAKEOFF_ESTIMATORS` pool.

## 1. General-Purpose Time Series Classification (`TSML`, `aeon`)

| Paper Display Name | Neuroverse ID | `tsml-eval` Directory | Reference | Short Description |
|---|---|---|---|---|
| HC2 (no TDE) | `HC2` | `Hybrid/HC2-noTDE-500-pc` | Middlehurst et al. (2021) | Hybrid ensemble of shapelet (`STC`), interval (`DrCIF-500`) and convolution (`Arsenal`) classifiers with class-prior correction (`beta = 0.5`), omitting `TDE`. |
| Arsenal | `Arsenal` | `ConvolutionBased/Arsenal` | Middlehurst et al. (2021); Dempster et al. (2020) | Ensemble of 25 smaller ROCKET random convolutional kernel classifiers producing probability estimates for CAWPE weighting. |
| STC | `STC` | `ShapeletBased/STC-aeon` | Bostrom & Bagnall (2017); Middlehurst et al. (2021) | Two-hour budgeted Randomised Shapelet Transform paired with a Rotation Forest classifier. |
| DrCIF | `DrCIF` | `IntervalBased/DrCIF-500` | Middlehurst et al. (2021) | Diverse Representation Canonical Interval Forest (`500` trees) over raw, first-difference and periodogram intervals using Catch22 + summary features. |

*(Note: fast non-probabilistic / quantile alternatives `MRHydra`, `RDST`, and `QUANT` remain evaluated across all 90 Core problems in the expanded 86-classifier table.)*

## 2. EEG Feature and Riemannian Pipelines (`EEG-Classical`, `aeon-neuro`)

| Paper Display Name | Neuroverse ID | `tsml-eval` Directory | Reference | Short Description |
|---|---|---|---|---|
| CoSpectraLR | `CoSpectraLR-NB` | `FeatureBased/CoSpectraLR-NB` | Banville et al. (2026, NeuralBench) | Co-spectral Welch features, log-transformed powers and cross-validated logistic regression. |
| XdawnTSLR | `XdawnTSLR-NB` | `FeatureBased/XdawnTSLR-NB` | Rivet et al. (2009); Barachant et al. (2013) | xDAWN spatial filtering, covariance tangent-space features and logistic regression. |
| TSLR | `TSLR-NB` | `FeatureBased/TSLR-NB` | Barachant et al. (2013); Congedo et al. (2017) | Trial OAS-shrinkage covariances mapped to a Riemannian tangent space, then cross-validated logistic regression. |
| DE-LR | `DE-LR` | `FeatureBased/DE-LR` | Duan et al. (2013) | Canonical sub-band differential entropy features with logistic regression. |

*Selection note on `TSLR`:* Both `TSLR-NB` (`NeuralBenchTSLRClassifier`: OAS shrinkage covariance + tangent space + `LogisticRegressionCV`) and `TSLR-MOABB` (`MOABBTSLRClassifier`) completed all 90 Core problems. Across the 90 Core problems, `TSLR-NB` achieved higher mean balanced accuracy (`48.42%` vs `48.30%`, `53` wins / `3` draws / `34` losses) and on all 113 evaluated scalp EEG problems won `67 / 4 / 42` (`46.68%` vs `46.47%`), while sharing the exact `LogisticRegressionCV` downstream protocol of `CoSpectraLR-NB` and `XdawnTSLR-NB`. `TSLR-NB` is therefore used as the primary `TSLR` representative, with `TSLR-MOABB` retained in the expanded 86-classifier table.

## 3. EEG Deep Learning Architectures (`EEG-DL`, `aeon-neuro` / Braindecode)

| Paper Display Name | Neuroverse ID | `tsml-eval` Directory | Reference | Short Description |
|---|---|---|---|---|
| EEGNeX | `EEGNeX-NB` | `DeepLearning/EEGNeX-NB` | Chen et al. (2024) | ConvNeXt-inspired dilated convolutional network with temporal and spatial filtering. |
| TMSA-Net | `TMSANet-NB` | `DeepLearning/TMSANet-NB` | Zhao et al. (2025) | Multiscale convolutional features with global and local attention. |
| TCFormer | `TCFormer-NB` | `DeepLearning/TCFormer-NB` | Altaheri et al. (2025) | Convolutional front end, Transformer encoder and temporal convolutional head. |
| GCNs-Net | `GCNsNet-NB` | `DeepLearning/GCNsNet-NB` | Hou et al. (2024) | Spectral graph convolutions on an electrode graph defined by signal correlations. |

## 4. EEG Foundation Models (`EEG-FM`, `aeon-neuro` / Braindecode, Fine-Tuned)

| Paper Display Name | Neuroverse ID | `tsml-eval` Directory | Reference | Short Description |
|---|---|---|---|---|
| LaBraM | `LaBraM-FT` | `DeepLearning/LaBraM-FT` | Jiang et al. (2024) | Transformer pretrained using masked prediction of discrete neural tokens (`<= 16 s`, 10-20 montage). |
| CBraMod | `CBraMod-FT` | `DeepLearning/CBraMod-FT` | Wang et al. (2025) | Criss-cross Transformer modelling spatial and temporal patch dependencies. |
| REVE | `REVE-FT` | `DeepLearning/REVE-FT` | El Ouahidi et al. (2025) | Masked EEG pretraining with 4D spatial `(x, y, z)` and temporal `(t)` Fourier positional encoding. |
| LUNA | `LUNA-FT` | `DeepLearning/LUNA-FT` | Doner et al. (2025) | Topology-agnostic learned cross-attention queries mapping arbitrary electrode layouts to a fixed latent space. |
