# Dataset provenance

The three PRED+CT additions are prepared with original data licence evidence,
pinned source files and native sensor/subject metadata. See
[PRED+CT preparation](predct-preparation.md) for ParkinsonsPedalling (Singh2020),
ParkinsonsRest (Cavanagh2018b) and ObsessiveCompulsiveSymptoms (Gruendler2009),
including catalogue discrepancies, recording exclusions and sensor-removal audits.
All three passed full conversion checks and are registered.

[ImaginedHandsStroke](imagined-hands-stroke-preparation.md) is Liu2024 /
Figshare `21679035` v5 / NEMAR `nm000158`, also misleadingly called Liu2022
by ETH-DISCO. It retains 46 release IDs after the documented derived-product
and ambiguous-trigger exclusions; the original data licence is CC BY 4.0.

Cross-benchmark source checks are now available for
[AdaBrain-Bench](../AdaBrain-Bench.md) and
[ETH-DISCO EEG-Bench](../EEG-Bench.md). In particular, the latter's Singh2021
mirror shares 116 original recording IDs with OpenNeuro ds004579, the source of
ParkinsonsShortInterval/LongIntervalTask. This is strong evidence of shared cohort/task
origin; identical numerical recordings have not been established across its
BrainVision and OpenNeuro EEGLAB representations. See the
[ID audit and source revisions](singh2021-source-overlap.json).

The four further [open MOABB conversions](open-moabb-conversions.md) are
RestingEyeState / Rodrigues2017 (Zenodo 2605110), GameTargets / BrainForm
(17225966), CodedFlickerTargets / Castillos2023 (8255618), and ImaginedHandTraining /
Kumar2024 (10694880). Each has a distinct source collection, original CC BY 4.0
data terms and source IDs on every case. Sensor harmonisation, incomplete-window
exclusions and label evidence are documented in that report.

[ImaginedGripForce](imagined-grip-force-preparation.md) adds MartinezPeon2024 /
Figshare `25773342` v1: three imagined right-hand squeezing force levels,
ten participants, one documented session each, 60 recordings and 300 trials.
The original data licence is CC BY 4.0. The report distinguishes source-file
fields from documented channel mapping and protocol-inferred epoch times.

This page traces the original 30 Neuroverse problems to their recording collections,
source names and publications, and links the provenance reports for local additions.
Original benchmark dimensions and extraction details are taken from
Sections 2.1-2.3 and Table 1 of Rushbrooke, Sami, Middlehurst and Bagnall (2026),
[Time Series Machine Learning for Classifying Electroencephalograms](https://data.mlr.press/assets/pdf/v03-8.pdf)
(the root paper, `v03-8.pdf`), and checked against
[`neuroverse/datasets.py`](../neuroverse/datasets.py). External sources were checked on
3 November 2026. This is primarily a source audit; subsequent verification of
selected local files and their corrections is explicitly identified below and
in [Local data corrections](local-data-corrections.md).

[Locally prepared additions](#locally-prepared-additions) are documented separately
below, including their relationship to datasets already present on the local drive.
Further [BCI IV 2a, ISRUC-Sleep and FACED local preparations](openeegbench-local-preparations.md)
have pinned source revisions, task descriptions and channel/label recovery notes.
[NBackAudioCondition](nback-location.md) adds Christoph Tremmel's joint N-back/audio
task, with owner-confirmed participant blocks and a recording sampling frequency
of 200 Hz (confirmed 9 November 2026); its 600 samples span 3 seconds. Further
source details remain to follow.
[VisualSubjects](moabb-preparations.md) is the BI2014a visual P300 task, with original
Zenodo licence evidence, pinned loader snapshots and the source F5/F6 channel names.
[FlickerAttention](kalunga-preparation.md) is Kalunga2016 / SSVEP-exoskeleton,
with corrected frequency labels, `x1e3` rescaling from verified source millivolts
to `float64` microvolts, and an explicit audit of duplicate recording aliases.
[WordRelatedness](word-relatedness-preparation.md) is ERP CORE N400 / OpenNeuro
ds003068, with original CC BY-SA licence evidence and native EEGLAB event metadata.
[ArmMovements and ImaginedArmMovements](ofner-preparations.md) are the executed
and imagined right upper-limb tasks of Ofner2017, Zenodo `834976` v1 (also BNCI
`001-2017`, NEMAR `nm000173`). They share 15 participants but use different session
recordings. Each has train `(4620, 61, 1536)` and test `(1680, 61, 1536)`, seven
classes at 512 Hz, with common subject split `01`â€“`11` / `12`â€“`15`. The original
data licence is CC BY 4.0; the reference is Ofner et al. (2017),
[*Upper limb movements can be decoded from the time-domain of low-frequency EEG*](https://doi.org/10.1371/journal.pone.0182578).
The report distinguishes native GDF sensor/event metadata from the original PDF's
generic-name mapping and acquisition description, and flags ambiguous GDF units.
[CodedSymbols](coded-symbols-preparation.md) is the 20-target offline experiment of
Thielen2021, Radboud DOI `10.34973/9txv-z787`, version-3 directory
`DSC_2018.00122_448_v3`, also identified as NEMAR `nm000214`. It has train
`(2200, 8, 16128)` and test `(800, 8, 16128)`, 30 participants, 20 classes and
512 Hz sampling. Original CC0 and publisher SHA256 files are retained. The reference
is Thielen et al. (2021), [*From full calibration to zero training for a code-modulated
visual evoked potentials for brainâ€“computer interface*](https://doi.org/10.1088/1741-2552/abecef).
The source's first sensor conflicts between Fpz/Fp1/Fz; this remains flagged.
Its original 512 Hz GDF recordings are distinct from the separate 180 Hz MATLAB
buffers. MOABB's binary bit-state view uses the same recordings and is not added
as an independent collection.

**Dimensions** below describe the benchmark arrays: `(cases, channels, timepoints)`.
Train and test counts are separate; labels have one value per case. Sampling rates
and subject counts are those reported for the benchmark unless explicitly described
as original-source values. An unspecified subject count means it is missing from
Table 1, even when the source identifies the participants. Source collection titles
and accession numbers are included as other names; they need not denote exactly
the same subset or classification task.

The [dataset overview](datasets.md) explains loading and access. Zenodo/aeon releases
are benchmark distributions, not necessarily the original recording source. The
six inherited UEA problems also have the archive reference: Ruiz et al. (2021),
[The great multivariate time series classification bake off](https://doi.org/10.1007/s10618-020-00727-3).
Unresolved provenance and inconsistencies are recorded below rather than silently
replacing the paper's dimensions.

## How to compare another dataset with this archive

For an agent checking another dataset, use the collection identifiers below as the
first lookup, then read the linked entry for task and conversion details. These
are collection identifiers, not claims that files are identical. The two local
fibromyalgia identifiers are labels for this page only, not public accessions.

| EEGBench problem | Origin identifier / collection | Task or subset distinguishing this problem | Evidence |
|---|---|---|---|
| [Alzheimers](#alzheimers) | OpenNeuro `ds004504` | Eyes-closed resting; AD/FTD/control | Identified |
| [Blink](#blink) | GitHub `Kelvin9811/EEG-Blink-dataset` | Short/long blinks; duplicate removed | Identified; counts conflict |
| [ButtonPress](#buttonpress) | Unresolved | Single-subject press/idle exercise | Paper only |
| [EpilepticSeizures](#epilepticseizures) | Bonn / Andrzejak 2001; TF-C `Epilepsy` | Seizure/non-seizure; 178-point windows | Identified; conversion unresolved |
| [EyesOpenShut](#eyesopenshut) | UCI `264`; DOI `10.24432/C57G7J` | EEG Eye State converted to 1 s windows | Identified |
| [FaceDetection](#facedetection) | Kaggle `decoding-the-human-brain` | Face/scramble; UEA subject split 1-10 / 11-16 | Identified; conversion unresolved |
| [FeedbackButton](#feedbackbutton) | Unresolved | Feedback-guided press/no press, 57 subjects | Paper only |
| [FeetHands](#feethands) | PhysioNet `eegmmidb`; OpenNeuro `ds004362` | Executed bilateral fists/feet | Identified |
| [FibroLiverpool](#fibroliverpool) | Local label: Liverpool FMS study | Eyes-open resting; FMS/control | Institution only |
| [FibroUEA](#fibrouea) | Local label: UEA FMS/VR study | FMS/control; distinct Liverpool cohort | Institution only |
| [FingerMovements](#fingermovements) | BCI Competition II `IV` (Berlin) | Upcoming left/right keypress | Identified; local 50-point, 100 Hz version verified |
| [HandMovementDirection](#handmovementdirection) | BCI Competition IV `3`, subject 1 | Four wrist/joystick directions; MEG | Identified |
| [ImaginedFeetHands](#imaginedfeethands) | PhysioNet `eegmmidb`; OpenNeuro `ds004362` | Imagined bilateral fists/feet | Identified |
| [ImaginedOpenCloseFist](#imaginedopenclosefist) | PhysioNet `eegmmidb`; OpenNeuro `ds004362` | Imagined left/right fist | Identified |
| [InnerSpeech](#innerspeech) | OpenNeuro `ds003626` | Inner speech; four directions | Identified; selection unresolved |
| [LongIntervalTask](#longintervaltask) | OpenNeuro `ds004579` | 7 s timing condition; PD/control | Identified |
| [ImaginedDominantHandRest](#imagineddominanthandrest) | OpenNeuro `ds003810` | Dominant-hand imagery/rest (published in `eeg2026` as `LowCost`) | Identified |
| [MatchingPennies](#matchingpennies) | GIN `sappelhoff/eeg_matchingpennies` | Left/right hand; opposite-hand imagery | Paper source link; endpoint unavailable |
| [MindReading](#mindreading) | ICANN/PASCAL2 MEG Mind Reading 2011 | Five silent-video categories; one subject | Identified |
| [MotorImagery](#motorimagery) | BCI Competition III `I` | Little-finger/tongue imagery; ECoG | Identified |
| [OpenCloseFist](#openclosefist) | PhysioNet `eegmmidb`; OpenNeuro `ds004362` | Executed left/right fist | Identified |
| [DementiaPhotic](#dementiaphotic) | OpenNeuro `ds006036` | 10 Hz photic stimulation; AD/FTD/control (published in `eeg2026` as `PhotoStimulation`) | Identified |
| [PronouncedSpeech](#pronouncedspeech) | OpenNeuro `ds003626` | Overt speech; four directions | Identified; selection unresolved |
| [SelfRegulationSCP1](#selfregulationscp1) | BCI Competition II `Ia` | Healthy subject; cortical positivity/negativity | Identified |
| [SelfRegulationSCP2](#selfregulationscp2) | BCI Competition II `Ib` | ALS patient; cortical positivity/negativity | Identified |
| [ParkinsonsShortInterval](#parkinsonsshortinterval) | OpenNeuro `ds004579` | 3 s timing condition; PD/control | Identified |
| [ImaginedSitStand](#imaginedsitstand) | OpenNeuro `ds005342` | Two postures x imagery/idle (published in `eeg2026` as `SitStand`) | Identified; phase selection unresolved |
| [Sleep](#sleep) | PhysioNet `sleep-edfx`; TF-C `SleepEEG` | Five sleep stages; benchmark subset | Identified; conversion unresolved |
| [SongFamiliarity](#songfamiliarity) | OpenNeuro `ds005876` | Correct/incorrect song identification | Identified |
| [VisualSpeech](#visualspeech) | OpenNeuro `ds003626` | Visual imagery; four directions | Identified; selection unresolved |

Use the following comparison procedure:

1. Trace the candidate's source chain back to a recording collection, using its
   accession, DOI, original repository, authors and acquisition paper. Record the
   candidate's own evidence URL and release/version. Different hosting platforms
   or names alone do not establish different origins.
2. Match participants, sessions/runs, conditions and acquisition details. A common
   collection means possible shared recordings; task-specific subsets may differ.
   Alzheimers and DementiaPhotic have a shared cohort but separate recording
   accessions. MotorImagery and the four eegmmidb tasks are separate collections.
3. Compare selection, channel list, epoch boundaries, filtering/resampling, labels
   and split indices. Different shapes do not rule out shared recordings; matching
   shapes do not prove shared recordings. In particular, the three speech tasks,
   two interval tasks and four eegmmidb tasks are related derived problems.
4. To claim identical examples or train/test overlap, compare recording/subject IDs,
   timestamps and conversion code, then hashes or numerical arrays where available.
   File hashes only establish byte identity; format conversion can change hashes.
   This page does not currently provide recording manifests or file hashes.

Report one of **same recordings confirmed**, **same source collection, overlap
unresolved**, **same cohort, different recordings**, **different source confirmed**,
or **insufficient evidence**, with both source links and the fields that support
the decision. An identified origin here means the collection is traceable; it does
not certify the exact EEGBench extraction. Missing identifiers or unresolved
conversion details must not be treated as proof of a different origin.

A useful handoff request is:

> Compare the candidate dataset against this provenance page. Trace its original
> recording collection, list matching EEGBench entries, and report collection,
> cohort, task and recording overlap separately. Cite the candidate's source and
> the relevant entry here. Check aliases and intermediate releases, and state
> unresolved version, selection and preprocessing differences. Do not infer exact
> data identity from names, dimensions or a shared paper alone.

## Known shared participant cohorts

Several benchmark problems originate from shared or overlapping participant cohorts recorded in distinct experimental paradigms or physiological states. Each problem below has its own distinct EEG recordings (never duplicated waveforms), and cohort membership is exposed programmatically in `neuroverse.datasets.metadata()["shared_cohort"]` (`SHARED_COHORTS`):

| Cohort (`shared_cohort`) | Neuroverse problems | Upstream accessions | Cohort & recording relationship |
|---|---|---|---|
| `iowa_parkinsons` | `ParkinsonsShortInterval`, `ParkinsonsRestIowa` *(plus archived `LongIntervalTask`)* | OpenNeuro `ds004579`, `ds004584` | Same underlying University of Iowa PD/control cohort (Singh et al. 2022, 2023); distinct `3 s` interval-timing task recordings (`ds004579`, `139` subjects; archived `LongIntervalTask` is the `7 s` condition of `ds004579`) and eyes-open resting-state recordings (`ds004584`, `149` subjects). |
| `ahepa_dementia` | `Alzheimers`, `DementiaPhotic` *(published in `eeg2026` as `PhotoStimulation`)* | OpenNeuro `ds004504`, `ds006036` | Overlapping AHEPA University Hospital Thessaloniki AD/FTD/control dementia cohort (Miltiadous et al. 2023; Ntetska et al. 2025), with `73` of the `88` `ds004504` participants retained in `ds006036`; distinct eyes-closed resting-state (`ds004504`) and eyes-open `10 Hz` intermittent photic-stimulation (`ds006036`) recordings. Unrelated to Colombian kindred `FamilialAlzheimersRest` (`ds007427`) and Iranian 40 Hz `AlzheimersAuditory` (`ds005048`). |
| `unm_tbi_cbrr` | `AcuteTBIVisualMemory`, `TBIAuditoryOddball` | OpenNeuro `ds003523`, `ds003522` | Overlapping UNM Center for Brain Recovery and Repair baseline `ses-01` participants (Cavanagh & Quinn), with `65` shared `URSI` / `Original_ID` participants across `AcuteTBIVisualMemory` (`ds003523`, `86` subjects: `54` sub-acute mTBI / `32` controls) and `TBIAuditoryOddball` (`ds003522`, `87` subjects: `40` sub-acute mTBI / `25` controls / `22` chronic TBI); distinct change-detection visual working-memory and 3-stimulus auditory-oddball tasks. |
| `unm_parkinsons` | `ParkinsonsRest`, `ParkinsonsReinforcement` | PRED+CT `d002` (`ds003490`), OpenNeuro `ds003506` | Overlapping UNM PD/control cohort (`55` shared `Original_ID`s `801..914, 8010..8070`); distinct mixed eyes-closed/open resting recordings (`ParkinsonsRest`) and probabilistic reinforcement-learning task recordings (`ParkinsonsReinforcement`). |
| `hull_cognitive_workload` | `ArithmeticDifficulty`, `NBackDifficulty` | OpenNeuro `ds007262`, `ds007169` | Same University of Hull 20-participant mobile EEG+pupil cohort (Barras & Booth; `17` shared QC-passed participants out of `18` per dataset); distinct mental-arithmetic Q-value workload and visual n-back working-memory task recordings. |
| `erp_core` | `WordRelatedness`, `FaceStimuli`, `AuditoryDeviance`, `SpatialAttention` | OpenNeuro `ds003068`, `ds003061`, `ds003064`, `ds003065` | Same `40` `ERP CORE` participants (Kappenman et al. 2021, identical `001..030` TRAIN / `031..040` TEST split) recorded in four distinct experimental paradigms (`N400`, `N170`, `MMN`, `N2pc`). |
| `eegmmidb` | `ImaginedFeetHands`, `ImaginedOpenCloseFist` *(Core MI)*; `FeetHands`, `OpenCloseFist` *(Extended ME)* | PhysioNet `eegmmidb` / `ds004362` | Same PhysioNet collection (`106` participants in `ImaginedFeetHands`; `105` in `ImaginedOpenCloseFist`, `FeetHands`, and `OpenCloseFist`) across distinct motor-imagery and motor-execution experimental runs. |
| `ofner2017_upper_limb` | `ImaginedArmMovements` *(Core MI)*; `ArmMovements` *(Extended ME)* | Zenodo `834976` / BNCI `001-2017` | Same `15`-participant upper-limb cohort (`01..11` TRAIN / `12..15` TEST) across distinct motor-imagery and motor-execution sessions. |
| `nieto2022_inner_speech` | `InnerSpeech`, `PronouncedSpeech`, `VisualSpeech` *(Extended Speech)* | OpenNeuro `ds003626` | Same `9`-participant study across distinct inner-speech, overt-speech, and visual-imagery experimental conditions. |

## Clinical segmentation audit (fixed 4.0 s continuous-window preparations)

Of the `30` registered Core `Clinical` datasets, `17` originate from continuous recordings where our deterministic conversion scripts applied a `4.0 s` non-overlapping segmentation grid (the remaining `13` comprise `3` cue-locked `4.0 s` trial crops: `AcuteTBIVisualMemory`, `ParkinsonsReinforcement`, `StrokeHandCues` *(published locally earlier as `StrokeMotorImagery`)*; `5` shorter cue/hardware-trigger-locked preparations: `TBIAuditoryOddball` `1.0 s`, `AdultADHDAttention` `1.5 s` `stimulus_no_go` targets, `SchizophreniaUltimatum` `1.5 s`, `DepressionRest` `2.0 s` native DMDX `2,000 ms` triggers, `SchizophreniaMotion` `3.0 s`; and `5` inherited releases not segmented by our scripts: `Alzheimers` `30.0 s`, `DementiaPhotic` `18.0 s`, `ParkinsonsShortInterval` `5.5 s`, `ChildhoodSeizures` `10.0 s`, `PostCovidRest` `2.0 s`):

| # | Dataset | `Samples @ Hz` | Recording | Deterministic `4.0 s` Segmentation Rule |
|---:|---|---|---|---|
| 1 | `AdultSeizures` | `2,048 @ 512 Hz` | `other` | Non-overlapping `4.0 s` ictal windows (`>= 2.0 s` overlap with clinician seizure interval) vs `<= 35` evenly spaced `4.0 s` interictal windows (`>= 60 s` guard band) per EDF |
| 2 | `AlcoholUseBandit` | `2,000 @ 500 Hz` | `task` | Up to `30` consecutive non-overlapping `4.0 s` windows across the 3-armed bandit recording |
| 3 | `AlzheimersAuditory` | `1,000 @ 250 Hz` | `task` | All complete non-overlapping `4.0 s` windows inside each `40 s` `40 Hz` auditory stimulation block (`10` windows/block) |
| 4 | `FamilialAlzheimersRest` | `4,000 @ 1,000 Hz` | `resting (closed)` | Up to `30` consecutive non-overlapping `4.0 s` windows of eyes-closed resting EEG |
| 5 | `LearningDifficulties` | `1,024 @ 256 Hz` | `resting (open)` | Up to `30` consecutive non-overlapping `4.0 s` windows of baseline eyes-open resting EEG |
| 6 | `MigraineRest` | `2,048 @ 512 Hz` | `resting (open)` | Consecutive non-overlapping `4.0 s` windows inside the first three `120 s` central-cross fixation blocks (`<= 90` windows/person) |
| 7 | `ObsessiveCompulsiveSymptoms` | `2,000 @ 500 Hz` | `task` | All complete consecutive non-overlapping `4.0 s` windows across the continuous flanker `.cnt` recording |
| 8 | `ParkinsonsPedalling` | `2,000 @ 500 Hz` | `task` | All complete consecutive non-overlapping `4.0 s` windows across the continuous pedalling recording |
| 9 | `ParkinsonsRest` | `2,000 @ 500 Hz` | `resting (mixed)` | Consecutive non-overlapping `4.0 s` windows inside the `60 s` eyes-closed and `60 s` eyes-open marker-bounded blocks |
| 10 | `ParkinsonsRestIowa` | `2,000 @ 500 Hz` | `resting (open)` | All complete consecutive non-overlapping `4.0 s` windows across the eyes-open resting recording |
| 11 | `ParkinsonsRestUCSD` | `2,048 @ 512 Hz` | `resting (open)` | All complete consecutive non-overlapping `4.0 s` windows across the OFF-medication / control resting recording |
| 12 | `ParkinsonsWalking` | `1,000 @ 250 Hz` | `task` | Consecutive non-overlapping `4.0 s` windows inside continuous treadmill-walking (`task-walk`) segments |
| 13 | `PostCovidVigilance` | `4,000 @ 1,000 Hz` | `task` | First `25` consecutive non-overlapping `4.0 s` windows (`100 s`) from PVT `Experiment start` |
| 14 | `PsychosisRestCohort1` | `4,000 @ 1,000 Hz` | `resting (open)` | All complete consecutive non-overlapping `4.0 s` windows across the eyes-open resting recording |
| 15 | `PsychosisRestCohort2` | `4,000 @ 1,000 Hz` | `resting (open)` | All complete consecutive non-overlapping `4.0 s` windows across the eyes-open resting recording |
| 16 | `SchizophreniaConflict` | `4,000 @ 1,000 Hz` | `task` | Up to `30` consecutive non-overlapping `4.0 s` windows starting at the first Simon-conflict stimulus trigger |
| 17 | `ZosterNeuralgiaSleep` | `1,024 @ 256 Hz` | `sleep` | First `30` consecutive non-overlapping `4.0 s` windows (`120 s`) after the initial `300 s` PSG settling period |

## Foundation-model Option-1 EGI and equidistant channel projections

Native dataset sidecars (`channels.tsv` and `channels.txt`) always preserve exact source sensor labels (`E1..E32` for 32-channel EGI `GSN-HydroCel-32` nets in `InternalAttention` and `ImaginedArmGraspElbow`; `E1..E128` for 128-channel EGI `GSN-HydroCel-128` in `NaturalisticEmotion`; `BrainVision RDA_1..19, BrainVision RDA_21..128` for the 128-channel EasyCap equidistant `BC-128-pass` BrainCap in `PostCovidVigilance`). For foundation models requiring `10-20` labels (`eeg_fm_info.csv` in `tsml-eval`):

- **`ImaginedArmGraspElbow`** (`Tavakolan2017`, `32` ch @ `1,000 Hz`, `GSN-HydroCel-32` `E1..E32`) uses the identical 3D MNE `GSN-HydroCel-32` -> trained `LaBraM` `10-20` Option-1 projection already established for `InternalAttention` (`mean = 7.9 deg` / `14.6 mm`; note raw `E1..E32` must not be passed directly to `REVE` because `reve_positions.json` defines `E1..E128` for a 128-channel net where `E1 = AF8` rather than 32-channel `E1 = AF3`):

  `AF3,AF4,F3,F4,CFC3,CFC4,CP3,CP4,O1,O2,F7,F8,T7,T8,P7,P8,AFZ,FPZ,PZ,OZ,F9,F10,T9,T10,PO9,PO10,FPZ,FCZ,F9,F10,F9,F10`

- **`PostCovidVigilance`** (`OpenNeuro ds007605` v1.0.0, `127` ch @ `1,000 Hz`, EasyCap `128Ch Standard BrainCap` passive equidistant `BC-128-pass` layout with nose reference; channel `20` is `Gnd` at anterior midline and excluded as `BrainVision RDA_Gnd`, while channels `31` and `32` are diagonal sub-ocular EOG leads per `s08_topoplots_beforeafter_groups.m` in [`christianneumannCAU/EPOC-Kiel`](https://github.com/christianneumannCAU/EPOC-Kiel) commit `5190e4af438a5f0c0ee40e365654f2af5a9d2ca6`) uses the exact Option-1 3D unit-sphere projection from the authors' FieldTrip sensor file `BC-128-pass-lay.mat` (SHA-256 `d1d497eae827bcab35ed064c59767f48dfab5e0019c40c4ef32d743e86238f19`, `coordsys='ctf'` ALS rotated to MNE RAS `(-y, x, z)` onto the 96 trained monopolar `LaBraM` `standard_1005` electrodes; `82` unique labels, `mean = 9.32 deg`, `median = 7.86 deg`):

  `FCZ,C1,C2,FC3,CP3,P1,P2,CP4,FC4,AFZ,F5,CFC7,TP7,PO7,OZ,PO8,TP8,CFC8,F6,FP1,F9,TP9,TP10,F10,FP2,T1,P9,P10,T2,F9,F10,F1,CFC3,CP1,CP2,CFC4,FC2,F1,F3,FC5,CCP5,P5,POZ,P4,CCP6,FC6,F4,F2,FPZ,F7,T7,P9,IZ,IZ,P10,T8,F8,FPZ,T9,PO9,IZ,PO10,T10,CZ,CFC1,CPZ,CFC2,FZ,FC1,CCP1,CPZ,CCP2,FC2,F1,FC3,C3,P3,P4,C4,FC4,F2,AF3,F5,C5,CP5,PO3,PO4,CP6,C6,F6,AF4,AF3,AF7,AF4,AF8,F5,CFC7,CCP7,O1,O2,CCP8,CFC8,F6,F7,FT7,TP7,PO9,PO10,TP8,FT8,F8,F9,T1,T9,P9,IZ,IZ,P10,T10,T2,F10,F9,TP9,PO9,PO10,TP10,F10`

## Alzheimers

- **Original source / other names:** Miltiadous et al., AHEPA University Hospital;
  [OpenNeuro ds004504](https://openneuro.org/datasets/ds004504), *A dataset of EEG
  recordings from: Alzheimer's disease, Frontotemporal dementia and Healthy subjects*.
- **Benchmark dimensions:** train `(45, 19, 30000)`, test `(43, 19, 30000)`;
  3 classes, 88 subjects, 500 Hz.
- **Current local files:** train `(45, 19, 15000)`, test `(43, 19, 15000)`, verified from both headers and every case. These are the local `Alzheimers_short` variant. The reported 500 Hz is retained but cannot be verified from the local files; cropping versus resampling is unresolved. No signal data were changed by this metadata correction. See [local corrections](local-data-corrections.md).
- **Derivation:** one 60 s eyes-closed resting window per subject; Alzheimer's,
  frontotemporal dementia or healthy control (36/23/29 subjects). Shares an
  overlapping dementia cohort (`shared_cohort="ahepa_dementia"`) with
  [DementiaPhotic](#dementiaphotic) (`OpenNeuro ds006036`, published in `eeg2026`
  as `PhotoStimulation`), which records 73 of these 88 participants during
  distinct eyes-open 10 Hz photic-stimulation segments.
- **Paper:** Miltiadous et al. (2023), *A Dataset of Scalp EEG Recordings of
  Alzheimer's Disease, Frontotemporal Dementia and Healthy Subjects from Routine
  EEG*, Data 8(6), 95. [DOI](https://doi.org/10.3390/data8060095).

## Blink

- **Original source / other names:** Chicaiza and Benalcazar;
  [EEG-Blink-dataset](https://github.com/Kelvin9811/EEG-Blink-dataset), also titled
  *Open data set of blink EEG signals*.
- **Benchmark dimensions:** train `(500, 4, 510)`, test `(450, 4, 510)`;
  2 classes, subjects unspecified in Table 1, 255 Hz.
- **Derivation:** short versus long blinks, 2 s per case. The paper removes a
  duplicate long-blink file and splits by trial files. It describes six subjects;
  the source repository's About text says ten and its README has inconsistent
  sample totals. Subject assignment and the exact source revision need confirmation.
- **Paper:** Chicaiza and Benalcazar (2021), *A Brain-Computer Interface for
  Controlling IoT Devices using EEG Signals*, IEEE Ecuador Technical Chapters
  Meeting, pp. 1-6; cited in the benchmark paper.

## ButtonPress

- **Original source / other names:** a single-participant EEG training exercise,
  described in the benchmark paper, Section 2.2. No original institution, accession,
  alternative dataset name or independently identifiable release is supplied.
- **Benchmark dimensions:** train `(120, 32, 1000)`, test `(120, 32, 1000)`;
  2 classes, 1 subject, 1000 Hz.
- **Derivation:** button press versus idle; 1 s windows, with 120 presses recorded.
  The [benchmark distribution](https://zenodo.org/records/15522930) is distinct
  from an identified original recording release.
- **Papers / status:** benchmark paper only; original recording citation and
  collection provenance remain unresolved.

## EpilepticSeizures

- **Original source / other names:** the University of Bonn EEG collection
  ([original download page](https://www.ukbonn.de/epileptologie/arbeitsgruppen/ag-lehnertz-neurophysik/downloads/)),
  subsequently reformatted as [UCI Epileptic Seizure Recognition](https://archive.ics.uci.edu/dataset/388/epileptic+seizure+recognition),
  and used in [TF-C](https://github.com/mims-harvard/TFC-pretraining) as **Epilepsy**
  ([processed Figshare release, version 2](https://figshare.com/ndownloader/articles/19930199/versions/2)).
- **Benchmark dimensions:** train `(80, 1, 178)`, test `(11420, 1, 178)`;
  2 classes, subjects unspecified, reported frequency 178 Hz.
- **Derivation / caveat:** the benchmark paper attributes segmentation and merging
  the five source groups into seizure/non-seizure to Zhang et al. (2022). The Bonn
  source contains five sets of 100 single-channel records and reports 173.61 Hz,
  rather than 178 Hz. The transformation to 11,500 windows and frequency metadata
  should be checked against the intermediate release. TF-C separates 60 training
  and 20 validation cases from the 11,420 test cases; combining the former would
  explain the benchmark's 80 training cases, but this is an inference, not a
  verified conversion. The original collection
  includes scalp and intracranial recordings.
- **Papers:** Andrzejak et al. (2001), *Indications of nonlinear deterministic and
  finite dimensional structures in time series of brain electrical activity:
  Dependence on recording region and brain state*, Physical Review E 64, 061907
  ([DOI](https://doi.org/10.1103/PhysRevE.64.061907)); Zhang et al. (2022),
  [Self-Supervised Contrastive Pre-Training for Time Series via Time-Frequency
  Consistency](https://arxiv.org/abs/2206.08496), NeurIPS (also relevant to Sleep).

## EyesOpenShut

- **Original source / other names:** Roesler's
  [UCI EEG Eye State](https://archive.ics.uci.edu/dataset/264/eeg+eye+state)
  ([dataset DOI](https://doi.org/10.24432/C57G7J)).
- **Benchmark dimensions:** train `(56, 14, 128)`, test `(42, 14, 128)`;
  2 classes, subjects unspecified in Table 1, 128 Hz.
- **Derivation:** one subject's 117 s continuous Emotiv recording (14,980 original
  timepoint rows). The benchmark removes values outside 3000-5000, creates 1 s
  intervals and keeps intervals with a single eye state. This changes the original
  timepoint classification task into window classification.
- **Paper:** Roesler and Suendermann (2013), *A First Step towards Eye State
  Prediction Using EEG*, International Conference on Applied Informatics for
  Health and Life Sciences, pp. 141-144; cited in the benchmark paper.

## FaceDetection

- **Original source / other names:** Kaggle's 2014
  [Decoding the Human Brain](https://www.kaggle.com/c/decoding-the-human-brain/data)
  challenge, inherited through the
  [UEA FaceDetection release](https://www.timeseriesclassification.com/description.php?Dataset=FaceDetection).
- **Benchmark dimensions:** train `(5890, 144, 62)`, test `(3524, 144, 62)`;
  2 classes, subjects unspecified in Table 1, 250 Hz. **Modality: MEG**.
- **Derivation / caveat:** face versus scrambled image. The UEA source describes
  16 competition-training subjects, split 10/6 between benchmark train/test;
  its prose refers to 306 original channels and 1.5 s recordings, which do not
  directly explain the released 144 x 62 representation. The channel/time-window
  conversion needs confirmation.
- **Papers:** UEA archive reference (Ruiz et al., 2021) above; the benchmark paper
  cites the competition rather than a separate acquisition paper.

## FeedbackButton

- **Original source / other names:** a feedback-guided button-response experiment
  described in Section 2.3 of the benchmark paper. No original accession, named
  collection, alternative name or acquisition paper is supplied. The
  [benchmark release](https://zenodo.org/records/18957700) is listed by
  [aeon's dataset registry](https://github.com/aeon-toolkit/aeon/blob/main/aeon/datasets/tsc_datasets.py).
- **Benchmark dimensions:** train `(1700, 61, 450)`, test `(1150, 61, 450)`;
  2 classes, 57 subjects, 500 Hz.
- **Derivation:** press versus no press in a task with positive/negative feedback;
  900 ms windows beginning 200 ms before the prompt and ending before the press.
- **Papers / status:** benchmark paper only; original source remains unresolved.
  Similarity to ButtonPress describes the task, not evidence of a shared collection.

## FeetHands

- **Original source / other names:** Schalk et al., *EEG Motor Movement/Imagery
  Dataset*; [PhysioNet eegmmidb](https://physionet.org/content/eegmmidb/1.0.0/)
  and [OpenNeuro ds004362 v1.0.0](https://openneuro.org/datasets/ds004362/versions/1.0.0).
- **Benchmark dimensions:** train `(2835, 64, 640)`, test `(1890, 64, 640)`;
  2 classes, 105 subjects, 160 Hz.
- **Derivation:** executed bilateral fist versus foot movements. The original
  collection has 109 participants; the benchmark removes four and extracts 4 s
  windows starting 1 s before onset. Shares its source with the other three motor
  movement/imagery problems below.
- **Paper:** Schalk et al. (2004), *BCI2000: A General-Purpose Brain-Computer
  Interface (BCI) System*, IEEE TBME 51(6), 1034-1043
  ([PubMed](https://pubmed.ncbi.nlm.nih.gov/15188875/)). The benchmark also cites the
  2022 OpenNeuro release; [PhysioNet dataset DOI](https://doi.org/10.13026/C28G6P).

## FibroLiverpool

- **Original source / other names:** University of Liverpool fibromyalgia study;
  no named public collection, accession or other dataset name supplied in Section
  2.1 of the benchmark paper. Research access is through Tony Bagnall.
- **Benchmark dimensions:** train `(15, 64, 15360)`, test `(21, 64, 15360)`;
  2 classes, 36 subjects in Table 1, 512 Hz (30 s per case).
- **Derivation / caveat:** eyes-open resting EEG, fibromyalgia versus control.
  The prose gives 19 patients and 18 controls (37 people), while the table and
  train/test sizes give 36. The omitted subject and recording release need confirmation.
- **Papers / status:** benchmark paper only; no separate acquisition publication
  identified. Restricted access; distinct cohort from FibroUEA. Excluded from the
  open-access 90-problem (`eeg.txt`) and 114-problem (`eeg_114.txt`) study lists
  (replaced in `Clinical` by `LearningDifficulties` / `ds006260`) while retained in
  `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.

## FibroUEA

- **Original source / other names:** University of East Anglia fibromyalgia/virtual
  reality treatment study; no public accession or alternative collection name
  supplied in Section 2.1. Research access is through Tony Bagnall.
- **Benchmark dimensions:** train `(17, 64, 15000)`, test `(23, 64, 15000)`;
  2 classes, 41 subjects reported, 500 Hz (30 s per case).
- **Derivation / caveat:** fibromyalgia versus control; source cohort described as
  27 patients and 14 controls. The paper describes sessions slightly under 2 min
  truncated to a common length, but the table implies 30 s and 40 cases. Subject
  exclusion and the exact extraction window remain unresolved.
- **Papers / status:** benchmark paper only; no separate acquisition publication
  identified. Restricted access. Excluded from the open-access 90-problem (`eeg.txt`)
  and 114-problem (`eeg_114.txt`) study lists (replaced in `Clinical` by
  `FamilialAlzheimersRest` / `ds007427`) while retained in `neuroverse_paper` for
  Rushbrooke et al. (2026) reproduction.

## FingerMovements

- **Original source / other names:** Berlin BCI, Fraunhofer-FIRST and Freie
  Universitat Berlin; [BCI Competition II (2003), dataset IV](https://www.bbci.de/competition/ii/berlin_desc.html),
  *self-paced 1s* / self-paced key typing; inherited through UEA.
- **Benchmark dimensions:** train `(316, 28, 400)`, test `(100, 28, 400)`;
  2 classes, subjects unspecified in Table 1, reported frequency 128 Hz.
- **Derivation / caveat:** upcoming left versus right hand keypress. The original
  source identifies one subject, 500 ms epochs ending 130 ms before the press,
  at 1000 Hz (500 points) or 100 Hz (50 points). The
  [UEA description](https://www.timeseriesclassification.com/description.php?Dataset=FingerMovements)
  specifies 50 points at 100 Hz. Neither explains Table 1's 400 points at 128 Hz;
  the current local files have now been verified as 50 points at 100 Hz, from every case and the embedded source comments. The registry and sidecars reflect this version; no resampling was performed. Original recording frequency is 1000 Hz. See [local corrections](local-data-corrections.md).
- **Paper:** Blankertz, Curio and Muller (2002), *Classifying Single Trial EEG:
  Towards Brain Computer Interfacing*, Advances in Neural Information Processing
  Systems 14; cited by the competition source. Also Ruiz et al. (2021).

## HandMovementDirection

- **Original source / other names:** Freiburg/Tubingen;
  [BCI Competition IV (2008), dataset 3](https://www.bbci.de/competition/iv/desc_3.pdf),
  *Directionally modulated MEG activity*; inherited through UEA.
- **Benchmark dimensions:** train `(160, 10, 400)`, test `(74, 10, 400)`;
  4 classes, subjects unspecified in Table 1, 400 Hz. **Modality: MEG**.
- **Derivation:** right-wrist joystick movements in four directions. The
  [UEA description](https://www.timeseriesclassification.com/description.php?Dataset=HandMovementDirection)
  identifies subject 1 from a two-subject collection recorded at 625 Hz, filtered
  and resampled to 400 Hz, with 1 s movement-centred windows. Its prose also says
  length 500, inconsistent with its own table and the benchmark's length 400.
- **Papers:** Ruiz et al. (2021), plus the original competition dataset description
  linked above; acquisition-paper attribution should be confirmed from that release.

## ImaginedFeetHands

- **Original source / other names:** *EEG Motor Movement/Imagery Dataset*,
  [PhysioNet eegmmidb](https://physionet.org/content/eegmmidb/1.0.0/) /
  [OpenNeuro ds004362](https://openneuro.org/datasets/ds004362/versions/1.0.0),
  imagined bilateral fists versus feet task.
- **Benchmark dimensions:** train `(2835, 64, 640)`, test `(1935, 64, 640)`;
  2 classes, 106 subjects, 160 Hz.
- **Derivation / caveat:** 4 s windows starting 1 s before onset. The ID files
  contain 63 training subjects (`0..62`, `63 x 45 = 2,835` cases) and 43 test
  subjects (`63..105`, `43 x 45 = 1,935` cases) with zero overlap (`106` subjects
  total, retaining all `106` `160 Hz` participants after excluding the three
  `128 Hz` recordings; Rushbrooke et al. 2026 Table 1 reported `105`, matching the
  three sibling tasks where `42` test subjects remain).
- **Paper:** Schalk et al. (2004), *BCI2000*, and Schalk et al. (2022) dataset
  release; see [FeetHands](#feethands) for citations.

## ImaginedOpenCloseFist

- **Original source / other names:** *EEG Motor Movement/Imagery Dataset*,
  [PhysioNet eegmmidb](https://physionet.org/content/eegmmidb/1.0.0/) /
  [OpenNeuro ds004362](https://openneuro.org/datasets/ds004362/versions/1.0.0),
  imagined left versus right fist task.
- **Benchmark dimensions:** train `(2835, 64, 640)`, test `(1890, 64, 640)`;
  2 classes, 105 subjects, 160 Hz.
- **Derivation:** imagined unilateral fist movements; same participant exclusion
  and 4 s window extraction as FeetHands.
- **Paper:** Schalk et al. (2004), *BCI2000*, and Schalk et al. (2022) dataset
  release; see [FeetHands](#feethands) for citations.

## InnerSpeech

- **Original source / other names:** Nieto et al.,
  [OpenNeuro ds003626 v2.1.0](https://openneuro.org/datasets/ds003626/versions/2.1.0),
  *Inner Speech* / *Thinking out loud*, inner-speech condition.
- **Benchmark dimensions:** train `(250, 128, 3584)`, test `(200, 128, 3584)`;
  4 classes, 9 subjects, 1024 Hz.
- **Derivation / caveat:** imagined speech of up/down/left/right. The source has ten
  participants and three conditions. The benchmark paper describes 3.5 s windows
  starting 0.5 s before the prompt and retaining the first 50 trials per word,
  task and participant. That description would imply more than 450 cases; the
  reduction to nine subjects and 450 cases per condition needs confirmation.
- **Paper:** Nieto et al. (2022), [Thinking out loud, an open-access EEG-based BCI
  dataset for inner speech recognition](https://doi.org/10.1038/s41597-022-01147-2),
  Scientific Data 9, 52. The benchmark cites the 2021 dataset release.

## LongIntervalTask

- **Benchmark status:** archived outside the main comparison; replacement pending.

- **Original source / other names:** Singh et al.,
  [OpenNeuro ds004579](https://openneuro.org/datasets/ds004579), *Interval Timing Task*
  (accession confirmed by the [source metadata](https://raw.githubusercontent.com/OpenNeuroDatasets/ds004579/master/dataset_description.json)).
- **Benchmark dimensions:** train `(1660, 63, 4750)`, test `(1120, 63, 4750)`;
  2 classes, 139 subjects, 500 Hz (9.5 s per case).
- **Derivation:** Parkinson's disease versus control, using the 7 s self-timed
  button-hold condition; 94 patients and 45 controls. Shares the source cohort
  with ParkinsonsShortInterval.
- **Paper:** Singh et al. (2023), [Evoked mid-frontal activity predicts cognitive
  dysfunction in Parkinson's disease](https://jnnp.bmj.com/content/94/11/945),
  Journal of Neurology, Neurosurgery & Psychiatry 94, 945-953.

## ImaginedDominantHandRest

- **Original source / other names:** Peterson et al.,
  [OpenNeuro ds003810](https://openneuro.org/datasets/ds003810),
  *Motor Imagery vs Rest - Low-Cost EEG System* (published in DMLR 2026 / `eeg2026` as `LowCost`).
- **Benchmark dimensions:** train `(600, 15, 375)`, test `(600, 15, 375)`;
  2 classes, 10 subjects, 125 Hz.
- **Derivation:** imagined dominant-hand movement versus rest; four sessions per
  subject, 15 trials per class per session; 3 s windows starting 200 ms before stimulus.
- **Paper:** Peterson et al. (2022), *A motor imagery vs. rest dataset with low-cost
  consumer grade EEG hardware*, Data in Brief 42, 108225
  ([DOI](https://doi.org/10.1016/j.dib.2022.108225)).

## MatchingPennies

- **Original source / other names:** Appelhoff, Sauer and Gill (2018),
  [eeg_matchingpennies on GIN](https://gin.g-node.org/sappelhoff/eeg_matchingpennies),
  *Matching pennies: A brain computer interface implementation dataset*.
- **Benchmark dimensions:** train `(700, 10, 10000)`, test `(700, 10, 10000)`;
  2 classes, 7 subjects, 5000 Hz.
- **Derivation:** left versus right hand raising during a game, while imagining
  raising the opposite hand; 100 trials per hand per subject, 2 s windows starting
  500 ms before stimulus, according to Section 2.3 of the benchmark paper.
- **References:** Appelhoff et al. (2018) is a dataset citation in the benchmark
  bibliography, not an identified journal paper. The original GIN endpoint could
  not be retrieved during this audit; extraction details here rely on the paper.

## MindReading

- **Original source / other names:** Aalto University,
  [ICANN/PASCAL2 MEG Mind Reading challenge (2011)](https://www.cis.hut.fi/icann2011/mindreading.php).
- **Benchmark dimensions:** train `(727, 204, 200)`, test `(653, 204, 200)`;
  5 classes, subjects unspecified in Table 1, 200 Hz. **Modality: MEG**.
- **Derivation:** one subject, two sessions on consecutive days; 1 s windows
  labelled screen saver, nature documentary, football, Mr. Bean or Chaplin.
- **Paper:** Klami, Ramkumar, Virtanen, Parkkonen, Hari and Kaski (2011),
  [ICANN/PASCAL2 Challenge: MEG Mind Reading - Overview and Results](https://research.cs.aalto.fi/pml/info/Klami11meg2.shtml),
  Aalto University Science + Technology 29/2011, pp. 3-19.

## MotorImagery

- **Original source / other names:** Tubingen, Max Planck Institute and Bonn;
  [BCI Competition III (2005), dataset I](https://www.bbci.de/competition/iii/desc_I.html),
  *motor imagery in ECoG recordings, session-to-session transfer*; inherited through UEA.
- **Benchmark dimensions:** train `(278, 64, 3000)`, test `(100, 64, 3000)`;
  2 classes, subjects unspecified in Table 1, 1000 Hz. **Modality: invasive ECoG**.
- **Derivation:** imagined left little-finger versus tongue movement in one subject;
  8 x 8 electrode grid, 3 s trials, train/test recorded on different days about
  one week apart. This is a different collection from eegmmidb.
- **Paper:** Lal et al., *Methods Towards Invasive Human Brain Computer Interfaces*,
  NIPS 2004 (as cited by the competition source); also Ruiz et al. (2021).

## OpenCloseFist

- **Original source / other names:** *EEG Motor Movement/Imagery Dataset*,
  [PhysioNet eegmmidb](https://physionet.org/content/eegmmidb/1.0.0/) /
  [OpenNeuro ds004362](https://openneuro.org/datasets/ds004362/versions/1.0.0),
  executed left versus right fist task.
- **Benchmark dimensions:** train `(2835, 64, 640)`, test `(1890, 64, 640)`;
  2 classes, 105 subjects, 160 Hz.
- **Derivation:** real unilateral fist movements; same participant exclusion and
  4 s window extraction as FeetHands.
- **Paper:** Schalk et al. (2004), *BCI2000*, and Schalk et al. (2022) dataset
  release; see [FeetHands](#feethands) for citations.

## DementiaPhotic

- **Original source / other names:** Ntetska et al. (published in DMLR 2026 / `eeg2026` as `PhotoStimulation`),
  [OpenNeuro ds006036 v1.0.2](https://openneuro.org/datasets/ds006036/versions/1.0.2),
  *A complementary dataset of open-eyes EEG recordings in a photo-stimulation
  setting from: Alzheimer's disease, Frontotemporal dementia and Healthy subjects*.
- **Benchmark dimensions:** train `(37, 19, 9000)`, test `(36, 19, 9000)`;
  3 classes, 73 subjects, 500 Hz.
- **Derivation:** an 18 s window during eyes-open 10 Hz intermittent photic
  stimulation; 15 participants excluded from the overlapping [Alzheimers](#alzheimers)
  (`OpenNeuro ds004504`) cohort (`shared_cohort="ahepa_dementia"`), leaving 31
  Alzheimer's, 22 frontotemporal dementia and 20 controls. Different recordings
  from the resting-state `ds004504` release, on an overlapping dementia cohort.
- **References:** Ntetska et al. (2025) dataset citation in the benchmark paper;
  the [source metadata](https://raw.githubusercontent.com/OpenNeuroDatasets/ds006036/master/dataset_description.json)
  additionally requests the complementary Data descriptor,
  [Data 10(5), 64 (2025)](https://doi.org/10.3390/data10050064).

## PronouncedSpeech

- **Original source / other names:** Nieto et al.,
  [OpenNeuro ds003626 v2.1.0](https://openneuro.org/datasets/ds003626/versions/2.1.0),
  *Inner Speech* / *Thinking out loud*, pronounced/overt speech condition.
- **Benchmark dimensions:** train `(250, 128, 3584)`, test `(200, 128, 3584)`;
  4 classes, 9 subjects, 1024 Hz.
- **Derivation:** speaking up/down/left/right aloud; 3.5 s windows starting 0.5 s
  before the prompt. Shares source and unresolved trial/subject selection with
  [InnerSpeech](#innerspeech).
- **Paper:** Nieto et al. (2022), [Thinking out loud](https://doi.org/10.1038/s41597-022-01147-2),
  Scientific Data 9, 52; 2021 dataset release cited by the benchmark.

## SelfRegulationSCP1

- **Original source / other names:** University of Tubingen,
  [BCI Competition II (2003), dataset Ia](https://www.bbci.de/competition/ii/tuebingen_desc_i.html),
  *self-regulation of SCPs* (slow cortical potentials); inherited through UEA.
- **Benchmark dimensions:** train `(268, 6, 896)`, test `(293, 6, 896)`;
  2 classes, subjects unspecified in Table 1, 256 Hz.
- **Derivation / split caveat:** one healthy subject controlling a cursor through
  cortical positivity/negativity; 3.5 s feedback intervals. The original source
  says train contains trials from days 1 and 2 and test is from day 2. This does
  not support a universal claim that recording days are disjoint in train/test.
- **Paper:** Birbaumer et al. (1999), *A Brain-Controlled Spelling Device for the
  Completely Paralyzed*, Nature 398, 297-298, cited by the competition source;
  also Ruiz et al. (2021).

## SelfRegulationSCP2

- **Original source / other names:** University of Tubingen,
  [BCI Competition II (2003), dataset Ib](https://www.bbci.de/competition/ii/tuebingen_desc_ii.html),
  *self-regulation of SCPs*; inherited through UEA. Distinct subject from SCP1.
- **Benchmark dimensions:** train `(200, 7, 1152)`, test `(180, 7, 1152)`;
  2 classes, subjects unspecified in Table 1, 256 Hz.
- **Derivation / split caveat:** one ventilated ALS patient controlling a cursor;
  4.5 s feedback intervals. Seven channels include a vertical EOG channel, so they
  are not all EEG. Source test trials follow training trials on the same day;
  a separate-session guarantee requires more evidence.
- **Paper:** Birbaumer et al. (1999), *A Brain-Controlled Spelling Device for the
  Completely Paralyzed*, Nature 398, 297-298, cited by the competition source;
  also Ruiz et al. (2021).

## ParkinsonsShortInterval

- **Original source / other names:** Singh et al. (published in DMLR 2026 / `eeg2026` as `ShortIntervalTask`),
  [OpenNeuro ds004579](https://openneuro.org/datasets/ds004579), *Interval Timing Task*.
- **Benchmark dimensions:** train `(1660, 63, 2750)`, test `(1120, 63, 2750)`;
  2 classes, 139 subjects, 500 Hz (5.5 s per case).
- **Derivation:** Parkinson's disease versus control using the 3 s self-timed
  button-hold condition (`shared_cohort="iowa_parkinsons"`). Shares the underlying
  University of Iowa PD/control cohort with [ParkinsonsRestIowa](#parkinsonsrestiowa-eegdash-diagnostic-addition)
  (`OpenNeuro ds004584`, distinct eyes-open resting-state recordings across 149
  subjects) and archived [LongIntervalTask](#longintervaltask) (the 7 s condition
  from the same `ds004579` release).
- **Paper:** Singh et al. (2023), [Evoked mid-frontal activity predicts cognitive
  dysfunction in Parkinson's disease](https://jnnp.bmj.com/content/94/11/945),
  JNNP 94, 945-953. See [LongIntervalTask](#longintervaltask) for source metadata.

## ImaginedSitStand

- **Original source / other names:** Triana-Guzman et al.,
  [OpenNeuro ds005342](https://openneuro.org/datasets/ds005342), *EEG data offline
  and online during motor imagery for standing and sitting* (published in DMLR 2026 / `eeg2026` as `SitStand`).
- **Benchmark dimensions:** train `(3200, 17, 1250)`, test `(3200, 17, 1250)`;
  4 classes, 32 subjects, 250 Hz.
- **Derivation / caveat:** seated/standing idle states and imagined sit-to-stand /
  stand-to-sit movements; 5 s windows starting 200 ms before stimulus. The benchmark
  reports retaining 50 cases per class per participant. The source paper describes
  45 offline trials per class plus online trials; exact phase selection needs
  confirmation, and these labels should not all be described as executed movements.
- **Paper:** Triana-Guzman et al. (2022), [Decoding EEG rhythms offline and online
  during motor imagery for standing and sitting based on a brain-computer
  interface](https://doi.org/10.3389/fninf.2022.961089), Frontiers in Neuroinformatics
  16, 961089; linked by the [original dataset metadata](https://raw.githubusercontent.com/OpenNeuroDatasets/ds005342/master/dataset_description.json).

## Sleep

- **Original source / other names:** Sleep-EDF, distributed by
  [PhysioNet as Sleep-EDF Expanded](https://physionet.org/content/sleep-edfx/),
  via the processed EEG sleep-staging data in
  [TF-C](https://github.com/mims-harvard/TFC-pretraining) as **SleepEEG**
  ([processed Figshare release, version 1](https://figshare.com/ndownloader/articles/19930178/versions/1)).
  TF-C links Sleep-EDF Expanded v1.0.0; exact selected records remain to be pinned down.
- **Benchmark dimensions:** train `(2394, 1, 178)`, test `(1205, 1, 178)`;
  5 classes, 82 subjects reported, 100 Hz.
- **Derivation / caveat:** the benchmark describes 153 whole-night recordings,
  segmented into non-overlapping windows labelled W, N1, N2, N3 or REM. Its
  178-point length implies 1.78 s, so the relationship to conventional 30 s sleep
  epochs needs verification in the intermediate TF-C and benchmark files. TF-C's
  README instead reports 200-point windows and 371,055 examples, so it does not
  explain the benchmark's 3,599 cases of length 178.
- **Papers:** Zhang et al. (2022), [Time-Frequency Consistency](https://arxiv.org/abs/2206.08496),
  for the intermediate classification data; Kemp et al. (2000), *Analysis of a
  sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the
  EEG*, IEEE TBME 47(9), 1185-1194
  ([publisher](https://ieeexplore.ieee.org/document/867928/)), requested by PhysioNet.

## SongFamiliarity

- **Original source / other names:** Girard, Bishop and Hassall (2025),
  [OpenNeuro ds005876](https://openneuro.org/datasets/ds005876), *Song Familiarity*.
- **Benchmark dimensions:** train `(700, 32, 3000)`, test `(750, 32, 3000)`;
  2 classes, 29 subjects, 1000 Hz.
- **Derivation:** first 50 songs per participant; 3 s windows just before the
  familiarity button press. Labels indicate correct versus incorrect song
  identification from four options, rather than simply whether familiarity was reported.
- **References:** Girard et al. (2025) dataset citation in the benchmark paper.
  The [source metadata](https://raw.githubusercontent.com/OpenNeuroDatasets/ds005876/master/dataset_description.json)
  supplies no associated paper in `ReferencesAndLinks`; no separate acquisition
  paper was established in this audit.

## VisualSpeech

- **Original source / other names:** Nieto et al.,
  [OpenNeuro ds003626 v2.1.0](https://openneuro.org/datasets/ds003626/versions/2.1.0),
  *Inner Speech* / *Thinking out loud*, visual-imagery condition.
- **Benchmark dimensions:** train `(250, 128, 3584)`, test `(200, 128, 3584)`;
  4 classes, 9 subjects, 1024 Hz.
- **Derivation:** visualising a circle moving up/down/left/right; this condition
  is visual imagery despite the benchmark name. Same 3.5 s windows and unresolved
  trial/subject selection as [InnerSpeech](#innerspeech).
- **Paper:** Nieto et al. (2022), [Thinking out loud](https://doi.org/10.1038/s41597-022-01147-2),
  Scientific Data 9, 52; 2021 dataset release cited by the benchmark.

## Outstanding provenance checks

- Identify original releases and acquisition citations for ButtonPress,
  FeedbackButton, FibroLiverpool and FibroUEA.
- Pin the exact original release versions and conversion scripts used to produce
  the benchmark files; a link to a current collection alone does not establish this.
- Reconcile Sleep length, EpilepticSeizures
  frequency, FaceDetection channel/window selection, and the subject/trial counts
  flagged above against actual files and subject-index metadata.
- Audit the inherited splits before applying a blanket subject/session-disjoint
  guarantee: TF-C explicitly cannot guarantee recording-disjoint splits for
  Epilepsy, and the SCP source descriptions provide exceptions to the
  simpler recording-day interpretation. No metadata or evaluation code has been
  changed as part of this documentation audit.

## Three additional classification problems

These bring the local collection to 33 problems; the paper's benchmark and its
30 results remain as published. The additions use pinned OpenEEGBench
preparations: original training and validation are concatenated in order, and
the original test partition is retained. Full channel orders, labels, counts,
preprocessing and sidecar details are in [Additional EEG datasets](additional-datasets.md).

| Local problem | Task and dimensions (train; test) | Original source / paper | Other names and processed source |
|---|---|---|---|
| MentalArithmetic | Mental arithmetic vs rest; `(1515, 19, 1000)`; `(192, 19, 1000)` | PhysioNet EEGmat; Zyma et al. (2019), [DOI 10.3390/data4010014](https://doi.org/10.3390/data4010014) | EEGMAT; `braindecode/arithmetic_zyma2019` |
| ImaginedCommands | Five imagined commands; `(5250, 64, 600)`; `(750, 64, 600)` | 2020 International BCI Competition Track 3; Jeong et al. (2022), [DOI 10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300) | `bcic2020-3`, NEMAR `nm000113`; `braindecode/bcic2020-3` |
| ChildhoodSeizures | Seizure vs background; `(34045, 17, 2000)`; `(2140, 17, 2000)` | CHB-MIT Scalp EEG Database; Guttag (2010), Shoeb (2009) | CHB-MIT, `chbmit`; `braindecode/chbmit` |

All are at 200 Hz. MentalArithmetic is the retained local preparation of the
PhysioNet EEGmat collection. A previous local EEGMAT-format export of the same
recordings was removed to avoid keeping two preparations of one source
collection. ImaginedCommands uses a within-subject run split. The
ChildhoodSeizures channels are renamed bipolar derivations; they are not
monopolar electrode locations. Each relationship and limitation is described
below.

### MentalArithmetic

- **Original source / other names:** Zyma et al.,
  [EEG During Mental Arithmetic Tasks](https://physionet.org/content/eegmat/1.0.0/),
  EEGmat / EEGMAT / OpenEEGBench Arithmetic. Original frequency 500 Hz.
- **Local dimensions:** train `(1515, 19, 1000)`, test `(192, 19, 1000)`;
  2 classes, 36 participants, 200 Hz, five-second windows.
- **Origin relationship:** This is derived from the same PhysioNet EEGmat
  recordings as the former local EEGMAT export (500 Hz/two-second windows,
  different split and selection). That duplicate local export was removed; the
  retained folder is `D:/Data/EEG/MentalArithmetic/`.
- **Paper / licence:** Zyma et al. (2019), *Electroencephalograms during Mental
  Arithmetic Task Performance*, Data 4(1), 14
  ([DOI](https://doi.org/10.3390/data4010014)); source data ODC-By-1.0.

### ImaginedCommands

- **Original source / other names:** [2020 International BCI Competition](https://osf.io/pq7vb/),
  Track 3 imagined speech; `bcic2020-3`, NEMAR `nm000113`. Source 256 Hz.
- **Local dimensions:** train `(5250, 64, 600)`, test `(750, 64, 600)`;
  5 classes, 15 participants, 200 Hz, three-second trials.
- **Derivation / split:** resampled preprocessed trials; run 00 plus run 01 forms
  training, run 02 forms test. All subjects intentionally occur on both sides;
  this is not subject-independent classification. Local folder
  `D:/Data/EEG/ImaginedCommands/`.
- **Paper / licence:** Jeong et al. (2022), *2020 International brain-computer
  interface competition: A review*, Frontiers in Human Neuroscience 16, 898300
  ([DOI](https://doi.org/10.3389/fnhum.2022.898300)); original OSF data CC BY 4.0.

### ChildhoodSeizures

- **Original source / other names:** [CHB-MIT Scalp EEG Database](https://physionet.org/content/chbmit/1.0.0/),
  Children's Hospital Boston/MIT; `chbmit`. Source 256 Hz.
- **Local dimensions:** train `(34045, 17, 2000)`, test `(2140, 17, 2000)`;
  2 classes, 22 known people represented by 23 case IDs, 200 Hz.
- **Derivation / split:** ten-second windows of 17 selected bipolar derivations.
  Distributed electrode-like names are renamings, not monopolar sensor positions;
  original pairs are retained in sidecars. Train IDs chb01-chb21, test chb22/chb23;
  chb01/chb21 represent one person, both in training. The fixed protocol omits
  chb24. Local folder `D:/Data/EEG/ChildhoodSeizures/`.
- **References / licence:** Guttag (2010), dataset DOI
  [10.13026/C2K01R](https://doi.org/10.13026/C2K01R); Shoeb (2009), *Application
  of Machine Learning to Epileptic Seizure Onset Detection and Treatment*, MIT
  PhD thesis. Source data ODC-By-1.0.

### MatchWords

- **Original source / other names:** [Auditory single word recognition in MEG](https://openneuro.org/datasets/ds004276/versions/1.0.0), OpenNeuro `ds004276` v1.0.0. The archive name `MatchWords` refers to the semantic relatedness judgement task; the cases are MEG epochs, not EEG.
- **Local dimensions:** train and test each contain 360 cases of 156 channels by 1,500 timepoints (1.5 seconds at 1,000 Hz), with 180 `No` and 180 `Yes` labels per split. The data are in `D:/Data/EEG/MatchWords/`.
- **Local correction:** Original axis 55 was constant in all 720 cases and has been removed. Retained values were multiplied by 1e15 (T to fT) using float64. Source channel tables retain the original 157 sensors; current sidecars identify the 156 retained axes. See [local corrections](local-data-corrections.md).
- **Subjects and channels:** The source lists 18 participants (`sub-001`â€“`sub-018`) and provides 157 axial gradiometer channels, `MEG 001`â€“`MEG 157`, in the same order for every participant. `MEG 056` is marked bad for all participants. The source order and count are recorded in the sidecars. The `.ts` files have no per-case participant IDs or sensor names, so participant-to-case mapping and direct proof of the local array channel order are unavailable; the channel order is therefore a source-based correspondence, not independently verified against the exported arrays.
- **Labels / task:** `Yes` and `No` denote semantic relatedness responses to written probes following auditory words. They do not describe imagined movement or a spoken yes/no response.
- **Paper / licence:** Gaston, Brodbeck, Phillips & Lau, *Auditory Word Comprehension Is Less Incremental in Isolated Words*, Neurobiology of Language 4(1), 29â€“52 ([DOI](https://doi.org/10.1162/nol_a_00084)). The OpenNeuro v1.0.0 dataset declares CC0.

### Excluded: Depression (MDDMumtaz2016)

- **Original source / other names:** Mumtaz (2016), *MDD Patients and Healthy
  Controls EEG Data (New)*, [Figshare v2](https://doi.org/10.6084/m9.figshare.4244171.v2);
  `mdd_mumtaz2016`, NEMAR `nm000114`. Source-reported 256 Hz.
- **Audited source dimensions (removed):** train `(8300, 19, 1000)`, test `(6443, 19, 1000)`;
  2 classes, 64 subject IDs, 200 Hz, five-second windows.
- **Quality / location:** 121 distinct P300 windows repeat across different
  source subject IDs, affecting 726 train and 484 test cases. This was independently
  verified in the pinned processed source before conversion. The prepared signal arrays and quarantined `.ts` export have been deleted,
  and this dataset is excluded from download/export choices. Only diagnostic
  reports remain. See the [upstream issue draft](issues/mdd-duplicate-windows.md).
- **Paper / licence:** Mumtaz et al. (2017), *Electroencephalogram (EEG)-based
  computer-aided technique to diagnose major depressive disorder (MDD)*,
  Biomedical Signal Processing and Control 31, 108-115
  ([DOI](https://doi.org/10.1016/j.bspc.2016.07.006)); original Figshare data CC BY 4.0.

### FlickerSymbols

- **Original source / other names:** Wang2016, Tsinghua SSVEP Benchmark, Wang/Chen/Gao/Gao 40-target speller; paper DOI [10.1109/TNSRE.2016.2627556](https://doi.org/10.1109/TNSRE.2016.2627556). Source signals: pinned Zenodo record 14865172 MATLAB files, all 35 participants. NEMAR nm000126 is a 34-participant derivative and is not substituted.
- **Local dimensions:** train `(6240, 64, 1500)`, test `(2160, 64, 1500)`; 40 classes, 35 subjects, one documented session and six blocks per subject, 250 Hz (1000 Hz acquisition). Subject-disjoint split balances experience groups; no validation split.
- **Task / processing:** attended visual target identity, original labels 1?40 with source frequency/phase mapping. Full six-second native epochs, microvolt numeric scale, exact float64 decimal export; no added numerical preprocessing. Original source .loc defines array sensor order; CB1/CB2 and polar positions are preserved. Original continuous offsets and within-block chronology remain unavailable.
- **Licence / report:** CC BY 4.0 declared by the Zenodo data release and NEMAR. Original lab README lacks an explicit grant; redistribution applicability remains a release-review item. See [complete provenance, split and validation](flicker-symbols-preparation.md).

### Compact MOABB source collections

These six new preparations have subject IDs on every case. The
[complete source/processing report](small-moabb-preparations.md),
[source lock](small-moabb-source-lock.json) and
[measured validation results](small-moabb-local-results.json) support source-origin comparisons.

| Archive name | Original source and aliases | Current TRAIN / TEST shapes | Classes; Hz | Original reference |
|---|---|---|---|---|
| FlickerTargets | Nakanishi2015; author repository `mnakanishi/12JFPM_SSVEP`, revision `2d4e281a430b4676f75c9270db839e963f172da5` | `(1440,8,1114)` / `(360,8,1114)` | 12; 256 | Nakanishi et al. (2015), [10.1371/journal.pone.0140703](https://doi.org/10.1371/journal.pone.0140703) |
| ImaginedHandSides | BCI Competition IV 2b; Graz dataset B; BNCI2014_004 / 004-2014 | `(3680,3,1125)` / `(2840,3,1125)` | 2; 250 | Leeb et al. (2007), [10.1109/TNSRE.2007.906956](https://doi.org/10.1109/TNSRE.2007.906956) |
| SpellerFlashes | BNCI2015_003 / 003-2015; Guger2009 visual P300 speller | `(12600,8,205)` / `(12600,8,205)` | 2; 256 | Guger et al. (2009), [10.1016/j.neulet.2009.06.045](https://doi.org/10.1016/j.neulet.2009.06.045) |
| ImaginedHandsFeet | Zhou2016; original Figshare `2061654`; actual pinned EDF/BIDS source Zenodo `16534752` | `(1365,13,1250)` / `(435,13,1250)` | 3; 250 | Zhou et al. (2016), [10.1371/journal.pone.0162657](https://doi.org/10.1371/journal.pone.0162657) |
| ALSAttention | BNCI2014_008 / 008-2014; Riccio2013 ALS P300 speller | `(14400,8,256)` / `(19200,8,256)` | 2; 256 | Riccio et al. (2013), [10.3389/fnhum.2013.00732](https://doi.org/10.3389/fnhum.2013.00732) |
| WirelessFlicker | MAMEM3; MAMEM EEG SSVEP Dataset III; original Figshare `3413851` version 3 | `(1000,14,640)` / `(375,14,640)` | 5; 128 | Nikolopoulos, original data [10.6084/m9.figshare.3413851.v3](https://doi.org/10.6084/m9.figshare.3413851.v3) |

BCI IV 2b is a separate recording collection from our BCI IV 2a
ImaginedHandFeetTongue preparation. Its bipolar derivations are not a
three-channel subset view of our 22-channel IV 2a arrays. Likewise, shared
left/right imagery labels do not make it a view of Weibo2014. Nakanishi2015 and
Wang2016 are separately documented 12- and 40-target studies. MAMEM3 is a
separate experiment from MAMEM1/2, neither of which is prepared here; retain
the common MAMEM source-family identifier if those are added later.

ImaginedHandsFeet retains all distributed cases but removes original Fp2
(index 1) globally after three saturated constant test windows; its original
source has 14 channels. All arrays use microvolt numeric scale and exact
float64 decimal representation. Original source files, source electrode lists,
selection mappings and missing-metadata flags accompany the exports.

For source checks, compare original accessions, source-file hashes, participant,
session/run, event/tensor indices, labels and window bounds. Matching task names
or dimensions alone are insufficient. Local case hashes refer to the retained,
unit-documented signal arrays, which can differ from another preparation of
the same underlying recordings.


## WalkingTargets (BCIComp2020WalkingERP)

Original [OSF pq7vb](https://osf.io/pq7vb/), 2020 International BCI Competition Track 5 / Data Set-E, alias BCIComp2020WalkingERP; pinned loader also declares NEMAR mirror nm000184. Classify visual target/non-target during treadmill walking; distinct task from ImaginedCommands (Track 3). Jeong et al. (2022), [review DOI 10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300); this is a paper DOI, not an established dataset DOI. Original data CC BY 4.0, verified through original OSF licence API.

TRAIN `(3600,42,100)`, TEST `(900,42,100)`, 100 Hz, two classes, 15 participants shared intentionally under official temporal partitioning. Merge original training and validation; preserve test. Source 56 inputs include 46 EEG; exclude EOG/IMU and remove four globally flat ear sensors L1/L2/R1/R4. Exact ordered sensor names, native indices, source epochs and original partitions accompany arrays. Original physical units are not explicit: microvolt interpretation is inferred and numbers unchanged. Original continuous offsets/session/run IDs and ear reference remain unknown. Repeated standing calibration is not another classification dataset. See [full provenance, labels, source lock and metadata completeness](walking-targets-preparation.md).


## SymbolAttention (Chailloux2020)

- **Original source:** OpenNeuro `ds003190` v1.0.1, [data DOI 10.18112/openneuro.ds003190.v1.0.1](https://doi.org/10.18112/openneuro.ds003190.v1.0.1), Git `153d0a1633adbf7d079eeabc866a2ad727bcff46`. Original dataset CC0, verified in its own licence and description.
- **Aliases:** Chailloux2020; Single-Option P300-BCI; *Assesment of the visual stimuli properties in P300 paradigm*. Pinned loader raw mirror `on003190`; NEMAR `nm000262` is a derivative of this source, not another study.
- **Task/dimensions:** attended target versus non-target symbols; TRAIN `(521259,8,256)`, TEST `(175180,8,256)`, 256 Hz, 19 participants / 56 available sessions / 381 included recordings. Whole people split 14/5, no shared subjects. Native EEG order FZ,Cz,P3,PZ,P4,PO7,PO8,Oz; Timestamp excluded. Numeric values unchanged; physical microvolt units inferred.
- **Reference:** Chailloux Peguero, Mendoza-Montoya and Antelis (2020), [paper DOI 10.3390/s20247198](https://doi.org/10.3390/s20247198).
- **Source caveats:** one exact copied recording excluded after waveform/event verification; two no-flash placeholders and 179 unlabelled flashes excluded. BIDS sensor types/units are incomplete; sample fields are one-based and native timestamps already lose float32 precision. [Full source identity, exclusions, metadata and pinned files](symbol-attention-preparation.md).

## ArmCoordination (Kueper2024)

- **Original source / aliases:** Kueper2024; *EEG dataset of unilateral and bilateral movement executions*, [Zenodo 10229480 / data DOI](https://doi.org/10.5281/zenodo.10229480). Original CC BY 4.0 data grant; publisher file hash pinned. Different source from Ofner2017/ArmMovements.
- **Task/dimensions:** executed right-arm-only versus both-arm reaching; TRAIN `(1498,64,1500)`, TEST `(505,64,1500)`, 500 Hz, 8 healthy participants / 49 recordings. Subject-disjoint 6/2 split. Native 64 EEG labels/order retained; three accelerometers excluded. Explicit microvolt resolution is applied after float64 casting.
- **Reference:** Kueper, Kim and Kirchner (2024), Scientific Reports 14:16690, [paper DOI 10.1038/s41598-024-65910-8](https://doi.org/10.1038/s41598-024-65910-8).
- **Source caveats:** 2,003 native movement onsets exceed nominal trial counts; retain all with source flags rather than invent valid-trial repairs. Marker keys repeat, so line ordinals/sample positions are retained. XP01 set4 continues set3. Hardware/software filter tables differ; both are preserved. This condition task differs from the paper's movement-versus-rest classifiers. [Full provenance, participant metadata, exact sensor order, flags and preprocessing](arm-coordination-preparation.md).


## ImaginedHandGestures (MOVING2024)

- **Original source/aliases:** MOVING; MOVING2024; EEG/virtual-glove hand tracking,
  [data DOI10.5281/zenodo.12804784](https://doi.org/10.5281/zenodo.12804784), v1,
  publisher-checksummed `edf.rar`. Original-host CC BY4.0; glove archive unnecessary.
- **Task/dimensions:** three imagined right-hand actions plus rest; TRAIN
  `(382,17,3000)`, TEST `(143,17,3000)`,500Hz,11 participants. EEG order, scale,
  source markers, file/date/subject and sample intervals retained. Assigned sole
  session/run IDs distinguished from embedded metadata. Reference/individual
  positions unknown. Whole subjects01-08/09-11; no shared people or cases.
- **Recording relationship:** imagination/execution intervals share each original
  acquisition and rest segments. This entry contains MI plus rest only; a later
  execution view must not be counted as wholly independent recordings.
- **Reference/caveats:** Mattei et al.(2024),
  [10.3390/s24165207](https://doi.org/10.3390/s24165207). Fixed task ordering;
  three absent source markers,15 globally flat EEG sensors removed. Native EDF
  calibrated volts cast float64 before multiplying1e6. No other numerical
  processing. [Complete metadata and source lock](compact-imagery-preparation.md).

## ImaginedArmTasks (Zhang2017)

- **Original source/aliases:** Zhang2017; KI; elbow-centred kinesthetic motor
  imagery, [data DOI10.6084/m9.figshare.5579461.v1](https://doi.org/10.6084/m9.figshare.5579461.v1),
  `KI.rar`,180 native BCI2000 files. Original-host CC BY4.0.
- **Task/dimensions:** nine imagined upper-limb tasks plus rest; TRAIN
  `(3240,17,3960)`, TEST `(1080,17,3960)`,1000Hz,12 participants,15 runs each,
  H1-H9/H10-H12 subject split. Native source IDs, stimulus code/caption matrix,
  run/session, sample bounds, storage times and gain/offset retained. Source
  column ordering preserved without hemisphere flip. Paper Table2 demographics
  retain H01-style published IDs alongside H1-style original directory IDs.
- **Essential unresolved metadata:** no native electrode names in any header.
  source_column_00..16 are explicit ordinal identifiers; anatomical names/order
  correspondence unknown, no inferred EGI sensor labels or coordinates. Cz
  reference/COM ground are publication statements. Numeric validation does not
  resolve these anatomical metadata gaps; the dataset is flagged accordingly.
- **Reference/caveats:** Zhang, Yong and Menon(2017),
  [10.1371/journal.pone.0188293](https://doi.org/10.1371/journal.pone.0188293).
  Three cues last3960 samples; all others4000. Crop first3960 consistently;
  exclude one40-sample initial state fragment in H6run01. Actual4320 complete
  intervals take precedence over inconsistent nominal counts. Calibration
  `(raw-offset)*gain` follows explicit BCI2000 header values after float64 casting.
  [Complete metadata, flags and reproducibility](compact-imagery-preparation.md).

## MIMED / ImaginedHandsTrunk: full preparation stopped

Original [Mendeley zs25xxjkm9 v3](https://doi.org/10.17632/zs25xxjkm9.3), CC BY4.0;
Wirawan et al.(2024), [paper10.1016/j.dib.2024.110833](https://doi.org/10.1016/j.dib.2024.110833).
The30-person,14-channel,128Hz imagery archive contains85cross-ID exact duplicate
window pairs. Seven participant pairs share all12 selected cases and their
complete block arrays. A further P05 stand/sit versus P06 right-hand crop has
conflicting classes. None are flatlines. The complete-source export was stopped;
no final dataset or registry entry added, no identity/class guessed. A14-person
unimplicated subset would require explicit scope selection. See the
[native audit](mimed-native-quality-audit.json) and
[local reproduction/issue draft](issues/mimed-cross-participant-copies.md).


## NeuroTUM: ImaginedRightHandFeetRest / ImaginedLeftRightHandRest

**Benchmark status:** moved to `excluded_archive` as single-subject (`N = 1`) protocols and replaced in `by_type("MI")` by multi-subject `ImaginedLimbActions` (`ds004022`) and `ImaginedArmGraspElbow` (`Zenodo 18967205`).

Original [Zenodo18087806 v1.0.0](https://doi.org/10.5281/zenodo.18087806), aliases
NeuroTUMBCI2025/neuroTUM-BCI Cybathlon. Original CC BY4.0 verified; software/paper
licences are separate. Reference Tscherniak et al.,
[10.48550/arXiv.2511.23384](https://doi.org/10.48550/arXiv.2511.23384).

- **P1 / ImaginedRightHandFeetRest:** rest/right-hand/legs imagination, one
  tetraplegic person, five sessions;150/40cases,24channels x750points,250Hz.
  NativeS1-S4train,S5test. Original YAML maps left arrow to LEGS MI, not left hand.
- **P2 / ImaginedLeftRightHandRest:** rest/left-hand/right-hand imagination, one
  healthy person, three sessions;480/240cases,24x750,250Hz. S1-S2train,S3test.
- These are **one study, two individual classification problems**, distinct
  recordings, no cross-person copied cases found. Intentional within-person
  transfer, not unseen-person evaluation. Exact source files/samples/marker IDs
  and exception reason retained. Original source files have no official split.
- Native24channel labels/order/EEG type and capXYZ descriptors recovered from XDF,
  retaining actual case. XYZ physical units/frame/measurement status and reference
  unknown; no guessed montage. Presumed microvolt numeric values cast float64
  unchanged. Native shared-host timestamp alignment with no clock fit/dejitter,
  no filtering/resampling/rereferencing. P1S3coincident empty markers preserved.

Full [source pins, mappings, metadata and validation](neurotum-preparation.md).
These files are now under D:/Data/EEG following checksum-verified relocation.
Their original C:/Temp conversion did not access D: while it was offline.

## ImaginedHandFootActions (MILimbEEG)

Original [Mendeley x8psbz3f6x v2](https://doi.org/10.17632/x8psbz3f6x.2), alias
MILimbEEG motor imagery only. Original CC BY4.0 data grant. Asanza et al.(2023),
[10.1016/j.dib.2023.109540](https://doi.org/10.1016/j.dib.2023.109540).
Source combines execution M and imagination I; this entry uses **I only**,
including original baseline/rest classes, not a diagnostic view of annotations.

Eight original classes,60 people,125Hz,500points; TRAIN `(2727,11,500)`, TEST
`(930,11,500)`, S1-S45/S46-S60whole-subject split. Original16numbered CSV columns
map through the author's indexed electrode graphic; no unverified standard
montage. Explicit source microvolt units preserved, no scale/filter/resample
change. Original sample index verified0..499; offsets within continuous records
and session visits unknown. R1 is native repetition. Participant annotation
tokens are uncorrected source strings; ages/height units not guessed.

The original3719I epochs include31copied rest pairs across S1/S2. All62 ambiguous
copies are excluded, no guessed owner retained. Source S22I2trial5 missing;
five globally flat sensors removed: F4,FC1,Cz,CP1,T8. Final remaining order
FC5,F3,Fz,FC6,FC2,T7,CP5,C3,CP2,C4,CP6. All exclusions/hashes/case accounting
and missing metadata are explicit. Original source CSVs preserved under D:/Data/EEGSources/MILimbEEG;
only admitted classification arrays reflect the changes. This is one source
study, not separate new studies for each limb/rest/clinical label.
[Full source identity, audit and output validation](milimb-preparation.md).


## ImaginedHandsRobot (Farabbi2020)

Original *Motor-Imagery EEG Dataset During Robot-Arm Control*,
[Zenodo5882500 v1](https://doi.org/10.5281/zenodo.5882500), CC BY4.0 original-data
grant; related Farabbi thesis [10589/164451](https://hdl.handle.net/10589/164451).
Aliases Farabbi2020. Twelve participants, three days each, left/right-hand
imagery with robot feedback.144MIrecordings,36sessions. TRAIN/TEST each
`(2880,32,1000)` at250Hz, original training/online phases; people and sessions
intentionally shared. Not independent-person or strictly chronological evaluation.
Native calibrated EEG converted volts to microvolts in float64; exact channel
order supplied by indexed original chanlocs.locs, not generic GDF ChannelN labels
alone. Author polar positions retained; reference/ground and measured individual
geometry unknown. No extra DSP, no removed EEG sensors, no exact duplicates.
[Complete recovery and source locks](imagined-hands-robot-preparation.md).


## ImaginedGrasps (BCI Competition2020 Track4)

Original [OSFpq7vb Track4](https://osf.io/pq7vb/), original CC BY4.0 project grant,
49pinned files5.811GB; no separately established dataset DOI. Aliases
BCIComp2020UpperLimb,2020InternationalBCICompetitionTrack4. Reference Jeong
et al.(2022), [10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300).
Cylindrical/spherical/lumbrical grasp imagination,15people,45recordings over
three days/person. TRAIN `(4500,60,1000)`, TEST `(2250,60,1000)`,250Hz. Original
training then validation days merged, original test preserved; shared people
intentional. Native epo.x[1500:2500] is imagery0..3996ms; masked test-cue interval
is excluded. Names/order/montage from actual epo/mnt agree with organiser numbered
sensor table and across all45files. FCz reference,Fpz ground; coordinate
frame/units unspecified. Native numeric float64 scale unchanged, microvolt
interpretation inferred rather than proven. TrueLabel workbook supplies test
labels; root answer workbook is only a prediction template. No flat-channel
removals or exact duplicate cases. Continuous offset/interval overlap unknown.
Track3speech/Track5ERP are different recordings/tasks in the same project;
participant independence is not established.
[Full source lock, inconsistencies and recovered metadata](imagined-grasps-preparation.md).


## ImaginedHandsEmbodiment (Vagaja2023)

Left/right-hand imagination in VR after Embodied or Control priming;26people,
one visit and one retained MI recording per person. TRAIN `(798,32,4997)`,
TEST `(240,32,4997)`,500Hz. Original [Zenodo8086086 v1](https://doi.org/10.5281/zenodo.8086086),
CC BY4.0; Vagaja and Vourvopoulos(2023), *Electrophysiological Signals of
Embodiment and MI-BCI Training in VR*. Aliases Vagaja2023, NEMAR nm000292.
No separate paper DOI established. Rest/priming runs are excluded. Native32EEG
order, explicit microvolt calibration and header coordinate template retained;
2EMG/temperature/3ACC excluded. Native float32 counts cast to float64 before
physical calibration. Native DC/131Hz, notch off, software filters disabled;
no added DSP. Reference/ground identities and individual demographic mappings
unavailable. SUB31 stale header references explicitly linked to deposited
same-stem binary/marker files.

Common9.994second crop stays inside every native S10 end marker. Two imagery
trials crossing lost-sample markers excluded, yielding1038cases from1040cues;
all original markers/exclusions retained. First10numeric IDs per13-person
priming group TRAIN, remaining3/group TEST: no shared people. No flat EEG
removals or exact duplicate cases; full readback/metadata/aeon checks passed.
Same laboratory/hardware as Batista2022 does not prove shared recordings; its
future admission must compare native identities/dates/waveforms.
[Full provenance, memberships and recovery](imagined-hands-embodiment-preparation.md).


## ImaginedHandsHaptics (Batista2022)

TRAIN `(3083,32,2495)`, TEST `(1034,32,2495)`; two classes, 500 Hz.

Left/right-hand imagination with abstract, motor-observation, VR and haptic
feedback, pooled as one problem. Twenty original participants, one native
session each, 99 imagery recordings. Executed-movement ME controls excluded.
Keep actual source cues: 4,127 cues become 4,117 cases after ten unusable
timing/discontinuity trials are excluded. The common safe crop is 2,495 samples
at 500 Hz. Native 32 EEG names/order and explicit microvolt calibration retained;
float32 digital samples calibrated in float64, no added DSP. Auxiliary labels
vary without changing EEG order; generic roles and missing geometry stay unknown.
Native main/pilot IDs remain distinct. Whole-subject 15/5-person split balances
pilot/main cohorts. No exact recording or cue-prefix matches with
ImaginedHandsEmbodiment; this does not establish cross-study participant identity.
Original [Zenodo 7664069 v1](https://doi.org/10.5281/zenodo.7664069), CC BY 4.0;
Batista et al. (2022), *Physiological Signals During Motor Imagery Brain-Computer
Interface Training Using Virtual Reality and Haptics*. MOABB alias Batista2022;
declared NEMAR view nm000318 is not another independent dataset.

No EEG sensors removed or exact duplicate cases found; full readback, metadata,
sensor-order and aeon compatibility checks passed.
[Complete recovery, source pins and metadata limitations](mi-next-three-preparation.md).


## ImaginedAnkleRest (PoloHortiguela2025)

TRAIN `(264,28,1000)`, TEST `(132,28,1000)`; two classes, 250 Hz.

Imagined dominant-ankle dorsal/plantar flexion versus relaxation, six people,
one original S1 visit each. STATIC/MOTION exoskeleton conditions are pooled,
not counted as separate visits or problems. Original 132 repetition files each
supply two relaxation windows and one imagery window: first four seconds of
each native labelled phase, 396 cases. Initial settling/audio/return phases
excluded. Native 28 EEG labels/order, 250 Hz, raw float64 numbers and configured
2D layout retained; four EOG and three inertial channels excluded. Microvolt
interpretation inferred; explicit physical units, reference/ground and coordinate
units/frame were not recovered. No added DSP or supplied processed blocks used.
Whole-subject release B01–B04 TRAIN, B05–B06 TEST. Release B06 internally identifies
B07; preserve both IDs with the verified one-to-one mapping.
Original [Zenodo 14672334 v1](https://doi.org/10.5281/zenodo.14672334), CC BY 4.0;
Polo-Hortiguela et al. (2025), *EEG Signal Dataset During Dorsiflexion and Plantar
Flexion Movements*. MOABB alias PoloHortiguela2025, declared NEMAR view nm000302.

No EEG sensors removed or exact duplicate cases found; full readback, metadata,
sensor-order and aeon compatibility checks passed.
[Complete recovery, source pins and metadata limitations](mi-next-three-preparation.md).


## ImaginedHandsFeedback (Leeuwis2021)

TRAIN `(6560,16,1250)`, TEST `(2240,16,1250)`; two classes, 250 Hz.

Left/right-hand imagination by 55 novice BCI users, one visit and four runs
per person: calibration plus three feedback runs, 8,800 cases. Original
non-contiguous subject IDs 7–67 and native 16 EEG column order retained. Locate
actual zero time at epoch index 749 and keep 1,250 samples, 0–4.996 seconds,
at 250 Hz. Native decimal values parsed as round-trip float64 and unchanged;
microvolt interpretation inferred. Original report/paper documents right-earlobe
reference and AFz ground; individual positions and continuous offsets unknown.
Paper filtering protocol retained separately from uncertain exact CSV filtering
history; no added DSP. Whole-subject first 41 numeric native IDs TRAIN, remaining
14 TEST, pooling original calibration/feedback phases. Individual questionnaire
metadata mapped by ppnr: 55 rows, 36 Female/19 Male; the report's 57-person totals
are inconsistent. Irregular Subject40 filenames and pinned file IDs preserved.
Original [DataverseNL 10.34894/Z7ZVOD v1.0](https://doi.org/10.34894/Z7ZVOD),
version ID 3733, CC BY 4.0; Leeuwis, Paas and Alimardani (2021), *Psychological
and Cognitive Factors in Motor Imagery Brain Computer Interfaces*.
Related [Frontiers paper](https://doi.org/10.3389/fnhum.2021.634748).
MOABB alias Leeuwis2021, declared NEMAR view nm000327.

No EEG sensors removed or exact duplicate cases found; full readback, metadata,
sensor-order and aeon compatibility checks passed.
[Complete recovery, source pins and metadata limitations](mi-next-three-preparation.md).
## Daly2020 / OpenNeuro ds002720: reviewed cross-subject duplicate

On 9 November 2026, original `sub-09/eeg/sub-09_task-run10_eeg.edf` and
`sub-15/eeg/sub-15_task-run10_eeg.edf` were confirmed to identify the same
Git-annex object and have identical complete-file SHA256, with identical event
tables. Native headers do not establish the true participant. The derived
conversion excludes both ambiguous run-10 copies, retaining other eligible runs
of both subjects, and re-audits all retained cases. Original sources are kept.
This prevents copied recordings entering TRAIN under09 and TEST under15.
See [investigation and reporting route](daly-duplication-investigation.md),
[machine-readable evidence](daly-cross-subject-duplicate-audit.json) and
[ready-to-paste issue draft](daly-duplication-issue-draft.md). The user reported the issue to OpenNeuro on 9 November 2026. Corrected full conversion passed: 1,698 TRAIN / 643 TEST, 18 subjects, 19 EEG channels, 20,000 samples at 1,000 Hz; no duplicate retained cases or shared subjects.


## Further motor imagery source identities
### ImaginedHandsOnline

Original/source aliases: **Pan2025**. [10.7910/DVN/GH74ZG](https://doi.org/10.7910/DVN/GH74ZG); Pan(2025), Cross-Session Motor Imagery EEG dataset; related Pan et al.(2023), DOI10.1088/1741-2552/ad0a01. Data grant: CC0-1.0. Revision: Harvard Dataverse 10.7910/DVN/GH74ZG; publisher DataCite metadata version 1.0; immutable numeric datafile IDs and recorded content hashes (dataset-version API unavailable). 10 native participant IDs; 28 x 1000, 250 Hz, 2 classes, 2123/1519 TRAIN/TEST. Original session1 and session2 first30 trials TRAIN, remaining session2 trials TEST; intentional shared participants. Native numbers cast to float64; presumed microvolts according to pinned loader, physical unit not embedded. No added filtering, resampling, demeaning, baseline or reference. Native epoch/crop identity retained; original continuous offsets unavailable. Match original source file IDs/hashes and native case indices using [pan25 source lock](pan25-to-30-source-lock.json); repository aliases do not establish different recordings. Both complete Pan releases passed the [native waveform comparison](pan-full-native-identity-audit.json); participant identity across studies remains unestablished.

### ImaginedHandsCrossSession

Original/source aliases: **Pan2023**. [10.7910/DVN/251NOW](https://doi.org/10.7910/DVN/251NOW); Pan et al.(2023), DOI10.1088/1741-2552/ad0a01. Data grant: CC0-1.0. Revision: Harvard Dataverse 10.7910/DVN/251NOW; publisher DataCite metadata version 1.3; immutable numeric datafile IDs and recorded content hashes (dataset-version API unavailable). 14 native participant IDs; 28 x 1000, 250 Hz, 2 classes, 2400/960 TRAIN/TEST. Whole-subject original01-10 TRAIN,11-14 TEST. Native numbers cast to float64; presumed microvolts according to pinned loader, physical unit not embedded. No added filtering, resampling, demeaning, baseline or reference. Native epoch/crop identity retained; original continuous offsets unavailable. Match original source file IDs/hashes and native case indices using [pan23 source lock](pan23-to-30-source-lock.json); repository aliases do not establish different recordings. Both complete Pan releases passed the [native waveform comparison](pan-full-native-identity-audit.json); participant identity across studies remains unestablished.

### ImaginedHandPupils

Original/source aliases: **Rozado2015**. [10.7910/DVN/28932](https://doi.org/10.7910/DVN/28932); Rozado, Duenser and Gruen (2015), DOI10.1371/journal.pone.0121262. Data grant: CC0-1.0. Revision: Harvard Dataverse 10.7910/DVN/28932; publisher DataCite metadata version 2.2; immutable numeric datafile IDs and recorded content hashes (dataset-version API unavailable). 30 native participant IDs; 32 x 3072, 512 Hz, 2 classes, 1150/400 TRAIN/TEST. Whole-subject1-11 and16-26 TRAIN;12-15 and27-30 TEST. Explicit native XDF EEG microvolts cast to float64; select32 EEG by native type/order, exclude trigger/EX/AUX. Six seconds at nominal512Hz per cue. Raw common-host timestamps retained; no clock correction, interpolation, filter or reference change. Known noisy subjects retained with flags. Match original source file IDs/hashes and native case indices using [rozado source lock](rozado-to-30-source-lock.json); repository aliases do not establish different recordings.

### ImaginedHandsPhysiology

Original/source aliases: **Cho2017**. [10.5524/100295](https://doi.org/10.5524/100295); Cho, Ahn, Ahn, Kwon and Jun (2017), DOI10.1093/gigascience/gix034. Data grant: CC0-1.0. Revision: GigaDB10.5524/100295 release2017-05-05; exact publisher object MD5/size pins. 52 native participant IDs; 64 x 1536, 512 Hz, 2 classes, 7880/2640 TRAIN/TEST. Whole-subject01-39 TRAIN,40-52 TEST. Native class-array values cast to float64, presumed microvolts; actual imagery_event onsets define3-second crops. Original trial_sequence values order cases across classes. No mean removal, synthetic gaps or extra DSP. Native coordinates retained; no anatomical names embedded. Match original source file IDs/hashes and native case indices using [cho source lock](cho-to-30-source-lock.json); repository aliases do not establish different recordings.

### ImaginedHandMusicTempo

Original/source aliases: **Daly2020**. [10.18112/openneuro.ds002720.v1.0.1](https://doi.org/10.18112/openneuro.ds002720.v1.0.1); Daly et al., tempo-based brain-computer music interface data, OpenNeuro ds002720 v1.0.1, with original2014/2018 references in README. Data grant: CC-BY-4.0. Revision: OpenNeuro ds002720 v1.0.1; Git commit f704b13bed4383af66b6aef93faa18aeb336c0ca, original annex MD5/SHA256 identities verified then SHA256 recorded. 18 native participant IDs; 19 x 20000, 1000 Hz, 2 classes, 1698/643 TRAIN/TEST. Whole-subject01-13 TRAIN,14-18 TEST; all native labelled non-calibration runs retained. Original calibrated EDF volts multiplied by1e6 in float64; native BIDS event onsets define20-second cases. Both byte-identical09/15run10 copies excluded because true participant attribution is unresolved; all other unique complete runs retained and strictly audited for duplicates. No extra DSP. Original README CC BY4.0 and dataset_description CC0 discrepancy retained, conservative attribution terms. Match original source file IDs/hashes and native case indices using [daly source lock](daly-to-30-source-lock.json); repository aliases do not establish different recordings.

### AlzheimersAuditory: EEGDash diagnostic addition

Original source: [10.18112/openneuro.ds005048.v1.0.1](https://openneuro.org/datasets/ds005048/versions/1.0.1); aliases Lahijanian2024 / OpenNeuro ds005048 / EEGDash on005048, EEGDash `on005048`. Data licence CC0-1.0. Lahijanian et al.(2024), DOI10.1038/s41598-024-63727-z. Source revision: OpenNeuro ds005048 v1.0.1, Git 165a4d407983e5d7d42441ecc007caf6c98d3fad. Participant diagnosis classification during original40Hz auditory stimulation; Normal/MCI/AD, mild+moderate AD merged, unknown-group participants excluded. All complete4second windows within40second Stimulus events, rest excluded. Native250Hz float32 FDT numbers cast to float64; inferred microvolt format convention, no extra DSP. Distributed data already preprocessed; native history/reference/geometry and BIDS differences retained. See [clinical plan](eegdash-diagnosis-plan.md) and the source/manifest hashes in the prepared folder.

### ParkinsonsRestIowa: EEGDash diagnostic addition

Original source: [10.18112/openneuro.ds004584.v1.0.0](https://openneuro.org/datasets/ds004584/versions/1.0.0); aliases Singh et al./Iowa resting eyes-open / OpenNeuro ds004584, EEGDash `on004584`. Data licence CC0-1.0. Singh et al., DOI10.1101/2022.07.26.22278079. Source revision: OpenNeuro ds004584 v1.0.0, Git 261510fd9780d738a77fee52b906b3d56b69b74e. PD/control diagnostic groups from original participant GROUP; full source Rest recordings,4second windows at500Hz, no added DSP. Exact named sensor intersection across149source layouts; Resp and nonshared electrodes excluded explicitly. Native float32 FDT values castfloat64, interpreted as microvolts by EEGLAB convention; BIDS unit/type fields n/a. Source cohort related to existing Iowa interval-timing tasks, distinct rest recordings, not an independent participant study. See [clinical plan](eegdash-diagnosis-plan.md) and the source/manifest hashes in the prepared folder.

### ParkinsonsRestUCSD: EEGDash diagnostic addition

Original source: [10.18112/openneuro.ds002778.v1.0.5](https://openneuro.org/datasets/ds002778/versions/1.0.5); aliases UCSD / OpenNeuro ds002778 / EEGDash on002778, EEGDash `on002778`. Data licence CC0-1.0. Jackson et al.2019;10.1523/ENEURO.0151-19.2019; also Swann2015 and George2013 as requested in source README. Source revision: OpenNeuro ds002778 v1.0.5, Git 2890cbd8da62179735aae536a520008154630dd6. Clinically diagnosed PD OFF medication versus controls. Complete non-overlapping4s rest windows, native512Hz,32named scalp channels before flat review. ON medication sessions excluded to keep one acquisition condition and avoid mixing raw with2processed substitutions. Float64 calibrated microvolts; no new DSP. Original README explicitly discourages diagnostic ML on this31person cohort because of small test-group size and clinical heterogeneity; requests pre-publication author contact. User explicitly authorised inclusion9November2026. Benchmark preparation is not evidence of clinical diagnostic validity. See [clinical plan](eegdash-diagnosis-plan.md) and the source/manifest hashes in the prepared folder.

### ImaginedFingers: 30th scalp-EEG motor imagery problem

Original/source aliases: **Damm2026** / **OpenNeuro ds008446**. [10.18112/openneuro.ds008446.v1.0.1](https://doi.org/10.18112/openneuro.ds008446.v1.0.1); Damm, Jiang and Demosthenous (2026), *Random and Sequential Order Finger Motor Imagery*, University College London (EPSRC grant EP/S022139/1; UCL ethics 26907/001). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Source revision: OpenNeuro `ds008446` v1.0.1, Git commit `8d8448e2dcd731b251f2f3c85b98cce5847cb000`; MOABB adapter reference `moabb/datasets/damm2026.py` at commit `bed9f0fa1b9c4d3f71c7f2ddb22e4e44383211b5`. 20 participants (`sub-01`..`sub-20`), 4 BIDS EDF runs per participant (`task-random_run-01`, `task-random_run-02`, `task-sequential_run-01`, `task-sequential_run-02`); `60 x 3072` at `512 Hz` (`62` native scalp EEG channels minus `FT8` and `TP8`, which exhibited flat `std <= 1e-7 uV` trials in 9 and 80 retained cases respectively and were removed globally under the flat-sensor policy), 5 classes (`imagined_thumb`..`imagined_pinky_finger`, native codes `3..7` -> `1..5`), `4481 / 1500` TRAIN/TEST cases. Three source metadata quirks were verified and preserved: (1) BIDS `_events.tsv` `onset` values were divided by `512` twice (`sample = onset * 512^2`), cross-verified 100% sample-for-sample against the embedded EDF `Marker` channel across all 80 runs; (2) `sourcedata/counterbalancing_log.json` and `_eeg.json` `BlockAssignment` invert which block order came first for 12/20 participants, so both fields are stored per case and the 15/5 whole-subject split (`01-09,11,12,14,17,18,19` TRAIN; `10,13,15,16,20` TEST) is simultaneously balanced under both; and (3) `sub-18_task-random_run-01` terminates at `693.58 s` (`355,328` samples), truncating its 57th cue to `2,858/3,072` samples (56 complete cues retained in TRAIN, 1 incomplete final cue excluded). The redundant `27.15 GB` `sourcedata/Raw CSV Dataset/` tree is excluded from the local source cache; see [source lock](damm2026-source-lock.json), [conversion result](damm2026-conversion-result.json) and [candidate queue](scalp-mi-candidates.md).

## Clinical cohort expansion to 20 problems

### PsychosisRestCohort1 (Phalen2020 / OpenNeuro ds003944)

Original source: [10.18112/openneuro.ds003944.v1.0.1](https://openneuro.org/datasets/ds003944/versions/1.0.1); EEGDash `on003944`. Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Phalen, Salisbury et al. (2020), *First Episode Psychosis vs. Control Resting Task 1*. Source revision: OpenNeuro `ds003944` v1.0.1, Git commit `dcee4de6ada80b018ef8fe4f75463ee4b22cdcd4`. `82` participants (`32` healthy controls, `50` first-episode psychosis; IDs `1448`..`2223`), `61 x 4000` at `1000 Hz`, 2 classes (`control`, `first_episode_psychosis`), `4657 / 1601` TRAIN/TEST cases (stratified 75/25 whole-subject split: `61` TRAIN, `21` TEST). Native `1000 Hz` EEG channels are retained in native order without filtering or rereferencing (`EOG1`, `EOG2`, `ECG` excluded); recordings acquired at `3000.00030000003 Hz` are anti-alias resampled to `1000 Hz` in `float64` microvolts prior to 4-second windowing as authorised in [clinical plan](eegdash-diagnosis-plan.md). Unlabelled multi-sample all-channel zero amplifier dropout blocks present in three native `1000 Hz` files (`sub-2124`, `sub-2135`, `sub-2176A`) are split around cleanly so zero flat or partial-dropout windows enter the dataset; zero sensors were removed under the flat-sensor policy. See [source lock](ds003944-diagnosis-source-lock.json), [conversion result](ds003944-diagnosis-conversion-result.json) and [cross-cohort audit](psychosis-cross-cohort-identity-audit.json).

### PsychosisRestCohort2 (Phalen2020 / OpenNeuro ds003947)

Original source: [10.18112/openneuro.ds003947.v1.0.1](https://openneuro.org/datasets/ds003947/versions/1.0.1); EEGDash `on003947`. Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Phalen, Salisbury et al. (2020), *First Episode Psychosis vs. Control Resting Task 2*. Source revision: OpenNeuro `ds003947` v1.0.1, Git commit `8cbb08a80ccc1be499f2c435a8b04d43678dadc6`. `61` participants (`30` healthy controls, `31` first-episode psychosis; IDs `2235A`..`2581A`, completely disjoint from `PsychosisRestCohort1` in both participant IDs and 64-cap montage), `61 x 4000` at `1000 Hz`, 2 classes (`control`, `first_episode_psychosis`), `3472 / 1239` TRAIN/TEST cases (stratified 75/25 whole-subject split: `45` TRAIN, `16` TEST). Same `1000 Hz` calibration and anti-alias harmonisation protocol as `PsychosisRestCohort1`, with zero flat sensors removed and zero shared case hashes across all `6,258 + 4,711` cases. See [source lock](ds003947-diagnosis-source-lock.json), [conversion result](ds003947-diagnosis-conversion-result.json) and [cross-cohort audit](psychosis-cross-cohort-identity-audit.json).

### ParkinsonsWalking (Katzir2025 / OpenNeuro ds007526)

Original source: [10.18112/openneuro.ds007526.v1.0.2](https://openneuro.org/datasets/ds007526/versions/1.0.2). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Katzir, Vered and Maidan (2025), *Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in Parkinson's Disease*, Movement Disorders, [DOI 10.1002/mds.70348](https://doi.org/10.1002/mds.70348) (Tel Aviv Sourasky Medical Center). Source revision: OpenNeuro `ds007526` v1.0.2, Git commit `3644d723a59035e0f12bb31eba93fb53e5e4cad6`. `133` participants with active treadmill walking EEG (`task-walk`: `23` HC, `110` PD; `11` rest-only participants lack `task-walk` files and are documented in `excluded_participants`), `53 x 1000` at native `250 Hz`, 2 classes (`healthy_control`, `parkinsons_disease`), `6493 / 2100` TRAIN/TEST cases (stratified 75/25 whole-subject split: `99` TRAIN, `34` TEST). Non-overlapping 4-second windows are extracted strictly inside continuous segments bounded by interior `boundary`/`break cnt` markers in `float64` microvolts without added filtering or rereferencing (`EOG1..EOG4` and `VREF` excluded; `7` scalp channels `C3`, `P1`, `P9`, `PO3`, `TP8`, `FC4`, `FC6` exhibited flat `std <= 1e-7 uV` trials in individual recordings and were removed globally under the archive flat-sensor policy, leaving `53` channels). See [source lock](ds007526-diagnosis-source-lock.json) and [conversion result](ds007526-diagnosis-conversion-result.json).

### TBIAuditoryOddball (Cavanagh2019 / OpenNeuro ds003522)

Original source: [10.18112/openneuro.ds003522.v1.1.0](https://openneuro.org/datasets/ds003522/versions/1.1.0); EEGDash `on003522`. Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Cavanagh, Wilson, Rieger, Gill, Mayer and Quinn (2019), *ERPs predict symptomatic distress and recovery in sub-acute mild traumatic brain injury*, Neuropsychologia 132:107125, [DOI 10.1016/j.neuropsychologia.2019.107125](https://doi.org/10.1016/j.neuropsychologia.2019.107125). Source revision: OpenNeuro `ds003522` v1.1.0, Git commit `fdec2faaa03172eaf40439d7f87437080c266770`, baseline Session 1 (`ses-01`). `87` strictly disjoint, clinically validated participants (`25` Control, `40` sub-acute mild TBI 3–14 days post-injury, `22` Chronic TBI; `0` shared `URSI` or `Original_ID` with `ParkinsonsRest`), `61 x 500` at native `500 Hz`, 3 classes (`control`, `subacute_mild_tbi`, `chronic_tbi`), `4848 / 1748` TRAIN/TEST cases (stratified 75/25 whole-subject split: `64` TRAIN, `23` TEST). Nine `ses-01` entries are excluded and documented from the authors' `s2_Kill_Data_s2.m` and `PATCH.m` scripts: byte-identical BIDS duplicate `sub-028` (`Original_ID=3013`), cross-cohort shared humans `sub-081` (`35957 == 3032`) and `sub-086` (`48880 == 3004`), clinical/effort exclusions `sub-048`, `sub-052`, `sub-065`, `sub-077`, and unpatched parallel-port trigger files `sub-040` and `sub-060`. Non-overlapping `1.0 s` (`[-0.2, +0.8] s`) deviant oddball epochs (`S200` Target and `S202` Novel tones) are extracted across the `61` shared scalp EEG channels (`VEOG`, `EKG` excluded) in `float64` microvolts without baseline subtraction or filtering. See [source lock](ds003522-diagnosis-source-lock.json) and [conversion result](ds003522-diagnosis-conversion-result.json).

### MigraineRest (Chamanzar2020 / CMU KiltHub Figshare 12636731)

Original source: [10.1184/R1/12636731](https://doi.org/10.1184/R1/12636731), Carnegie Mellon University KiltHub Figshare `12636731` v1. Data licence: CC-BY-4.0. Chamanzar, Haigh, Grover and Behrmann (2021), *Abnormalities in cortical pattern of coherence in migraine detected using ultra high-density EEG*, Brain Communications 3(2):fcab061, [DOI 10.1093/braincomms/fcab061](https://doi.org/10.1093/braincomms/fcab061). `33` participants (`18` age- and gender-matched healthy controls, `15` unmedicated interictal migraineurs; medicated `M2`, `M6`, `M18` and unmatched `C2`, `C6`, `C12` excluded per author `README.txt` and `Migraine_Control_Demographics.xlsx`), `128 x 2048` BioSemi ActiveTwo HD-EEG scalp channels at native `512 Hz`, 2 classes (`healthy_control`, `interictal_migraine`), `1920 / 750` TRAIN/TEST cases (stratified 75/25 whole-subject split: `24` TRAIN, `9` TEST). Consecutive 4-second windows are extracted strictly within up to the first 3 verified `120 s` central-cross fixation blocks (`Status` parallel-port triggers `1 -> 2` in `Resting_migraine.m`, capping migraineurs' 6-block sessions at 3 blocks to match control protocol duration and exclude self-paced breaks) in calibrated `float64` microvolts (`16` external mastoid/EOG/autonomic/Status channels excluded; `0` flat sensors removed). See [source lock](chamanzar2020-source-lock.json) and [conversion result](chamanzar2020-conversion-result.json).

## Cognitive and affective expansion: Group A (8 to 15 problems)

### ArithmeticDifficulty (Barras & Booth / OpenNeuro ds007262)

Original source: [10.18112/openneuro.ds007262.v1.1.0](https://openneuro.org/datasets/ds007262/versions/1.1.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Barras and Booth, University of Hull, *Cognitive Workload 8-level arithmetic* (`dataset_description.json`; upstream stimulus/conversion code in `LMBooth/QT-arithmetic_study` and workload pipeline in `LMBooth/Arithmetic_Workload_Estimation`). Source revision: OpenNeuro `ds007262` v1.1.0, Git commit `b156c6185ba1704107305eb5ab049d090053ddcf`. `18` QC-passed participants (`analysis_included == true`; `sub-002` and `sub-017` excluded per author `participants.tsv`), `19 x 1500` at native `250 Hz`, 7 classes (`0.6_to_1.5`..`6.0_to_6.9` Q-value difficulty bands), `819 / 315` TRAIN/TEST cases (75/25 whole-subject split: `13` TRAIN, `5` TEST). **Why 7 classes despite the upstream `"8-level"` dataset title:** in `LMBooth/QT-arithmetic_study/Arithmetic_Difficulty/MakeQuestions.py`, `for i in range(1, 8)` (`i = 1..7`) generates exactly `7` Thomas (1963) Q-value arithmetic difficulty bands of width `0.9` (`0.6-1.5`, `1.5-2.4`, `2.4-3.3`, `3.3-4.2`, `4.2-5.1`, `5.1-6.0`, `6.0-6.9`) with `10` questions per band (`70` total questions: `1` tutorial trial `istutorial == true` plus `9` main-task trials `istutorial == false` per band = `63` non-tutorial arithmetic trials per participant). The OpenNeuro `"8-level"` title counts the unmarked `60 s` pre-tutorial `"x"` fixation baseline (`[started_tutorial_artihmetic, first_tutorial_trial]`, sliced into ten `6 s` windows in the authors' workload pipeline) as workload level `0` alongside the `7` active Q-value arithmetic bands (`README.md`: *"e.g., baseline, 0.6-1.5, ..., 6.0-6.9. Baseline for 60 seconds and then 70 questions, 10 at each difficulty level"*); `task-arithmetic_events.json` and `*_events.tsv` emit no `baseline` `trial_type` marker, and `ArithmeticDifficulty` intentionally classifies strictly the `7` stimulus-locked non-tutorial arithmetic difficulty bands rather than contrasting active trials against pre-tutorial rest. Audit of upstream `marker_extraction.py` also established that `duration = 6.0` in `events.tsv` was written onto the post-answer outcome marker (`onset_resp`, followed by a 6.5 s blank inter-trial rest), whereas the mental arithmetic question appeared at the preceding stimulus marker (`onset_stim`, median RT scaling monotonically from `1.292 s` to `4.261 s` across difficulty bands, minimum stimulus-to-next-stimulus interval `6.785 s`). Each 6.0 s (`1500`-sample) epoch is therefore locked to `onset_stim` on non-tutorial trials (`istutorial == false`) with zero inter-trial overlap (`D1` ECG and `D2`..`D5` MISC excluded; `0` flat sensors removed). Recorded from the same University of Hull 20-participant laboratory cohort (`shared_cohort="hull_cognitive_workload"`, `17` shared QC-passed participants) as `NBackDifficulty` (`ds007169`). See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds007262-cognitive-source-lock.json) and [conversion result](ds007262-cognitive-conversion-result.json).

### NBackDifficulty (Barras & Booth / OpenNeuro ds007169)

Original source: [10.18112/openneuro.ds007169.v1.0.5](https://openneuro.org/datasets/ds007169/versions/1.0.5). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Barras and Booth, University of Hull, *EEG and ECG recordings during an n-back working memory task*. Source revision: OpenNeuro `ds007169` v1.0.5, Git commit `08649287ba6805b268bb24c507cbda533860ace4`. `18` QC-passed participants (`analysis_included == true`; `sub-013` and `sub-017` excluded per author `participants.tsv`), `19 x 375` at native `250 Hz`, 4 classes (`1_back`, `2_back`, `3_back`, `4_back`), `5200 / 2000` TRAIN/TEST cases (75/25 whole-subject split: `13` TRAIN, `5` TEST). Non-overlapping `1.5 s` (`375`-sample) post-stimulus epochs on non-tutorial trials (`istutorial == false`, SOA ~`1.70 s`) across the 19 10-20 scalp EEG channels (`D1` ECG and `D2`..`D5` MISC excluded; `0` flat sensors removed). Decoded BrainVision EEG values are multiplied by `1e-6` in `float64` to correct an upstream XDF-to-BIDS double-microvolt scaling bug in `ds007169` v1.0.5 (`LMBooth/QT-nback_study` `convert_xdf_to_bids_eeg.py` passed microvolt LSL data directly into `mne.io.RawArray` before `mne_bids.write_raw_bids` multiplied EEG channels by `1e6`, a bug subsequently fixed upstream in `v1.1.0` of sister dataset `ds007262`); case order, labels, participant IDs, and downstream ID files are unchanged. Shared laboratory cohort with `ArithmeticDifficulty` (`ds007262`), separate task recordings. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds007169-cognitive-source-lock.json) and [conversion result](ds007169-cognitive-conversion-result.json).

### MultitaskWorkload (Hinss2021 / Neuroergonomics 2021 / Zenodo 5055046)

Original source: [10.5281/zenodo.5055046](https://doi.org/10.5281/zenodo.5055046), Zenodo record `5055046` (v2, 2021-07-01). Data licence: CC-BY-SA-4.0. Hinss, Somon, Dehais and Roy (2021, 2023), *An EEG dataset for cross-session mental workload estimation: Passive BCI competition of the Neuroergonomics Conference 2021*; related *Scientific Data* 10:85 (`COG-BCI`, [DOI 10.1038/s41597-022-01898-y](https://doi.org/10.1038/s41597-022-01898-y)). `15` participants (`P01`..`P15`), `61 x 500` actiCHamp scalp EEG channels at native `250 Hz`, 3 classes (`easy`, `medium`, `difficult` NASA MATB-II multitasking workload), `9834 / 3576` TRAIN/TEST cases (75/25 whole-subject split: `11` TRAIN, `4` TEST). Combines the native released non-overlapping 2.0 s (`500`-sample) epochs from labelled sessions `S1` and `S2` (unlabelled competition evaluation session `S3` and resting files excluded; `0` flat sensors removed). Because `Neuro2021` is the 15-subject MATB subset of the 29-subject `COG-BCI` release, `COG-BCI` MATB must not be imported separately as a duplicate problem. See [cognitive plan](cognitive-group-a-plan.md), [source lock](neuro2021-cognitive-source-lock.json) and [conversion result](neuro2021-cognitive-conversion-result.json).

### CognitiveLoadTasks (Nirabi2026 / Mendeley Data CLATEEG26)

Original source: [10.17632/pxysmjn3j2.3](https://doi.org/10.17632/pxysmjn3j2.3), Mendeley Data `pxysmjn3j2` v3. Data licence: CC-BY-4.0. Nirabi, Habaebi, Abd Rahman, Sidek and Yusoff (2026), *Cognitive Load Assessment Through EEG: A Dataset from Arithmetic and Stroop Tasks (CLATEEG26)*, International Islamic University Malaysia. `40` participants (`subject-01`..`subject-40`), `8 x 1000` OpenBCI Cyton 10-20 scalp channels (`Fp1`, `Fp2`, `F7`, `F3`, `Fz`, `F4`, `F8`, `C4`, CSV columns `1..8`) at native `250 Hz`, 4 classes (`neutral`, `low`, `medium`, `high` protocol-induced cognitive load), `3600 / 1200` TRAIN/TEST cases (75/25 whole-subject split: `30` TRAIN, `10` TEST). Extracts the first 15 consecutive non-overlapping 4.0 s (`1000`-sample) windows (`60 s`) per task-condition recording across both `Stroop_Data` and `Arithmetic_Data` (`320` recordings total; `0` flat sensors removed). See [cognitive plan](cognitive-group-a-plan.md), [source lock](clateeg26-cognitive-source-lock.json) and [conversion result](clateeg26-cognitive-conversion-result.json).

### SternbergMemory (Onton2005 / OpenNeuro ds004117)

Original source: [10.18112/openneuro.ds004117.v1.0.1](https://openneuro.org/datasets/ds004117/versions/1.0.1). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Onton, Delorme and Makeig (2005), *Frontal midline EEG dynamics during working memory*, NeuroImage 27(2):341-356, [DOI 10.1016/j.neuroimage.2005.04.014](https://doi.org/10.1016/j.neuroimage.2005.04.014). Source revision: OpenNeuro `ds004117` v1.0.1, Git commit `065e38865296e7707166eb3b1b561044ac62ab4c`. `23` participants (`sub-001`..`sub-012`, `sub-014`..`sub-024`, `85` MATLAB v7.3 HDF5 `.set/.fdt` runs), `69 x 500` scalp EEG channels (`LEYE` and `REYE` EOG excluded; right-mastoid reference) harmonised to `250 Hz` via whole-recording linear-phase rational polyphase resampling (`scipy.signal.resample_poly`) where native runs were sampled at `500 Hz`, `500.059 Hz`, or `1000 Hz`, 3 classes (`load_3`, `load_5`, `load_7` memorised letters), `1534 / 558` TRAIN/TEST cases (75/25 whole-subject split: `17` TRAIN, `6` TEST). Non-overlapping 2.0 s (`500`-sample) maintenance-delay epochs start at `task_role == work_memory` (`show_dash`, minimum delay to probe `2.233 s`), excluding `bad_trial` markers and 3 unmarked `+/-1000 uV` BioSemi ADC rail-saturated trials (`trials 7, 8, and 25`) in `sub-004_ses-01_run-2`, preserving all 69 scalp channels across all 23 participants (`0` flat sensors removed). See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds004117-cognitive-source-lock.json) and [conversion result](ds004117-cognitive-conversion-result.json).

### NaturalisticEmotion (Mishra2023 / DENS / OpenNeuro ds003751)

Original source: [10.18112/openneuro.ds003751.v1.0.6](https://openneuro.org/datasets/ds003751/versions/1.0.6). Data licence: CC0-1.0 in `dataset_description.json` (`ODbL-1.0` / `DBCL-1.0` text in root `LICENSE`; both archived in `source_metadata`). Mishra, Asif, Tiwary and Srinivasan (2023), *Dataset on Emotion with Naturalistic Stimuli (DENS)*, IIIT Allahabad; Asif et al. (2023), IEEE Access. Source revision: OpenNeuro `ds003751` v1.0.6, Git commit `5bca1418a5be2daa3fb5fdc5fc5c5556d1659b1c`. Exact byte-length verification across all OpenNeuro release tags (`v1.0.0`..`v1.0.6`) established two upstream release defects: `6` of `40` `.set` subjects (`sub-mit074`, `sub-mit079`, `sub-mit080`, `sub-mit104`, `sub-mit106`, `sub-mit107`) lack `beh/*_beh.tsv` self-assessment files, and `25` of the remaining `34` subjects have upstream byte-truncated `.fdt` binaries (`actual_bytes < EEG.nbchan * EEG.pnts * 4`, several cut off mid-float32 or mid-frame), leaving `9` byte-intact rated participants (`sub-mit003`, `sub-mit004`, `sub-mit061`, `sub-mit076`, `sub-mit108`, `sub-mit117`, `sub-mit121`, `sub-mit123`, `sub-mitb2017007`), `128 x 1000` active EGI HydroCel scalp channels (`E1`..`E128`; zero-valued vertex reference `E129` and peripheral `ECG`, `EMG`, `EMG_2` excluded) at native `250 Hz`, 4 circumplex emotion classes (`HVHA`, `HVLA`, `LVHA`, `LVLA` computed from numeric participant ratings `valence >= 5.0` and `arousal >= 5.0`), `780 / 405` TRAIN/TEST cases (75/25 whole-subject split: `6` TRAIN, `3` TEST; `0` flat sensors removed). Duplicate `sub-mit081` row in `participants.tsv` is deduplicated and all 31 excluded recordings are logged in `excluded_participants`. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds003751-cognitive-source-lock.json) and [conversion result](ds003751-cognitive-conversion-result.json).

### SleepDeprivationRest (Xiang2024 / OpenNeuro ds004902)

Original source: [10.18112/openneuro.ds004902.v1.0.8](https://openneuro.org/datasets/ds004902/versions/1.0.8). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Xiang, Fan, Bai, Lv and Lei (2024), *A resting-state EEG dataset for sleep deprivation*, Scientific Data 11:427, [DOI 10.1038/s41597-024-03268-2](https://doi.org/10.1038/s41597-024-03268-2) (Southwest University). Source revision: OpenNeuro `ds004902` v1.0.8, Git commit `fd8c444dc1c1945b2d5add4d858e68df1c925854`. `68` byte-intact paired participants with both `ses-1` (`normal_sleep`) and `ses-2` (`sleep_deprived`) `task-eyesopen` recordings (`sub-01`, `sub-28`, and `sub-44` excluded and logged due to upstream byte-truncated `ses-2` `.fdt` binaries on OpenNeuro; chronological visit order counterbalanced in `SessionOrder`), `61 x 2000` scalp EEG channels harmonised to `500 Hz` (`sub-39_ses-2` and `sub-43_ses-2` sampled at `5000 Hz` are anti-alias decimated 10x before windowing), 2 classes (`normal_sleep`, `sleep_deprived`), `3060 / 1020` TRAIN/TEST cases (75/25 whole-subject split: `51` TRAIN, `17` TEST). Extracts the first 30 consecutive non-overlapping 4.0 s (`2000`-sample) windows (`120 s`) per session (`0` flat sensors removed). See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds004902-cognitive-source-lock.json) and [conversion result](ds004902-cognitive-conversion-result.json).

## Cognitive and affective expansion: Group B (15 to 30 problems)

### PythonCodeReading (Kuo & Prat 2024 / OpenNeuro ds004771)

Original source: [10.18112/openneuro.ds004771.v1.0.0](https://openneuro.org/datasets/ds004771/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Kuo and Prat (2024), *Programmers show distinct, language-like brain responses to violations in form and meaning when reading code*, University of Washington. Source revision: OpenNeuro `ds004771` v1.0.0, Git commit `472d2c04f91e65f103927aa123e334eed93d148e`. `61` participants (`sub-001`..`sub-061`), `32 x 334` scalp EEG channels at native `256 Hz` (`LIO` and `ROC` ocular channels excluded), 4 classes (`well_formed`, `semantically_implausible`, `structurally_invalid`, `doubly_anomalous` critical Python code tokens), `7177 / 2560` TRAIN/TEST cases (75/25 whole-subject split: `45` TRAIN, `16` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/PythonCodeReading`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004771-cognitive-source-lock.json) and [conversion result](ds004771-cognitive-conversion-result.json).

### SemanticTargets (TMNRED / OpenNeuro ds005383)

Original source: [10.18112/openneuro.ds005383.v1.0.0](https://openneuro.org/datasets/ds005383/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). *TMNRED: A Chinese Language EEG Dataset for Fuzzy Semantic Target Identification in Natural Reading Environments*. Source revision: OpenNeuro `ds005383` v1.0.0, Git commit `ad78f3db430e636595b1b1c08417492f3067a25e`. `30` participants (`sub-01`..`sub-30`), `30 x 200` scalp EEG channels at native `200 Hz` (`Status` trigger channel excluded), 2 classes (`semantic_target`, `non_target`), `8780 / 3191` TRAIN/TEST cases (75/25 whole-subject split: `22` TRAIN, `8` TEST; `[-0.2, 0.8) s` epochs; `0` flat sensors removed). Stored in `D:/Data/EEG/SemanticTargets`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds005383-cognitive-source-lock.json) and [conversion result](ds005383-cognitive-conversion-result.json).

### InternalAttention (Delorme et al. / OpenNeuro ds002691)

Original source: [10.18112/openneuro.ds002691.v1.1.0](https://openneuro.org/datasets/ds002691/versions/1.1.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Delorme et al., *Internal attention study*. Source revision: OpenNeuro `ds002691` v1.1.0, Git commit `bde891f03ab06f65b1eb8f00d3814cf63255e77c`. `20` participants (`sub-001`..`sub-020`), `32 x 500` scalp EEG channels at native `250 Hz`, 2 classes (`concentration`, `relaxation` on consecutive non-overlapping `2.0 s` windows strictly inside instructed blocks), `6071 / 2093` TRAIN/TEST cases (75/25 whole-subject split: `15` TRAIN, `5` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/InternalAttention`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds002691-cognitive-source-lock.json) and [conversion result](ds002691-cognitive-conversion-result.json).

### VisualSymmetry (Makin2022 / SPN1 / OpenNeuro ds004347)

Original source: [10.18112/openneuro.ds004347.v1.0.0](https://openneuro.org/datasets/ds004347/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Makin et al. (2022), *Symmetry perception and affective responses (SPN1 Jacobsen task)*, University of Liverpool. Source revision: OpenNeuro `ds004347` v1.0.0, Git commit `d11ed957532a829c69727763a6db00162ea37101`. `24` participants (`sub-001`..`sub-024`), `64 x 512` BioSemi ActiveTwo scalp EEG channels decoded from raw 24-bit BDF at native `512 Hz` (`EXG1`..`EXG8` and `Status` excluded), 2 classes (`regular`, `random` dot symmetry on `[-0.2, 0.8) s` epochs), `2879 / 960` TRAIN/TEST cases (75/25 whole-subject split: `18` TRAIN, `6` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/VisualSymmetry`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004347-cognitive-source-lock.json) and [conversion result](ds004347-cognitive-conversion-result.json).

### MoralConflict (OpenNeuro ds004860)

Original source: [10.18112/openneuro.ds004860.v1.0.0](https://openneuro.org/datasets/ds004860/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). *Investigating the cognitive conflict triggered by moral judgment of accidental harm: an ERP study*. Source revision: OpenNeuro `ds004860` v1.0.0, Git commit `0a0919761bc97af2875bfb312f9ea5c70499367a`. `31` participants (`sub-101`..`sub-131`), `32 x 512` BioSemi scalp EEG channels at `512 Hz` (`EXG1`..`EXG8` and `Status` excluded; 30 participants recorded natively at `512 Hz`, `sub-110` recorded at `2,048 Hz` and anti-alias decimated `4x` before epoching), 4 classes (`accidental_congruent`, `accidental_incongruent`, `intentional_congruent`, `intentional_incongruent` on `[-0.2, 0.8) s` epochs), `2488 / 866` TRAIN/TEST cases (75/25 whole-subject split: `23` TRAIN, `8` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/MoralConflict`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004860-cognitive-source-lock.json) and [conversion result](ds004860-cognitive-conversion-result.json).

### ProbabilisticFeedback (Brown, Jackson & Cavanagh 2022 / OpenNeuro ds003753)

Original source: [10.18112/openneuro.ds003753.v1.1.0](https://openneuro.org/datasets/ds003753/versions/1.1.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Brown, Jackson and Cavanagh (2022), *The Reward Positivity is sensitive to affective liking*, Cognitive, Affective, & Behavioral Neuroscience (University of New Mexico). Source revision: OpenNeuro `ds003753` v1.1.0, Git commit `c261d49df8cff6bb6f0ab1966508fa303a9c33e2`. `25` participants (`sub-001`..`sub-025`), `59 x 500` shared 10-10 scalp EEG channels aligned onto canonical sensor order at native `500 Hz` (`VEOG`, `HEOG`, `EKG`, and unshared auxiliary channels excluded), 4 classes (`win_puppy`, `win_cow`, `lose_puppy`, `lose_cow` on `[-0.2, 0.8) s` epochs), `2877 / 1120` TRAIN/TEST cases (75/25 whole-subject split: `18` TRAIN, `7` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/ProbabilisticFeedback`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003753-cognitive-source-lock.json) and [conversion result](ds003753-cognitive-conversion-result.json).

### SentenceViolations (Holcomb SDSU NCL / OpenNeuro ds008711)

Original source: [10.18112/openneuro.ds008711.v1.0.0](https://openneuro.org/datasets/ds008711/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Holcomb Lab, San Diego State University NeuroCognition Laboratory, *RSVP with flankers: sentences with semantic and syntactic violations*. Source revision: OpenNeuro `ds008711` v1.0.0, Git commit `4f93a25d93de4855645ff2450965e4211b0621a4`. `64` participants (`sub-01`..`sub-64`), `29 x 500` scalp EEG channels at native `500 Hz` (`LE`, `HE`, and `A2` right-mastoid channels excluded), 5 classes (`control`, `syntactic_violation`, `semantic_violation`, `double_violation`, `word_order_anomaly` critical RSVP words on `[-0.2, 0.8) s` epochs), `8640 / 2880` TRAIN/TEST cases (75/25 whole-subject split: `48` TRAIN, `16` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/SentenceViolations`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds008711-cognitive-source-lock.json) and [conversion result](ds008711-cognitive-conversion-result.json).

### NarrativeReward (MacEwan University / OpenNeuro ds007968)

Original source: [10.18112/openneuro.ds007968.v1.0.0](https://openneuro.org/datasets/ds007968/versions/1.0.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). MacEwan University, *Narrative Reward*. Source revision: OpenNeuro `ds007968` v1.0.0, Git commit `c80c884d04011fb42a0672cfd247dafbaed6d378`. `40` participants (`sub-01`..`sub-40`), `30 x 1000` BrainVision scalp EEG channels at native `1,000 Hz` (`M1` and `M2` mastoids excluded), 4 classes (`narrative_win`, `narrative_loss`, `nonnarrative_win`, `nonnarrative_loss` locked to `S  7`, `S  8`, `S 17`, `S 18` feedback markers and cross-verified 1-to-1 against `beh/*_beh.tsv`, `[-0.2, 0.8) s` epochs), `4319 / 1440` TRAIN/TEST cases (75/25 whole-subject split: `30` TRAIN, `10` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/NarrativeReward`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds007968-cognitive-source-lock.json) and [conversion result](ds007968-cognitive-conversion-result.json).

### FlankerConflict (Holcomb & Emmorey / Flankers-NEAR / OpenNeuro ds005866)

Original source: [10.18112/openneuro.ds005866.v1.0.1](https://openneuro.org/datasets/ds005866/versions/1.0.1). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Holcomb and Emmorey, San Diego State University NeuroCognition Laboratory, *Flankers-NEAR lexical and flanker interference study*. Source revision: OpenNeuro `ds005866` v1.0.1, Git commit `5b5be67a95dd0f38f802405eb56840d0ef4f2223`. `60` participants (`sub-01`..`sub-60`), `29 x 500` scalp EEG channels at native `500 Hz` (`LE`, `HE`, and `A2` excluded), 6 classes (`word_none`, `word_same`, `word_different`, `pseudoword_none`, `pseudoword_same`, `pseudoword_different` on `[-0.2, 0.8) s` epochs), `12148 / 4050` TRAIN/TEST cases (75/25 whole-subject split: `45` TRAIN, `15` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/FlankerConflict`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds005866-cognitive-source-lock.json) and [conversion result](ds005866-cognitive-conversion-result.json).

### BanditGambling (Cavanagh / OpenNeuro ds003458)

Original source: [10.18112/openneuro.ds003458.v1.1.0](https://openneuro.org/datasets/ds003458/versions/1.1.0). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Cavanagh, University of New Mexico, *Three-armed oscillating bandit gambling task*. Source revision: OpenNeuro `ds003458` v1.1.0, Git commit `417ba109d89c92e58252a18f36f2dff4351b2ab2`. `23` participants (`sub-001`..`sub-023`), `63 x 500` shared scalp EEG channels aligned onto canonical sensor order at native `500 Hz` (`VEOG` excluded), 2 classes (`feedback_win` `S  5` vs `feedback_loss` `S  6` on `[-0.2, 0.8) s` epochs), `8146 / 2870` TRAIN/TEST cases (75/25 whole-subject split: `17` TRAIN, `6` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/BanditGambling`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003458-cognitive-source-lock.json) and [conversion result](ds003458-cognitive-conversion-result.json).

### AffectiveMusic (Daly2020 / OpenNeuro ds002721)

Original source: [10.18112/openneuro.ds002721.v1.0.3](https://openneuro.org/datasets/ds002721/versions/1.0.3). Data licence: `dataset_description.json` declares `License=CC0`, while `README` specifies `CC-BY-4.0` (both retained in `source_metadata`). Daly, Nicolaou, Williams, Hwang, Kirke, Miranda and Nasuto (2020), *Neural and physiological data from participants listening to affective music*, Scientific Data 7:177, [DOI 10.1038/s41597-020-0507-6](https://doi.org/10.1038/s41597-020-0507-6) (University of Reading). Source revision: OpenNeuro `ds002721` v1.0.3, Git commit `3972f19d2846be4f283fe21c7fe39a1a11efda99`. `31` participants (`sub-01`..`sub-31`), `19 x 4000` 10-20 scalp EEG channels decoded from 16-bit EDF at native `1,000 Hz` (`ECG` and `GSR` excluded; acoustic music listening runs `run2`..`run5` retained, resting `run1`/`run6` excluded), 4 circumplex emotion classes (`HPHE`, `HPLE`, `LPHE`, `LPLE` from per-trial pleasantness `Q800` and energy `Q801` ratings `> 5` vs `< 5`, neutral midpoint `5` excluded), `2588 / 904` TRAIN/TEST cases across consecutive non-overlapping `4.0 s` windows strictly inside each `16 s` clip (75/25 whole-subject split: `23` TRAIN, `8` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/AffectiveMusic`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds002721-cognitive-source-lock.json) and [conversion result](ds002721-cognitive-conversion-result.json).

### VerbalWorkingMemory (Pavlov & Kotchoubey 2022 / OpenNeuro ds003655)

Original source: [10.18112/openneuro.ds003655.v1.0.2](https://openneuro.org/datasets/ds003655/versions/1.0.2). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Pavlov and Kotchoubey (2022), *Oscillatory brain activity and maintenance of verbal working memory*, eLife 11:e74755, [DOI 10.7554/eLife.74755](https://doi.org/10.7554/eLife.74755) (Ural Federal University). Source revision: OpenNeuro `ds003655` v1.0.2, Git commit `4807ef6e9930eddb6baa531be18118035f3e827c`. `155` unique retained participants (`sub-001`..`sub-148`, `sub-150`..`sub-156`; `sub-149` had all events excluded by SHA-256 signal deduplication `duplicate_signal_sha256`, logged in `VerbalWorkingMemory_metadata.json`), `19 x 1000` 10-20 scalp EEG channels at native `500 Hz` (`EOGv` and `EOGh` excluded), 6 classes (`retention_5`, `manipulation_5`, `retention_6`, `manipulation_6`, `retention_7`, `manipulation_7` on `2.0 s` post-encoding maintenance delay windows), `13910 / 4676` TRAIN/TEST cases (75/25 whole-subject split: `116` TRAIN, `39` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/VerbalWorkingMemory`. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003655-cognitive-source-lock.json) and [conversion result](ds003655-cognitive-conversion-result.json).

### FaceStimuli, AuditoryDeviance, and SpatialAttention (Kappenman2021 / ERP CORE N170, MMN, N2pc)

Original sources: [OSF/Zenodo ERP CORE 10.18115/D5JW4R](https://doi.org/10.18115/D5JW4R) (MOABB mirror Zenodo `14866307`) and BIDS releases `ds003061` v1.0.0 (`N170`), `ds003064` v1.0.0 (`MMN`), and `ds003065` v1.0.0 (`N2pc`). Data licence: CC-BY-SA-4.0 (`LICENSE` and ERP CORE documentation; conflicting `CC0`/`CC-BY` BIDS fields archived in `source_metadata`, matching `WordRelatedness`). Kappenman, Farrens, Zhang, Stewart and Luck (2021), *ERP CORE: An open resource for human event-related potential research*, NeuroImage 225:117465, [DOI 10.1016/j.neuroimage.2020.117465](https://doi.org/10.1016/j.neuroimage.2020.117465). All three problems record the same `40` `ERP CORE` participants as `WordRelatedness` (`N400`, `ds003068`) in distinct experimental paradigms, using the identical whole-subject split (`001`..`030` TRAIN, `031`..`040` TEST), `30` scalp EEG channels (`HEOG_left`, `HEOG_right`, `VEOG_lower` excluded), and `1,024`-sample (`[-0.2, 0.8) s`) epochs at native `1,024 Hz` in `float64` microvolts with zero added filtering, baseline subtraction, or rereferencing:
- **`FaceStimuli` (`N170`, `D:/Data/EEG/FaceStimuli`)**: 4 classes (`faces`, `cars`, `scrambled_faces`, `scrambled_cars`), `9600 / 3200` TRAIN/TEST cases. See [conversion result](erpcore-n170-cognitive-conversion-result.json).
- **`AuditoryDeviance` (`MMN`, `D:/Data/EEG/AuditoryDeviance`)**: 2 classes (`pre_deviant_standard` `80 dB` immediately preceding a deviant vs `deviant` `70 dB`, matched `1:1`), `11934 / 4000` TRAIN/TEST cases. See [conversion result](erpcore-mmn-cognitive-conversion-result.json).
- **`SpatialAttention` (`N2pc`, `D:/Data/EEG/SpatialAttention`)**: 2 classes (`target_left` vs `target_right` covert visual search target side), `9607 / 3200` TRAIN/TEST cases. See [conversion result](erpcore-n2pc-cognitive-conversion-result.json).

## Clinical cohort expansion to 30 problems (20 to 30 Clinical)

### StrokeHandCues (formerly StrokeMotorImagery; Pardo-Garcia 2026 / Zenodo 19599466)

Original source: [10.5281/zenodo.19599466](https://doi.org/10.5281/zenodo.19599466), Zenodo record `19599466` (v1; EEGDash `nm000309`). Data licence: CC-BY-4.0. Pardo-Garcia et al. (2026), chronic MCA post-stroke and healthy control BrainVision scalp EEG during baseline pinch (`S1`) and closed-fist (`S2`) hand cues (`LEGACY_DATASET_NAMES["StrokeMotorImagery"] = "StrokeHandCues"`). `18` participants (`10` chronic MCA stroke patients, `8` healthy controls), `58 x 4000` shared 10-10 scalp EEG channels at native `1,000 Hz`, 2 classes (`chronic_mca_stroke`, `healthy_control`), `520 / 200` TRAIN/TEST cases across `4.0 s` (`4,000`-sample) cue-locked trials (stratified 75/25 whole-subject split: `13` TRAIN, `5` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/StrokeHandCues`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](pardogarcia2026-diagnosis-source-lock.json) and [conversion result](pardogarcia2026-diagnosis-conversion-result.json).

### AdultSeizures (Detti2020 / PhysioNet Siena Scalp EEG v1.0.0)

Original source: [10.13026/5d4a-j060](https://doi.org/10.13026/5d4a-j060), PhysioNet `siena-scalp-eeg` v1.0.0. Data licence: CC-BY-4.0 (`LICENSE.txt`). Detti, Vatti and Zabalo Manrique de Lara (2020), *EEG Synchronization Analysis for Seizure Prediction: A Study on Data of Noninvasive Recordings*, Processes 8(7):846 (University of Siena Department of Neurological and Neurosensory Sciences). Activated as the pre-approved fallback after `PRED+CT d009` (`Cavanagh2019`) was verified to duplicate the cohort and 3-stimulus auditory oddball recordings of `TBIAuditoryOddball` (`ds003522`; see [exclusion receipt](cavanagh2019-diagnosis-excluded.json)). `14` adult focal epilepsy patients (`PN00`..`PN17`), `29 x 2048` shared 10-20 scalp EEG channels aligned in canonical order at native `512 Hz` (`ECG`/`EKG`, `SPO2`, `HR`, `MK` excluded), 2 classes (`ictal_seizure` vs matched `interictal_nonseizure` windows separated by >=`300 s` guard bands around neurologist-annotated ictal intervals in `Seizures-list-PN*.txt`), `1572 / 591` TRAIN/TEST cases across non-overlapping `4.0 s` (`2,048`-sample) windows (whole-patient split: `10` TRAIN, `4` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/AdultSeizures`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](siena-diagnosis-source-lock.json) and [conversion result](siena-diagnosis-conversion-result.json).

### AlcoholUseBandit (Cavanagh / OpenNeuro ds004595)

(Formerly `AlcoholBandit` in earlier local assimilation scripts.) Original source: [10.18112/openneuro.ds004595.v1.0.0](https://openneuro.org/datasets/ds004595/versions/1.0.0) (EEGDash `on004595`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Cavanagh et al., University of New Mexico, alcohol use disorder (`AUD`) and control scalp EEG during a three-armed bandit task. Source revision: OpenNeuro `ds004595` v1.0.0, Git commit `3417f020ebe1f4ca1f62d3e54d88e89826e8bcec`. `53` participants (`26` AUD, `27` non-AUD controls), `59 x 2000` shared scalp EEG channels at native `500 Hz` (`VEOG`, `HEOG`, `EKG` excluded), 2 classes (`alcohol_use_disorder`, `healthy_control`), `1170 / 420` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`2,000`-sample) task windows per participant (stratified 75/25 whole-subject split: `39` TRAIN, `14` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/AlcoholUseBandit`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds004595-diagnosis-source-lock.json) and [conversion result](ds004595-diagnosis-conversion-result.json).

### SchizophreniaConflict (Albrecht2019 / PRED+CT d004)

Original source: [PRED+CT d004](https://predict.cs.unm.edu/downloads.php) and SHA-256-pinned mirror [`jalauer/Albrecht2019`](https://huggingface.co/datasets/jalauer/Albrecht2019/tree/53b7c8732740f56325687eca673ae2eed8a2c5f6) (commit `53b7c8732740f56325687eca673ae2eed8a2c5f6`). Data licence: PDDL-1.0 (`LICENSE.txt`). Albrecht, Waltz, Cavanagh, Frank and Gold (2019), cognitive control scalp EEG in chronic schizophrenia and healthy controls (Maryland Psychiatric Research Center / UNM). `76` participants (`45` schizophrenia patients, `31` healthy controls), `60 x 4000` scalp EEG channels at native `1,000 Hz` (`VEOG`, `HEOG`, `CB1`, `CB2` excluded), 2 classes (`schizophrenia`, `healthy_control`), `1680 / 600` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`4,000`-sample) task windows per participant (stratified 75/25 whole-subject split: `56` TRAIN, `20` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/SchizophreniaConflict`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](albrecht2019-diagnosis-source-lock.json) and [conversion result](albrecht2019-diagnosis-conversion-result.json).

### PostCovidVigilance (OpenNeuro ds007605)

Original source: [10.18112/openneuro.ds007605.v1.0.0](https://openneuro.org/datasets/ds007605/versions/1.0.0) (EEGDash `on007605`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Neumann, Geritz, Keil, Maetzler and Welzel (2026, UKSH Kiel `EPOC`), high-density BrainVision actiCHamp Plus EEG during psychomotor vigilance testing (`task-pvt`) in post-COVID neurological fatigue and healthy control cohorts. Source revision: OpenNeuro `ds007605` v1.0.0, Git commit `361bc7a3898f8199559e857a887eaf48353101df`. `97` participants (`60` post-COVID cohort, `37` healthy controls), `127 x 4000` active channels (`BrainVision RDA_1`..`19`, `21`..`128` on an EasyCap `128Ch Standard BrainCap` passive equidistant `BC-128-pass` layout with nose reference; channel `20` = anterior midline `Gnd` excluded as `BrainVision RDA_Gnd`; channels `31` and `32` are diagonal sub-ocular EOG leads per `BC-128-pass-lay.mat` and `s08_topoplots_beforeafter_groups.m` in [`christianneumannCAU/EPOC-Kiel`](https://github.com/christianneumannCAU/EPOC-Kiel); see Option-1 `10-20` projection above) at native `1,000 Hz`, 2 classes (`post_covid`, `healthy_control`), `1800 / 625` TRAIN/TEST cases across `25` non-overlapping `4.0 s` (`4,000`-sample) task windows per participant (stratified 75/25 whole-subject split: `72` TRAIN, `25` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/PostCovidVigilance`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds007605-diagnosis-source-lock.json) and [conversion result](ds007605-diagnosis-conversion-result.json).

### SchizophreniaUltimatum (OpenNeuro ds004000)

Original source: [10.18112/openneuro.ds004000.v1.0.0](https://openneuro.org/datasets/ds004000/versions/1.0.0) (EEGDash `on004000`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). High-density BioSemi 128-channel BrainVision scalp EEG during Ultimatum Game social decision-making in paranoid schizophrenia patients and healthy controls. Source revision: OpenNeuro `ds004000` v1.0.0, Git commit `b857fb0f95a9ad8bc503b7569d379a92a7750ff8`. `43` participants (`19` schizophrenia patients, `24` healthy controls), `128 x 3072` BioSemi `A1`..`D32` scalp EEG channels at native `2,048 Hz` (`EXG1`..`EXG8` excluded), 2 classes (`schizophrenia`, `healthy_control`), `768 / 264` TRAIN/TEST cases across `24` non-overlapping `1.5 s` (`3,072`-sample) offer-locked windows per participant (stratified 75/25 whole-subject split: `32` TRAIN, `11` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/SchizophreniaUltimatum`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds004000-diagnosis-source-lock.json) and [conversion result](ds004000-diagnosis-conversion-result.json).

### SchizophreniaMotion (OpenNeuro ds004367)

Original source: [10.18112/openneuro.ds004367.v1.0.2](https://openneuro.org/datasets/ds004367/versions/1.0.2) (EEGDash `on004367`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Scalp EEG during coherent visual motion perception in schizophrenia patients and healthy controls. Source revision: OpenNeuro `ds004367` v1.0.2, Git commit `c0747aa0c9f87928faa9189ce22e6bece69461b6`. `40` participants (`17` schizophrenia patients, `23` healthy controls), `61 x 3600` scalp EEG channels at native `1,200 Hz` (`VEOG`, `HEOG`, `Trigger` excluded), 2 classes (`schizophrenia`, `healthy_control`), `870 / 330` TRAIN/TEST cases across `30` non-overlapping `3.0 s` (`3,600`-sample) task windows per participant (stratified 75/25 whole-subject split: `29` TRAIN, `11` TEST; `0` flat sensors removed). Stored in `D:/Data/EEG/SchizophreniaMotion`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds004367-diagnosis-source-lock.json) and [conversion result](ds004367-diagnosis-conversion-result.json).

### ZosterNeuralgiaSleep (OpenNeuro ds007181)

Original source: [10.18112/openneuro.ds007181.v1.0.1](https://openneuro.org/datasets/ds007181/versions/1.0.1) (EEGDash `on007181`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Nocturnal sleep scalp EEG comparing acute herpes zoster neuralgia (`AHZN`) and chronic postherpetic neuralgia (`PHN`). Source revision: OpenNeuro `ds007181` v1.0.1, Git commit `2499c3d0f3dca9b3e84b8faf01e7838374dcc621`. `58` byte-intact participants (`26` AHZN, `32` PHN; `sub-51` is excluded and logged in `excluded_participants` due to an upstream truncated `.fdt` file on OpenNeuro, `69,894,144 < 76,584,960` expected bytes), `19 x 1024` standard 10-20 scalp EEG channels at native `256 Hz`, 2 classes (`acute_herpes_zoster_neuralgia`, `postherpetic_neuralgia`), `1290 / 450` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`1,024`-sample) windows per participant (stratified 75/25 whole-subject split: `43` TRAIN, `15` TEST; `0` flat sensors removed). Stored in overflow directory `C:/Data/EEG/ZosterNeuralgiaSleep` to preserve the >=`5.0 GB` free-space margin on `D:`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds007181-diagnosis-source-lock.json) and [conversion result](ds007181-diagnosis-conversion-result.json).

### ParkinsonsReinforcement (Brown, Pirio Richardson & Cavanagh 2020 / OpenNeuro ds003506)

Original source: [10.18112/openneuro.ds003506.v1.1.0](https://openneuro.org/datasets/ds003506/versions/1.1.0) (EEGDash `on003506`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Brown, Pirio Richardson and Cavanagh (2020), *An electrophysiological signature of motivational salience in Parkinson's disease*, Brain Research 1727:146541, [DOI 10.1016/j.brainres.2019.146541](https://doi.org/10.1016/j.brainres.2019.146541) (University of New Mexico). Source revision: OpenNeuro `ds003506` v1.1.0, Git commit `15fd795b705aca65c49c4c538a76c06f8b33b84a`. `56` participants (`28` Parkinson's disease patients evaluated in their OFF-medication session `14 ses-01` + `14 ses-02`, and `28` matched controls in `ses-01`), `63 x 2000` BrainVision scalp EEG channels referenced to `CPz` at native `500 Hz` (`VEOG` and accelerometer `X`, `Y`, `Z` excluded), 2 classes (`parkinsons_off_medication`, `healthy_control`), `1260 / 420` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`2,000`-sample) cue-locked reinforcement-learning task windows per participant after skipping the 6 practice cues documented in `Step1_PreProcess.m` (stratified 75/25 whole-subject split: `42` TRAIN, `14` TEST; `0` flat sensors removed). Recorded from the same UNM PD/CTL cohort (`Original_ID` `801..914, 8010..8070`) as resting-state `ParkinsonsRest` (`ds003490`), in a distinct active probabilistic reinforcement-learning task (`task-ReinforcementLearning`; patient `803` is clean and included in `ds003506` author scripts). Stored in `C:/Data/EEG/ParkinsonsReinforcement`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds003506-diagnosis-source-lock.json) and [conversion result](ds003506-diagnosis-conversion-result.json).

### AcuteTBIVisualMemory (Cavanagh / OpenNeuro ds003523)

Original source: [10.18112/openneuro.ds003523.v1.1.0](https://openneuro.org/datasets/ds003523/versions/1.1.0) (EEGDash `on003523`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Cavanagh et al., University of New Mexico Center for Brain Recovery and Repair, baseline Session 1 (`ses-01`) scalp EEG during change-detection visual working memory (`task-VisualWorkingMemory`). Source revision: OpenNeuro `ds003523` v1.1.0, Git commit `ae850fd9843ef2ec32346e6183b13a59217d2a55`. `86` strictly disjoint, clinically validated participants (`54` sub-acute mild TBI 3-14 days post-injury with loss of consciousness, `32` healthy controls; 5 of 91 `ses-01` entries excluded per annex MD5 deduplication and author `s2_WM_Kill_Data.m`: byte-identical BIDS duplicate `sub-037` == `sub-036` `Original_ID=3013`, non-LOC mTBI exclusions `sub-064` `3004` and `sub-084` `3056`, and pre-existing head-injury exclusions `sub-068` `3024` and `sub-022` `3053`), `63 x 2000` BrainVision scalp EEG channels at native `500 Hz` (`VEOG` and `EKG` excluded), 2 classes (`subacute_mild_tbi`, `healthy_control`), `1920 / 660` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`2,000`-sample) memory-array-locked windows (`S  1`, `S  2`, `S  3`) per participant (stratified 75/25 whole-subject split: `64` TRAIN, `22` TEST; `0` flat sensors removed). Shared baseline mTBI/Control cohort with `TBIAuditoryOddball` (`ds003522`), recorded in a distinct visual working memory paradigm. Stored in `C:/Data/EEG/AcuteTBIVisualMemory`. See [diagnostic plan](diagnostic-to-30-plan.md), [source lock](ds003523-diagnosis-source-lock.json) and [conversion result](ds003523-diagnosis-conversion-result.json).

### LearningDifficulties (OpenNeuro ds006260)

Original source: [10.18112/openneuro.ds006260.v1.0.1](https://openneuro.org/datasets/ds006260/versions/1.0.1). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Paediatric resting-state scalp EEG in children diagnosed with mathematical versus reading learning difficulties prior to Smartick cognitive intervention. Source revision: OpenNeuro `ds006260` v1.0.1, Git commit `870271aa1f52444214b33d651d2ff2838717d041`. `75` baseline participants (`40` mathematical learning difficulty `sub-M*` with pre-intervention `ses-1/run-1` baseline EEG; `sub-Mc22` has no baseline recording and is logged in `excluded_participants`; and `35` reading learning difficulty `sub-R*` with pre-intervention `ses-1/run-1` baseline EEG; note `participants.tsv` `Group=exp/cont` denotes the post-baseline intervention arm rather than diagnostic status), `32 x 1024` 10-20 scalp EEG channels at native `256 Hz`, 2 classes (`math_learning_difficulty`, `reading_learning_difficulty`), `1680 / 570` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`1,024`-sample) eyes-open resting windows per participant (stratified 75/25 whole-subject split: `56` TRAIN, `19` TEST; `0` flat sensors removed). Replaces restricted `FibroLiverpool` in the open-access `Clinical` benchmark. Stored in `C:/Data/EEG/LearningDifficulties`. See [source lock](ds006260-diagnosis-source-lock.json) and [conversion result](ds006260-diagnosis-conversion-result.json).

### FamilialAlzheimersRest (OpenNeuro ds007427)

Original source: [10.18112/openneuro.ds007427.v1.0.2](https://openneuro.org/datasets/ds007427/versions/1.0.2). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Resting-state BrainVision scalp EEG in the Antioquia autosomal-dominant familial Alzheimer's disease (`PSEN1-E280A`) kindred (University of Antioquia Neurosciences Group). Source revision: OpenNeuro `ds007427` v1.0.2, Git commit `27e92df664fa9517545abe592c6a23f02cb1ff22`. `43` raw kindred participants (`27` asymptomatic `PSEN1-E280A` mutation carriers `sub-G1*`, `16` matched non-carrier family controls `sub-G2*`; `94` derivatives-only sporadic sub-study rows `sub-CTR*`/`sub-DCL*`/`sub-DTA*` and lone raw sporadic `sub-CTR011` excluded and logged in `excluded_participants` for protocol and cohort homogeneity), `58 x 4000` Neuroscan scalp EEG channels at native `1,000 Hz` (`HEO` and `VEO` ocular channels excluded), 2 classes (`psen1_e280a_carrier`, `non_carrier_control`), `960 / 330` TRAIN/TEST cases across `30` non-overlapping `4.0 s` (`4,000`-sample) eyes-closed resting windows (`task-rest`) per participant (stratified 75/25 whole-subject split: `32` TRAIN, `11` TEST; `0` flat sensors removed). Completely independent cohort, institution, country, and genetic aetiology from Greek hospital sporadic `Alzheimers` (`ds004504`) / `DementiaPhotic` (`ds006036`) and `AlzheimersAuditory`. Replaces restricted `FibroUEA` in the open-access `Clinical` benchmark. Stored in `C:/Data/EEG/FamilialAlzheimersRest`. See [source lock](ds007427-diagnosis-source-lock.json) and [conversion result](ds007427-diagnosis-conversion-result.json).

## Multi-subject Cognitive replacements for EyesOpenShut and FeedbackButton

`EyesOpenShut` (single-subject UCI `264` 14.9-second continuous Emotiv recording sliced into 1-second windows) and `FeedbackButton` (unresolved original acquisition provenance and missing subject-to-trial ID mapping) are excluded from the active 90/114 scalp EEG study lists (`excluded_archive`) while retained in `_TABLE`, `neuroverse`, `neuroverse_open`, and `neuroverse_paper` for Rushbrooke et al. (2026) DMLR reproduction. They are replaced in `by_type("Cognitive")` by two fully independent, `CC0-1.0`, multi-subject, multi-trial `500 Hz` OpenNeuro scalp EEG datasets with exact per-trial `participant_id` files (`_id_TRAIN.txt` and `_id_TEST.txt`):

### IllusoryMovement (Schneider et al. 2021 / OpenNeuro ds003343)

Original source: [10.18112/openneuro.ds003343.v2.0.1](https://openneuro.org/datasets/ds003343/versions/2.0.1) (EEGDash `on003343`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Schneider, Marquis, Johr, Lopes da Silva, Ryvlin, Serino, De Lucia and Diserens (2021), *Disentangling the percepts of illusory movement and sensory stimulation during tendon vibration in the EEG*, NeuroImage 241:118431, [DOI 10.1016/j.neuroimage.2021.118431](https://doi.org/10.1016/j.neuroimage.2021.118431) (CHUV & University of Lausanne). Source revision: OpenNeuro `ds003343` v2.0.1, Git commit `699d281347c1b8c49352e3a08c64fcd1b2736c51`. `20` healthy participants (`sub-13`..`sub-34`, `59` runs), `16 x 1500` g.tec 10-10 sensorimotor scalp EEG channels (`Fz`..`CP4`, referenced to right earlobe; `TRIG1`..`TRIG3` and `STATUS` excluded) decoded from 24-bit BDF at native `500 Hz` (resolving the upstream BDF header-offset bug where `header_bytes=4608` precedes the end of the `5376`-byte 20-channel ASCII header, overwriting only the first `0.512 s` of Record 0 `Fz`, `>= 20 s` before any task trial), 2 classes (`illusory_movement` tendon vibration vs `sham_vibration` bone vibration across `3.0 s` stimulation epochs locked to 1-based BIDS `onset` and 100% cross-verified against hardware `STATUS` triggers `82` and `62`), `3168 / 1080` TRAIN/TEST cases (75/25 whole-subject split: `15` TRAIN, `5` TEST; `0` flat sensors removed; exact 50/50 class balance in both splits). Replaces `FeedbackButton` in `by_type("Cognitive")`. Stored in `C:/Data/EEG/IllusoryMovement`. See [cognitive replacements plan](cognitive-replacements-plan.md), [source lock](ds003343-cognitive-source-lock.json) and [conversion result](ds003343-cognitive-conversion-result.json).

### StylisedFaceEmotion (Barradas Chacon, Brunner & Wriessnegger 2023 / OpenNeuro ds004324)

Original source: [10.18112/openneuro.ds004324.v1.0.0](https://openneuro.org/datasets/ds004324/versions/1.0.0) (EEGDash `on004324`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Barradas Chacon, Brunner and Wriessnegger (2023), *Stylized faces enhance ERP features used for the detection of emotional responses*, Frontiers in Human Neuroscience 17:1160800, [DOI 10.3389/fnhum.2023.1160800](https://doi.org/10.3389/fnhum.2023.1160800) (Institute of Neural Engineering, Graz University of Technology). Source revision: OpenNeuro `ds004324` v1.0.0, Git commit `84f272c4ef5d0db8e8ff6aaf72b7423420828d27`. `26` healthy participants (`sub-01`..`sub-26`), `28 x 450` Brain Products LiveAmp extended 10-20 scalp EEG channels (`Fp1`..`Fp2`; `EOGR`, `EOGU`, `EOGD`, `EOGL`, `ECG`, `GSR`, `x_dir`, `y_dir`, `z_dir`, and `MkIdx` excluded) decoded from 16-bit EDF at native `500 Hz` with per-trial per-channel `float64` demeaning (removing standing DC-coupled LiveAmp electrode half-cell offsets up to `33,174 uV` without temporal filtering or rereferencing), 3 classes (`original_face` `img/*` AffectNet emotional photographs vs `scrambled_face` `sf/*` 3x3 grid-scrambled controls vs `stylised_toon_face` `toon/*` neural style-transfer exaggerated emotional faces on `[0, 0.90) s` non-overlapping stimulus-locked epochs during active SAM affective-rating `block1`, excluding passive image repetitions in `block2`/`block3`; raw `affect_quadrant_code` retained in `cases_{train,test}.tsv`), `5700 / 2100` TRAIN/TEST cases (75/25 whole-subject split: `19` TRAIN `sub-01`..`sub-19`, `7` TEST `sub-20`..`sub-26`; `0` flat sensors removed; exact 1/3 class balance in both splits). Replaces `EyesOpenShut` in `by_type("Cognitive")`. Stored in `C:/Data/EEG/StylisedFaceEmotion`. See [cognitive replacements plan](cognitive-replacements-plan.md), [source lock](ds004324-cognitive-source-lock.json) and [conversion result](ds004324-cognitive-conversion-result.json).

## Compact open-access Clinical sleep-staging replacement for ClinicalSleepStages

`ClinicalSleepStages` (`ISRUC-Sleep`, `64,889 TRAIN + 8,803 TEST = 73,692` cases of `6 x 6000` samples, `30.49 GB`, unverified upstream redistribution terms) is moved to `excluded_archive` (keeping its local `D:/Data/EEG/ClinicalSleepStages` directory and `_TABLE` registry entry intact) and replaced in `by_type("Clinical")` by **`HaaglandenSleepStages`**:

### HaaglandenSleepStages (Alvarez-Estevez & Rijsman 2021 / PhysioNet hmc-sleep-staging v1.1)

Original source: [10.13026/t79q-fr32](https://doi.org/10.13026/t79q-fr32), PhysioNet `hmc-sleep-staging` v1.1. Data licence: CC-BY-4.0 (`LICENSE.txt`, SHA-256 `9a78e7f22742dde9f66ae235ec793ba2212019dc4d0ced75c4da09ced0b35fb2`). Alvarez-Estevez and Rijsman (2021), *Inter-database validation of a deep learning approach for automatic sleep scoring*, PLOS ONE 16(8):e0256111, [DOI 10.1371/journal.pone.0256111](https://doi.org/10.1371/journal.pone.0256111) (Sleep Center, Haaglanden Medisch Centrum, The Hague). `151` unique adult clinical sleep-disorder patients (`SN001`..`SN154`), `4 x 2560` uniform mastoid-referenced scalp EEG derivations (`F4-M1`, `C4-M1`, `O2-M1`, `C3-M2`; native EDF labels `EEG F4-M1`..`EEG C3-M2`; `EMG chin`, `EOG E1-M2`, `EOG E2-M2`, and `ECG` excluded) decoded from 16-bit EDF in native `float64` microvolts at `256 Hz` without added filtering, demeaning, resampling, or rereferencing, 5 AASM sleep classes (`Wake`, `N1`, `N2`, `N3`, `REM` on central `10.0 s` = `2,560`-sample `[onset + 10 s, onset + 20 s)` sub-epochs strictly inside expert-scored `30 s` epochs), `2260 / 760` TRAIN/TEST cases (`20` deterministically stratified night-quantile epochs per patient across a 75/25 whole-patient split: `113` TRAIN `SN001`..`SN115`, `38` TEST `SN116`..`SN154`; `0` flat sensors removed; `0` cases above `1,000 uV`). Replaces `ClinicalSleepStages` in `by_type("Clinical")`. Stored in `C:/Data/EEG/HaaglandenSleepStages`. See [Haaglanden sleep plan](haaglanden-sleep-plan.md), [source lock](hmc-sleep-source-lock.json) and [conversion result](hmc-sleep-conversion-result.json).

## Multi-subject Motor Imagery replacements and PostCovidRest rename

### PostCovidRest (formerly CovidSurvivors / OpenNeuro ds007823 & ds008082)

Original source: [OpenNeuro ds008082 v1.0.0](https://openneuro.org/datasets/ds008082) (related release `ds007823`, Git commit `c6f603a6e9c7117715dce56ba48836c4515e7dd3`). Data licence: CC0-1.0 (`license=CC0`). Renamed from `CovidSurvivors` to `PostCovidRest` (`LEGACY_DATASET_NAMES["CovidSurvivors"] = "PostCovidRest"`). `172` retained participants (`COVID-19` survivors vs close-contact controls), `19 x 400` 10-20 scalp EEG channels at `200 Hz`, 2 classes (`covid` vs `close_contact`), `25319 / 11216` TRAIN/TEST cases across non-overlapping `2.0 s` windows strictly within `65/eyes_closed` resting segments (`3,512` non-eyes-closed windows excluded; `recording_type="resting"`, `eyes_condition="closed"`).

### ImaginedLimbActions (Lee et al. 2022 / OpenNeuro ds004022 v1.0.0)

Original source: [10.18112/openneuro.ds004022.v1.0.0](https://openneuro.org/datasets/ds004022/versions/1.0.0), Korea University. Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Lee, Jung, Wang, Jung, Kim and Kim (2022), *Multimodal EEG and fNIRS Biosignal Acquisition during Motor Imagery Tasks in Patients with Orthopedic Impairment*. `7` orthopaedic-impairment patients (`sub-01`..`sub-07`, ages 48-83, 3 runs x 40 trials each), `18 x 2500` standard 10-20 BrainVision actiCHamp scalp EEG channels (`C3`..`Pz`, `FCz` reference, `Fpz` ground; co-registered `/fnirs/` excluded) at native `500 Hz` in unmodified `float64` microvolts, 4 right-arm functional motor-imagery classes (`reaching` `S  3`, `grasping` `S  4`, `lifting` `S  5`, `twisting` `S  6`, extracted as `5.0 s` windows `[0, 2500)` from each trial's `S  8` imagery-onset marker), `600 / 240` TRAIN/TEST cases (`sub-01`..`sub-05` TRAIN, `sub-06`..`sub-07` TEST; `0` flat sensors removed; `0` duplicates). Replaces single-subject `ImaginedLeftRightHandRest` in `by_type("MI")`. Stored in `C:/Data/EEG/ImaginedLimbActions`. See [source lock](ds004022-source-lock.json) and [conversion result](ds004022-conversion-result.json).

### ImaginedArmGraspElbow (Tavakolan et al. 2017 / Dryad 6qs86 & Zenodo 18967205)

Original source: [10.5061/dryad.6qs86](https://doi.org/10.5061/dryad.6qs86) (verbatim per-subject archive mirror [Zenodo 18967205](https://zenodo.org/records/18967205)), Simon Fraser University. Data licence: CC0-1.0 (`cc-zero`). Tavakolan, Frehlick, Yong and Menon (2017), *Classifying three imaginary states of the same upper extremity using time-domain features*, PLOS ONE 12(3):e0174161, [DOI 10.1371/journal.pone.0174161](https://doi.org/10.1371/journal.pone.0174161). `12` healthy participants (`P01`..`P12`, 4 separate-day sessions each = 48 native BCI2000 v1.1 `.DAT` recordings), `32 x 2960` EGI Geodesic Sensor Net scalp EEG channels (`E1`..`E32` on `GSN-HydroCel-32`, `Cz` online reference, `0.1-100 Hz` hardware bandpass; first 32 of 280 source channels calibrated in `float64` microvolts via native `SourceChGain=0.0238419 uV`) at native `1,000 Hz`, 3 published right-arm classes (`rest` `StimulusCode 1`, `right_hand` grasp `2`, `right_elbow_flexion` `3`; unpublished `StimulusCode 4` `Reach-Hold the Glass` excluded following Tavakolan et al. 2017; consistent `2,960`-sample = `2.96 s` crop strictly inside all 2,880 native cue intervals because 2 cues in `P03_Se01` and `P09_Se02` span 74 BCI2000 40-sample blocks = `2,960` samples while 2,878 span `3,000` samples; one `40`-sample left-censored boundary fragment `[0:40]` in `P08_Se01` excluded), `2160 / 720` TRAIN/TEST cases (`P01`..`P09` TRAIN, `P10`..`P12` TEST; `0` flat sensors removed; `0` duplicates). Replaces single-subject `ImaginedRightHandFeetRest` in `by_type("MI")`. Stored in `C:/Data/EEG/ImaginedArmGraspElbow`. See [source lock](tavakolan2017-source-lock.json) and [conversion result](tavakolan2017-conversion-result.json).

## Final two Clinical diagnosis additions completing Core 90 (`28 -> 30` Clinical)

Following the archiving of sibling 7 s `LongIntervalTask` (`excluded_archive`) and the move of physiological sleep-stage scoring `HaaglandenSleepStages` into Extended `Sleep` (`STUDY_TAXONOMY["HaaglandenSleepStages"] = ("Sleep", "")`), two independent-cohort clinical benchmarks with upstream-provided hardware/stimulus epoch triggers complete the 30-problem `Clinical` pillar:

### DepressionRest (Cavanagh et al. 2019 / OpenNeuro ds003478 v1.1.0)

Original source: [10.18112/openneuro.ds003478.v1.1.0](https://openneuro.org/datasets/ds003478/versions/1.1.0), University of Arizona (`Original_ID` `507..629`, Git commit `b783d4bbe18399fbf18b2cbc9637a446010f9f49`). Data licence: CC0-1.0 (`dataset_description.json` `License=CC0`). Cavanagh, Bismark, Frank and Allen (2019), *Multiple dissociations between comorbid depression and anxiety on reward and punishment processing: Evidence from computationally informed EEG*, Computational Psychiatry 3:1-17, [DOI 10.1162/cpsy_a_00024](https://doi.org/10.1162/cpsy_a_00024) (PMID `31149639`). `121` valid college-age participants (`75` consistently low `BDI <= 7` controls vs `46` consistently high `BDI >= 13` depression group, including `32` DSM `SCID`-interviewed participants; `sub-038` / `Original_ID=544` excluded per upstream `INVALID PARTICIPANT` annotation), `63 x 1000` Neuroscan SynAmps2 scalp EEG channels (`FP1`..`CB2`, online reference between `Cz` and `CPz`, `AFz` ground; `HEOG` and `VEOG` excluded, and right mastoid `M2` globally flat-removed) at native `500 Hz` in certified baseline `run-01`, 2 classes (`low_bdi_control`, `high_bdi_depression`), `2700 / 930` TRAIN/TEST cases across `30` strictly non-overlapping `2.0 s` (`1,000`-sample) epochs per participant starting at the authors' native DMDX `2,000 ms` hardware triggers (`15` Eyes-Closed `11/13/15` + `15` Eyes-Open `12/14/16`, ordered chronologically; stratified 75/25 whole-participant split: `90` TRAIN, `31` TEST). Stored in `C:/Data/EEG/DepressionRest`. See [source lock](ds003478-source-lock.json) and [conversion result](ds003478-conversion-result.json).

### AdultADHDAttention (Horakova et al. 2026 / ATTLAPSE Zenodo 21472774)

Original source: [10.5281/zenodo.21472774](https://doi.org/10.5281/zenodo.21472774) (concept DOI `10.5281/zenodo.17314289`), University Hospitals of Strasbourg & INSERM U1114. Data licence: CC-BY-4.0 (`cc-by-4.0` / `sourcedata/dataset_description.json` `License=CC BY`). Horakova, Weibel, Tissot, Pham, Costache and Bonnefond (2026), *Effects of mind-wandering on cognitive and neural processes: Identifying specific impairments in adults with attention-deficit/hyperactivity disorder*, Cortex, [DOI 10.1016/j.cortex.2026.07.005](https://doi.org/10.1016/j.cortex.2026.07.005) (preprint bioRxiv `10.1101/2025.09.19.677328`). `56` adults (`28` medication-naive clinically diagnosed ADHD patients `sub-P01`..`sub-P61` vs `28` healthy controls `sub-T07`..`sub-T63`, ages 18-59), `64 x 768` BioSemi ActiveTwo extended 10-20 scalp EEG channels (`Fp1`..`O2`, `CMS/DRL` reference, calibrated in `float64` microvolts via native `0.1 uV` BrainVision channel resolutions; earlobe, EOG, EMG, and Status channels excluded) at `512 Hz` from raw `BIDS/sourcedata/`, 2 classes (`healthy_control`, `adhd_medication_naive`), `3780 / 1260` TRAIN/TEST cases across all `90` complete, strictly non-overlapping `1.5 s` (`768`-sample) `stimulus_no_go` (`value=2`, digit `3`) response-inhibition target trials per participant (`0` dropped trials; `0` flat sensors removed; stratified 75/25 whole-participant split: `42` TRAIN `21/21`, `14` TEST `7/7`). Stored in `C:/Data/EEG/AdultADHDAttention`. See [source lock](attlapse2026-source-lock.json) and [conversion result](attlapse2026-conversion-result.json).
