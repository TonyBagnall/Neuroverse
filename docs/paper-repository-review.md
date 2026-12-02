# Neuroverse review against the JNE EEG bake-off manuscript

Reviewed the working LaTeX draft of *The great EEG classification bake off: a
review and experimental evaluation of recent algorithmic advances* on
2 December 2026. The manuscript checkout was at `4ea01ba` with local updates
to its motor imagery protocol table and scatter plot. The repository review
uses the file contents of the PR #3 merge, `177961c`. GitHub’s comparison showed
no file differences from the locally available source-loaders tip, `caff4f0`.
[Merged PR](https://github.com/TonyBagnall/Neuroverse/pull/3)

## Publication blockers

### The public leaderboard and results API use a different comparison

Manuscript sections 3 and 4, the configuration table, and the classifier factory
include MR-Hydra as one of the primary 16. The headline registry, README and
generated tables include DrCIF instead. DrCIF remains an HC2 component in the
paper. The pinned comparison should use one classifier manifest for the
factory, Python API, dashboard and manuscript tables. Keep expanded-leaderboard
selections separate. [Headline registry](../neuroverse/estimators.py) ·
[Classifier factory](../neuroverse/classification/_registry.py)

The checked-in Core90 snapshot has 89 of 90 scores for HC2 and STC and
84 for LUNA for each main metric. HC2 and STC are missing ImaginedHandMusicTempo.
MR-Hydra has all 90 scores in the expanded results. The paper compares 90 complete problems and
ranks 17 entries including the majority baseline. For example, the snapshot
gives LUNA mean balanced accuracy 0.4730 across 84 problems; the manuscript
reports 0.482 across 90. The paper-facing export needs 90 rows per displayed
method, the paper’s majority baseline, and a manifest identifying the run used
for each cell, including LaBraM's middle-16-second fallback. Derive the paper
tables from that frozen export and test the counts in CI.
[Results API](../neuroverse/results.py) · [Current score snapshot](../results/neuroverse/)

### Pin the data and analysis artefacts behind the manuscript

The introduction and results section promise code to construct the datasets
and reproduce the experiments, and say all results are available through
Neuroverse. The public Python source-building entry point covers three of the
90 problems. Historical conversion scripts and source locks cover additional
problems, with different entry points and cache requirements. I found no
documented public location for a frozen release of the 90 prepared splits,
their ordered subject sidecars, and the per-case predictions used by the paper.
The results API downloads snapshots from the moving `main` branch.
[Source loading](source-loading.md) · [Conversion provenance](dataset-provenance.md) ·
[Results download code](../neuroverse/results.py)

The manuscript cites generators in `tsml-eval/analysis` for its tables and
figures. I found those generators in the local analysis tree, where they were
untracked. The main table generator reads `D:/Results/EEG` and writes to an
absolute manuscript path. This also affects reproducibility of the MI protocol
comparisons, clinical windowing, cognitive time locking, timing, pretraining
and overlap controls, Riemannian re-centring, and HC2+REVE. Before publication,
pin the analysis code and input artefacts, publish paths and checksums in a
release manifest, and use that release in the manuscript's data availability
statement. The repository citation still prefers the 2026 archive paper.
[Citation metadata](../CITATION.cff) ·
[Reproduction entry point](../neuroverse/experiments/reproduce.py)

### Standardise how results are calculated

Manuscript section 4 specifies test-class-weighted one-vs-rest AUROC on
multiclass problems. The local tsml-eval result reader uses that definition.
Neuroverse's wide exporter computes macro one-vs-rest AUROC instead and clips
log-loss probabilities at `1e-15`. The paper generator uses tsml-eval's
log-loss calculation. On the same Arsenal predictions for TaskStress, the paper
calculation gives 6.763797 log loss and 0.712652 AUROC. The snapshot exporter
gives 6.518000 and 0.712639, matching the checked-in CSV at its stored
precision. Specify one metric implementation for the paper release and verify
it on multiclass imbalanced examples and probability rows containing zeros.
[Snapshot metrics](../neuroverse/experiments/ingest.py)

## Reproduction and documentation

- **Subject-aware validation can silently change.** The training ID reader
  returns `None` if its sidecar is missing. Neural classifiers can then use
  case-wise validation while the manuscript describes 25% of training subjects
  held out. The paper reproduction command should require one subject ID per
  training case for these runs and report what it used.
  [Metadata and training IDs](../neuroverse/classification/_eeg_info.py) ·
  [Deep-learning validation](../neuroverse/classification/deep_learning/_neuralbench.py)
- **Exact environment and weights remain underspecified.** The manuscript names
  aeon 1.7, whereas the classifier documentation records a specific aeon fork
  commit reporting 1.6.0 for Iridis. The package accepts aeon from 1.4 upwards.
  Automatic LaBraM and CBraMod downloads omit a revision argument, and the
  advertised classifier reproducibility report is missing. Publish the exact
  environment per run and verify the pinned checkpoint files when loading them
  for reproduction. [Dependencies](../pyproject.toml) · [Classifier docs](classifiers.md) ·
  [Weight loading](../neuroverse/classification/foundation_models/_foundation.py)
- **The comparison command needs a machine-readable verdict.** A comparison can
  print parameter or prediction differences and still exit successfully. It
  also accepts an empty results directory. Publication checks should declare
  expected inputs and tolerances and fail when required files or agreement are
  missing. [Comparison command](../neuroverse/experiments/reproduce.py)
- **HC2 reproduction needs component-level evidence.** The paper combines
  existing component predictions and their training estimates. The factory fits
  fresh estimators in memory. The two paths should carry distinct provenance,
  and the paper reproduction path should verify the component configurations,
  weights, priors and predictions against the run manifest.
  [In-memory HC2](../neuroverse/classification/time_series/_hivecote.py) ·
  [Documented run differences](classifiers.md#differences-from-the-published-runs)
- **CHB-MIT positions need a caveat.** The paper's analysis discusses workarounds
  for bipolar montages. For ChildhoodSeizures, the archived inputs use
  braindecode aliases for bipolar derivations, including `F7-T7` as `T8`, and
  the position-aware models used these aliases as electrode positions. Record
  the specific limitation alongside the CHB-MIT comparison.
  [ChildhoodSeizures provenance](dataset-provenance.md#childhoodseizures)
- **The paper's MI protocol table and prose are out of sync.** In the draft
  reviewed, Table `tab:mi_settings` reports 18 problems and 363 subjects,
  whereas the results text and scatter caption report 17 and 311. The text's
  within-subject HC2 accuracy is 0.625 and the table reports 0.628. Recompute
  the prose and caption from the same selection as the updated table. The
  conclusion should also retain the four session-split exceptions stated in
  the abstract and methods.

## Checks completed

- All 90 manuscript dataset names and their channel counts, lengths, sampling
  rates, class and subject counts, and train/test sizes matched the Neuroverse
  registry. The classifier CSV matched the registry's sampling rates, channel
  counts and lengths for all 90. Its ten volt-scale entries match the manuscript.
- I read both subject ID sidecars for 79 problems. All 79 had the expected case
  counts. The four overlaps were ImaginedGrasps, ImaginedHandSides,
  ImaginedHandsOnline and ImaginedHandsRobot, as expected for session splits.
  Eleven sidecar pairs could not be checked at the accessible archive paths.
- I recalculated the main manuscript table from all 1,440 local test
  prediction files and the Arsenal training labels used for the majority
  baseline. All 136 displayed means and average ranks matched at the
  manuscript's reported precision. This verifies the main table against the
  desktop prediction archive.
- `reproduce run` and `compare` completed for DE-LR on RestingEyeState. All 50
  predictions agreed with the desktop reference, with zero parameter differences
  and a maximum absolute probability difference of `2.96e-11`.
- The package suite completed with 61 passed and 15 skipped. The four dashboard
  pages built in a temporary directory without critical difference plots.
  Fresh upstream builds, full GPU retraining and cluster reruns were outside
  the checks completed here.
