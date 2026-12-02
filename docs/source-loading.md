# Rebuild a Neuroverse problem from source

The first supported problem is **RestingEyeState**, from the Alpha Waves dataset
by Cattan, Rodrigues and Congedo, released under CC BY 4.0. Its [Zenodo record],
[conversion recipe] and [original download receipt] identify the inputs.
The loader needs only the pinned `header.mat` and 19 participant recordings.
It verifies the size and SHA-256 of each file on download and on cache reuse.

[Zenodo record]: https://doi.org/10.5281/zenodo.2605110
[conversion recipe]: ../tools/prepare_open_moabb.py
[original download receipt]: open-moabb-download-results.json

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
- The archive stores ten Core90 problems in volts. These are Alzheimers,
  DementiaPhotic, ImaginedFeetHands, ImaginedLeftRightHand, ImaginedOpenCloseFist,
  ImaginedRightHandFeet, ImaginedSitStand, ParkinsonsShortInterval, PostCovidRest
  and SongFamiliarity. The paper's blanket microvolt statement needs this
  qualification. Exact reproduction requires preserving the stored values.
- The archived ChildhoodSeizures input names are braindecode aliases for
  bipolar derivations. The alias `T8` corresponds to `F7-T7`. The published
  position-aware foundation-model runs used those aliases as positions.
  [Dataset provenance](dataset-provenance.md#childhoodseizures)

To run the source rebuild test against a previously downloaded cache, set
`NEUROVERSE_SOURCE_CACHE` to the parent of `Rodrigues2017/` and run
`python -m pytest neuroverse/tests/test_loading.py`.
