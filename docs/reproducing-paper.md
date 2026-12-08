# Reproducing the JNE EEG bake-off

The main comparison uses 16 classifiers on the 90 problems in [the Core90 catalogue](core-90-datasets.md), with the majority-class baseline calculated from the training labels. The commands below use the classifier configurations in this repository and the tsml-eval classification experiment runner.

## Environment

Create a Python 3.12 environment. From the Neuroverse checkout, install the paper dependencies.

```sh
python -m pip install -c requirements-paper.txt -e ".[classification,experiments]" matplotlib
```

[The constraints](../requirements-paper.txt) pin the recorded aeon commit and numerical library versions, and the tsml-eval commit containing the required runner and ensemble builder. Select and record the PyTorch build, CUDA version and hardware separately. The paper runs used both CPU and GPU configurations. The EEG classifier ports in Neuroverse preserve the paper's aeon-neuro implementations and preprocessing. See [classifier provenance](classifiers.md#provenance).

For pretrained models, place the exact files listed in [the checkpoint lock](../neuroverse/experiments/paper-weights.json) in the corresponding `owner--repository` folders. REVE needs both its converted PyTorch checkpoint and electrode position bank. LUNA uses the converted `LUNA_base.bin`. The pinned revisions and hashes identify the artifacts. The original upstream safetensors for REVE and LUNA and hashes for the converted binaries are recorded in tsml-eval under `_tsml_research_resources/slurm/manifests/reve_luna_20261118.json`. Supply the root with `--weights-dir` or `NEUROVERSE_WEIGHTS`.

## Data

Use the four ordered archive files per problem, `<name>_TRAIN.ts`, `<name>_TEST.ts`, `<name>_id_TRAIN.txt` and `<name>_id_TEST.txt`, together in a folder named after the problem. Keep the original splits. ImaginedGrasps, ImaginedHandSides, ImaginedHandsOnline and ImaginedHandsRobot are the four session-split problems.

```sh
python -m neuroverse.experiments.reproduce preflight --data-path ./eeg --verify-hashes
```

Repeat `--data-path` for archives split across volumes. The preflight checks the sidecar case counts and subject overlap. `--verify-hashes` also checks each file against [the data lock](../neuroverse/experiments/core90-data.csv). That lock covers 79 problems and records the exact upstream source for all 90. The remaining eleven sets of hashes require access to the original overflow archive. An authoritative updated lock can be supplied with `--data-lock`.

On a machine with the original overflow archive, record its missing hashes with
`reproduce lock-data --data-path ./overflow --out ./core90-complete.csv`. Then pass
`--data-lock ./core90-complete.csv` to preflight and the runner.

```sh
python -m neuroverse.experiments.reproduce prepare --problems RestingEyeState ArithmeticDifficulty NBackDifficulty --data-path ./eeg --cache-dir ./sources
```

The remaining problems use the source-specific converters under [tools](../tools). Their source releases, preparation settings and split rationale are in [dataset provenance](dataset-provenance.md) and the [conversion handover](../DATASET_CONVERSION_HANDOVER.md). The following converters cover the eleven entries awaiting hashes.

| Problems | Existing converter and selection |
| --- | --- |
| AcuteTBIVisualMemory, FamilialAlzheimersRest, LearningDifficulties, ParkinsonsReinforcement, ZosterNeuralgiaSleep | `tools/prepare_diagnostic_to_30.py --datasets ds003523 ds007427 ds006260 ds003506 ds007181` |
| AdultADHDAttention, DepressionRest | `tools/prepare_clinical_final_pair.py` |
| IllusoryMovement | `tools/prepare_cognitive_replacements.py --datasets ds003343` |
| ImaginedArmGraspElbow, ImaginedLimbActions | `tools/prepare_mi_single_replacements.py` |
| TaskStress | `tools/prepare_sam40.py` |

## Run and compare

```sh
python -m neuroverse.experiments.reproduce run --classifiers DE-LR --problems ImaginedGripForce --data-path ./eeg --results-path ./rerun --verify-hashes
python -m neuroverse.experiments.reproduce compare --classifiers DE-LR --problems ImaginedGripForce --reference ./reference --new ./rerun
```

Omit `--classifiers` and `--problems` to select the full main study. Use `--problem-list` for a newline-delimited shard. The output layout is `<family>/<configuration>/Predictions/<problem>/testResample0.csv`, with training estimates for Arsenal, STC and the other HC2 component, DrCIF-500. Use `--checkpoint` on the paper's aeon revision for these three estimators. To rebuild HC2 from saved component predictions, use `assemble-hc2 --components ./reference --results-path ./rerun`.

`compare` checks label order, prediction agreement, probability differences and model parameters. It exits nonzero for missing cells or failed comparisons. Default thresholds require identical predicted labels and at most `1e-6` absolute probability error per test case and class. When comparing across GPU environments, record and supply the probability tolerance and minimum label agreement with `--atol` and `--min-agreement`.

The public leaderboard CSVs contain scores. Case-level comparison and regeneration of the paper tables need the original prediction files. The local archive used for the paper keeps these under `D:/Results/EEG`.

## Regenerate the main results

```sh
python -m neuroverse.experiments.reproduce report --new ./reference --out ./paper-output --plots
```

The report writes the overall and per-family league tables, per-problem scores and recorded timings. The `--plots` option adds critical difference diagrams, best-versus-majority and accuracy-cost figures. The report derives Majority from the Arsenal train and test label files, ranks all 17 entries for the tables, and selects the diagrams' eight classifiers by overall mean accuracy rank. Point `--new` at the fresh result tree to regenerate from a rerun.

## Follow-up experiments

The pinned tsml-eval checkout contains the original data builders, Slurm configurations and fold implementations under `_tsml_research_resources`. Scheduler paths and resource allocations in those files are cluster-specific.

| Paper experiment | Recipe in the pinned checkout |
| --- | --- |
| Between- and within-subject motor imagery | Use the `slurm/experiments/*eeg_mi_cv*` and `*eeg_mi_within_subject*` configs, with the paper's 18-problem cohort. Use subject-grouped folds between subjects and ten contiguous trial blocks within each subject. The within-subject EEGNeX rerun uses batch size 8. |
| Clinical window lengths | Build the 256 Hz variants with `clinical_windows/build_clinical_windows.py`; run the matching `clinical_windows/*.toml` configs. Use the paper's four-second native-rate results as the baseline and the variant subject sidecars for subject probability pooling. |
| Cognitive temporal alignment and phase | Use `cognitive_shifts/build_cognitive_guarded.py` and the `cognitive_shifts/iridisx_coggs_*.toml` configs for the fixed-offset, random-shift and phase controls. |
| Foundation model pretraining | Select `LaBraM-random CBraMod-random REVE-random LUNA-random` with `reproduce run`. For the manuscript table use the same paired cohort and keep the separately named long-problem LaBraM controls distinct. |
| HC2 with REVE | Run REVE with `--reve-train-estimate` to generate the subject-grouped ten-fold estimates. Then use `assemble-hc2 --include-reve --components ./rerun --results-path ./rerun`. |
| Band-pass filtering | Use `slurm/experiments/*eeg_filtered.toml` with the matching native-rate splits and compare to broadband TS-LR on each shared cohort. |

Generate the cognitive case-study table from the original and variant predictions.

```sh
python -m neuroverse.experiments.reproduce cognitive-report --new ./reference --variant-results ./studies/CognitiveShift --out ./paper-output
```

The current result archive has all five HC2 offsets. The manuscript draft used two completed offsets on FaceStimuli and WordRelatedness. To regenerate a snapshot from that stage, pass `--hc2-offsets` with a JSON mapping of each affected problem to the exact offsets in the snapshot. The report writes the per-variant scores so the inputs to the fixed-window mean can be checked.

Generate the clinical window-length table using the original and variant prediction files and the ordered test subject sidecars from the window builder.

```sh
python -m neuroverse.experiments.reproduce clinical-report --new ./reference --variant-results ./studies/ClinicalWindows --data-path ./eeg --variant-data ./clinical-window-data --out ./paper-output
```

Regenerate the 18-problem motor imagery protocol table from the raw fold and per-subject prediction files.

```sh
python -m neuroverse.experiments.reproduce motor-imagery-report --new ./reference --between ./studies/CrossValidation --within ./studies/WithinSubject --out ./paper-output
```

Run plain and re-centred TS-LR, then regenerate their paired comparison and the HC2 and REVE reference columns.

```sh
python -m neuroverse.experiments.reproduce recentre --data-path ./eeg --out ./studies/Recentre --verify-hashes
python -m neuroverse.experiments.reproduce recentre-report --new ./reference --adaptation-results ./studies/Recentre --out ./paper-output
```

Re-centring uses each test subject's unlabelled windows to estimate that subject's covariance mean, as in the paper's adaptation study. The main classifier runs use the fixed training-only preprocessing.

After assembling HC2 with REVE, run
`reproduce ensemble-report --new ./reference --ensemble-results ./rerun --out ./paper-output`
to regenerate the combined ensemble table.

Use `reproduce pretraining-report --new ./reference --controls ./controls --out ./paper-output`
to regenerate the 1 December manuscript table. That table uses 76 LaBraM and 86 CBraMod
problems, before the 2 December control runs, and all 90 for REVE and LUNA. Use
`--all-matched` to include later results or `--cohorts` with a JSON mapping from model
names to problem lists to evaluate another selection.

The remaining follow-up summaries, including variation across subjects, have separate inputs from the main fixed-split report. The manuscript records the original generator filenames in LaTeX comments. The historical analysis inputs and scripts still need a portable, versioned release for end-to-end regeneration of every manuscript result.
