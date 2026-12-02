# Rebuild a Neuroverse problem from source

Three Core90 problems can be built from source.

The [EEG classification notebook](../examples/eeg_classification_pipeline.ipynb)
uses a bundled sample to run the load, fit and score steps offline and includes
an optional full RestingEyeState rebuild.

| Problems | Source and conversion |
| --- | --- |
| RestingEyeState | [Alpha Waves on Zenodo][Zenodo record] (CC BY 4.0), using the pinned MAT header and 19 participant recordings. [Conversion recipe] and [original download receipt]. |
| ArithmeticDifficulty, NBackDifficulty | OpenNeuro [ds007262 v1.1.0] and [ds007169 v1.0.5] (CC0). One BrainVision/BIDS loader handles both tasks. The event selection, epoch length and amplitude correction follow each problem's archived recipe. |

The same download and cache code checks the size and SHA-256 of every required
source file. For OpenNeuro, the hashes bind the downloaded files to the locked
release, including signal files served outside Git.

[Zenodo record]: https://doi.org/10.5281/zenodo.2605110
[conversion recipe]: ../tools/prepare_open_moabb.py
[original download receipt]: open-moabb-download-results.json
[ds007262 v1.1.0]: ds007262-cognitive-source-lock.json
[ds007169 v1.0.5]: ds007169-cognitive-source-lock.json

Run downloads on the desktop. Use a verified source cache with `--offline`
where network access is unavailable.

```sh
pip install ".[data-import]"
python -m neuroverse.loading list
python -m neuroverse.loading build RestingEyeState --cache-dir ./sources --output-dir ./problems
```

`build` writes the two `.ts` files and the corresponding `_id_TRAIN.txt` and
`_id_TEST.txt` files under `./problems/RestingEyeState`. It checks all four
files against the archive hashes and reports the filename and actual hash for
any mismatch. To check an existing export, run
`python -m neuroverse.loading verify RestingEyeState ./problems/RestingEyeState`.
For the desktop reference, use `D:/Data/EEG/<problem>` as the verification
directory. Building from source uses only the pinned source cache.

Use the aeon-style wrapper when you only need the train/test arrays and labels.

```python
from neuroverse.datasets import load_eeg_classification

trainx, trainy, testx, testy = load_eeg_classification(
    name="ArithmeticDifficulty", location="D:/Data/EEG"
)
```

The wrapper checks for both .ts files in the specified directory and in its
problem subdirectory. It reads each split with `aeon.datasets.load_classification`.
If a split is missing
and a source converter is available, it stages the verified source files
under `location/.sources` and saves the missing outputs. An empty location uses
`NEUROVERSE_DATA_PATH`, then `D:/Data/EEG` on Windows if present, and otherwise
`~/.cache/neuroverse`.

For an in-memory classification run, install the classifier dependencies with
`pip install ".[data-import,classification]"` and pass the loaded problem to the
factory.

```python
from neuroverse.classification import get_classifier
from neuroverse.loading import load_problem

problem = load_problem("RestingEyeState", cache_dir="./sources")
classifier = get_classifier("DE-LR", problem)
classifier.fit(problem.train.X, problem.train.y)
predictions = classifier.predict(problem.test.X)
```

Each split has float64 arrays in case, channel, time-point order, labels and
source subject IDs in case order. The problem also carries sampling rate,
numeric input units, ordered channel names, number of time points, source DOI
and the shared cohort key if one is recorded. Cohort keys document overlap.
Matching identities across overlapping studies still requires the recorded
source identifiers or an established crosswalk.

## Reproduction details

- RestingEyeState keeps the native MAT microvolt values and channel order. It
  uses ten event-ordered 5,120-point windows per participant at 512 Hz. It
  excludes participant 07 and uses the first 14 retained participants for
  training and the last five for testing.
- The two Hull problems keep the 19 EEG channels in native order at 250 Hz and
  split 18 QC-passed participants into 13 training and five test participants,
  in sorted source-ID order. ArithmeticDifficulty uses 1,500-point epochs
  at question onset. NBackDifficulty uses 375-point post-stimulus epochs and
  applies the archived `1e-6` correction to decoded values.
- The archive stores ten Core90 problems in volts. These are Alzheimers,
  DementiaPhotic, ImaginedFeetHands, ImaginedLeftRightHand, ImaginedOpenCloseFist,
  ImaginedRightHandFeet, ImaginedSitStand, ParkinsonsShortInterval, PostCovidRest
  and SongFamiliarity. The paper's blanket microvolt statement needs this
  qualification. Exact reproduction requires preserving the stored values.
- The archived ChildhoodSeizures input names are braindecode aliases for
  bipolar derivations. The alias `T8` corresponds to `F7-T7`. The published
  position-aware foundation-model runs used those aliases as positions.
  [Dataset provenance](dataset-provenance.md#childhoodseizures)

To run the source rebuild tests against a previously downloaded cache, set
`NEUROVERSE_SOURCE_CACHE` to the parent of `Rodrigues2017/`, `ds007262/`
or `ds007169/`, and run
`python -m pytest neuroverse/tests/test_loading.py`.
