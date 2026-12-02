# Classifiers

`neuroverse.classification` holds the 16 classifiers of the bake-off, configured as
in the experiments that produced the published results. Four sub-packages, one per
family:

| Sub-package | Classifiers | Code |
|---|---|---|
| `time_series` | HC2 (HIVE-COTE 2 without TDE), Arsenal, STC, MR-Hydra | aeon, plus `HIVECOTEV2NoTDE` (from tsml-eval) |
| `feature_based` | TS-LR, xDAWN-TS-LR, CoSpectra-LR, DE-LR | NeuralBench pipelines and differential entropy, from aeon-neuro |
| `deep_learning` | EEGNeX, TMSANet, TCFormer, GCNsNet | braindecode 2.0.0 models with NeuralBench's training recipe, from aeon-neuro |
| `foundation_models` | LaBraM, CBraMod, REVE, LUNA | fine-tuned end to end, from aeon-neuro |

Install the dependencies with `pip install neuroverse[classification,experiments]`.

## Use

```python
from neuroverse.classification import get_classifier

clf = get_classifier("TS-LR", "ImaginedAnkleRest")   # NeuralBenchTSLRClassifier(sfreq=250, ...)
clf = get_classifier("REVE", "FaceStimuli", weights_dir="~/hf_models")
```

`get_classifier(name, problem)` adds what each classifier needs from the problem:
the sampling rate, amplitude units and channel names (`eeg_info.csv`), and the
training subject IDs for the subject-wise early-stopping split
(`<data>/<problem>/<problem>_id_TRAIN.txt`). For LaBraM on problems longer than 16 s
(Alzheimers, DementiaPhotic, ImaginedHandMusicTempo) it returns the centred 16 s
crop used in the experiments. Names are the paper names or the results directory
names (`TSLR-NB`, `HC2-noTDE-500-pc`, ...).

Run one classifier with tsml-eval, writing results in the published format:

```bash
python -m neuroverse.experiments.reproduce run --classifiers TS-LR \
    --problems ImaginedAnkleRest --results-path ./results
```

## Provenance

The EEG classifier code is copied, with only imports changed, from the versions
that produced the results. Each module's header names its source file and that
file's sha256.

| Code | Source |
|---|---|
| `feature_based/_preprocessing.py`, `_tangent_space.py`, `_cospectra.py`, `deep_learning/_neuralbench.py` | aeon-neuro snapshot `aeon-neuro-fm-20261118` (`_neuralbench.py`, sha256 `bddbd5aa8b88f179`), identical up to line endings to aeon-neuro `2b13d5c` (branch `ajb/eeg-baselines`) |
| `deep_learning/_braindecode.py` | aeon-neuro `2b13d5c` |
| `feature_based/_differential_entropy.py` | aeon-neuro `2b13d5c` (transformer and classifier) |
| `foundation_models/_foundation.py` | aeon-neuro snapshot `aeon-neuro-fm-20261118` (`_foundation.py`, sha256 `f01e1e6ea5d7613e`); `LabramMiddleCropFineTuneClassifier` ported from tsml-eval |
| `time_series/_hivecote.py` | tsml-eval `hc2_no_tde.py` |

Package versions of the published runs (Iridis): aeon commit `a507e2b`
(branch `ajb/hc2-components-checkpoint`, reports 1.6.0), scikit-learn 1.8.0,
braindecode 2.0.0, pyRiemann 0.11, MNE 1.12.1, numpy 2.3.5, scipy 1.17.1.

Pretrained weights are not distributed. The revisions used:

| Model | Hugging Face repository | Revision |
|---|---|---|
| LaBraM | `braindecode/labram-pretrained` | `c644177b77f7` |
| CBraMod | `braindecode/cbramod-pretrained` | `20102c9bf86f` |
| REVE | `brain-bzh/reve-base` (with `reve_positions.json`) | `33841986f6cc` |
| LUNA | `PulpBio/LUNA` (`LUNA_base.bin`) | `999c1af0fd6f` |

## Differences from the published runs

- HC2: the published results were assembled from the component results files by
  tsml-eval's `build_hivecote_from_results`; `HC2` here fits the three components
  in memory with the same weighting (train accuracy to the power 4) and prior
  correction (0.5).
- STC on ImaginedHandMusicTempo was run with a 2,100-minute time contract; the
  default here has none.
- LaBraM on the three long problems was run under the separate name
  `LaBraM-FT-mid16`.

## Reproducibility checks

`python -m neuroverse.experiments.reproduce` builds each classifier and compares it
with the published results (see the module docstring). Results of the checks of
2 December 2026 are in `docs/classifier-reproducibility.md`.
