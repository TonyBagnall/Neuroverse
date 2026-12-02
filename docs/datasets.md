# Datasets

Current core selection: **30 MI / 30 Clinical / 30 Cognitive (`90` Core)** in [`eeg.txt`](../eeg.txt), with **115** total open-access scalp EEG problems in [`eeg_114.txt`](../eeg_114.txt) (`90` Core + `24` Extended BCI + `HaaglandenSleepStages` in Extended `Sleep`) and **133** registered archive problems in [`neuroverse/datasets.py`](../neuroverse/datasets.py). All dataset renames (`LowCost -> ImaginedDominantHandRest`, `SitStand -> ImaginedSitStand`, `ShortIntervalTask -> ParkinsonsShortInterval`, `PhotoStimulation -> DementiaPhotic`, `CovidSurvivors -> PostCovidRest`, `AlcoholBandit -> AlcoholUseBandit`, `StrokeMotorImagery -> StrokeHandCues`, `SleepDeprivation -> SleepDeprivationRest`, `FuzzySemantics -> SemanticTargets`, `PsychosisRestFirst/Second -> PsychosisRestCohort1/2`) are mapped in `LEGACY_DATASET_NAMES`.

For the dedicated **90-problem (`30 / 30 / 30`) Core benchmark table** with dimensions and clickable upstream recording sources, see [Core 90 benchmark datasets](core-90-datasets.md).
For original recording sources, alternative names, dimensions, paper references
and unresolved source discrepancies, see [Dataset provenance](dataset-provenance.md).
For the channel and case-metadata sidecar audit, see
[Dataset sidecar audit](dataset-sidecar-audit.md).
For measured amplitudes, flat-channel findings and proposed cleanup changes, see
the [Signal scale and flat-channel audit](signal-scale-audit.md).
Applied signal and metadata corrections are documented in
[Local data corrections](local-data-corrections.md).

The registry includes 103 additions to the original published benchmark.
OpenEEGBench sources are prepared using the
[standalone import tools](openeegbench-import.md).
The [additional dataset descriptions](additional-datasets.md) document MentalArithmetic,
ImaginedCommands and ChildhoodSeizures in `D:/Data/EEG/`, with the same `.ts` and sidecar layout
as the other local datasets. Depression was excluded following source-duplicate validation.

The published benchmark is the 30 EEG classification problems of Table 1 in
[Time Series Machine Learning for Classifying Electroencephalograms](https://data.mlr.press/assets/pdf/v03-8.pdf).
Six come from the UEA multivariate archive, the rest were collated for the paper. The
published results use the data as their owners presented them. The current local
collection includes the documented [local corrections](local-data-corrections.md).

The archive is a sub-collection of the
[Multiverse](https://github.com/aeon-toolkit/multiverse) archive for multivariate time
series classification, and some of these datasets are also in its benchmark subset,
Multiverse-core. The local collection now contains 133 registered
classification problems, including the additional preparations described below.
The primary scalp EEG benchmark list in `eeg.txt` contains 90 open-access problems
(`30` strict scalp-EEG Motor Imagery tasks in `MI`, `30` `Clinical` tasks, and `30`
`Cognitive` and affective tasks), within the extended 115-problem open scalp EEG
list in `eeg_114.txt` (which adds `6` executed and pre-movement tasks in `ME`, `8`
`ERP`, `6` `VEP`, `4` `Speech` BCI tasks, and `1` `Sleep` staging task `HaaglandenSleepStages`). Both lists exclude the restricted-access
fibromyalgia cohorts (`FibroLiverpool`, `FibroUEA`), Blink, ButtonPress, ClinicalSleepStages,
EyesOpenShut, FeedbackButton, ImaginedLeftRightHandRest, ImaginedRightHandFeetRest, LongIntervalTask, NBackAudioCondition, Sleep and EpilepticSeizures, plus FaceDetection,
HandMovementDirection, MatchWords and MindReading (MEG), and MotorImagery (ECoG).
Their registry entries, archived paper results, and local files are retained. Known shared or overlapping participant cohorts across distinct EEG recordings (`ParkinsonsShortInterval`/`ParkinsonsRestIowa`, `Alzheimers`/`DementiaPhotic`, `AcuteTBIVisualMemory`/`TBIAuditoryOddball`, and others) are tracked in `metadata()["shared_cohort"]` and documented in [Known shared participant cohorts](dataset-provenance.md#known-shared-participant-cohorts). See the
[study taxonomy and counts](problem-taxonomy.md) and the
[scalp-EEG MI candidate queue](scalp-mi-candidates.md).

## Archive datasets

<!-- DATASETS:START -->
| Dataset | Domain | Study type | Recording | Channels | Length | Classes | Subjects | Train | Test | Hz | Availability | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALSAttention | BCI | ERP | task | 8 | 256 | 2 | 8 | 14400 | 19200 | 256 | local | [BNCI 008-2014 (Riccio 2013)](https://bnci-horizon-2020.eu/database/data-sets) |
| AcuteTBIVisualMemory | Med | Clinical | task | 63 | 2000 | 2 | 86 | 1920 | 660 | 500 | local | [OpenNeuro ds003523 v1.1.0 (Cavanagh)](https://openneuro.org/datasets/ds003523/versions/1.1.0) |
| AdultADHDAttention | Med | Clinical | task | 64 | 768 | 2 | 56 | 3780 | 1260 | 512 | local | [Zenodo 21472774 ATTLAPSE (Horakova 2026)](https://doi.org/10.5281/zenodo.21472774) |
| AdultSeizures | Med | Clinical | other | 29 | 2048 | 2 | 14 | 1572 | 591 | 512 | local | [PhysioNet siena-scalp-eeg v1.0.0 (Detti 2020)](https://physionet.org/content/siena-scalp-eeg/1.0.0/) |
| AffectiveMusic | Psy | Cognitive | task | 19 | 4000 | 4 | 31 | 2588 | 904 | 1000 | local | [OpenNeuro ds002721 v1.0.3 (Daly 2020)](https://openneuro.org/datasets/ds002721/versions/1.0.3) |
| AlcoholUseBandit | Med | Clinical | task | 59 | 2000 | 2 | 53 | 1170 | 420 | 500 | local | [OpenNeuro ds004595 v1.0.0 (Campbell & Cavanagh)](https://openneuro.org/datasets/ds004595/versions/1.0.0) |
| Alzheimers | Med | Clinical | resting (closed) | 19 | 15000 | 3 | 88 | 45 | 43 | 500 | aeon/Zenodo | [OpenNeuro ds004504 (Miltiadous 2023)](https://openneuro.org/datasets/ds004504) |
| AlzheimersAuditory | Med | Clinical | task | 19 | 1000 | 3 | 33 | 2020 | 1000 | 250 | local | [OpenNeuro ds005048 v1.0.1 (Lahijanian 2024)](https://openneuro.org/datasets/ds005048/versions/1.0.1) |
| ArithmeticDifficulty | Psy | Cognitive | task | 19 | 1500 | 7 | 18 | 819 | 315 | 250 | local | [OpenNeuro ds007262 v1.1.0 (Barras & Booth)](https://openneuro.org/datasets/ds007262/versions/1.1.0) |
| ArmCoordination | BCI | ME | task | 64 | 1500 | 2 | 8 | 1498 | 505 | 500 | local | [Zenodo 10229480 (Kueper 2024)](https://doi.org/10.5281/zenodo.10229480) |
| ArmMovements | BCI | ME | task | 61 | 1536 | 7 | 15 | 4620 | 1680 | 512 | local | [Zenodo 834976 (Ofner 2017)](https://doi.org/10.5281/zenodo.834976) |
| AuditoryDeviance | Psy | Cognitive | task | 30 | 1024 | 2 | 40 | 11934 | 4000 | 1024 | local | [ERP CORE MMN / OpenNeuro ds003064 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| BanditGambling | Psy | Cognitive | task | 63 | 500 | 2 | 23 | 8146 | 2870 | 500 | local | [OpenNeuro ds003458 v1.1.0 (Cavanagh)](https://openneuro.org/datasets/ds003458/versions/1.1.0) |
| Blink | BCI | &mdash; | task | 4 | 510 | 2 | &mdash; | 500 | 450 | 255 | aeon/Zenodo | [GitHub Kelvin9811/EEG-Blink-dataset](https://github.com/Kelvin9811/EEG-Blink-dataset) |
| ButtonPress | BCI | &mdash; | task | 32 | 1000 | 2 | 1 | 120 | 120 | 1000 | aeon/Zenodo | [Zenodo 15522930 (Rushbrooke 2026)](https://zenodo.org/records/15522930) |
| ChildhoodSeizures | Med | Clinical | other | 17 | 2000 | 2 | 22 | 34045 | 2140 | 200 | local | [PhysioNet chbmit v1.0.0 (CHB-MIT)](https://physionet.org/content/chbmit/1.0.0/) |
| ClinicalSleepStages | Med | &mdash; | sleep | 6 | 6000 | 5 | 82 | 64889 | 8803 | 200 | local | [ISRUC-Sleep Subgroup I (Khalighi 2016)](https://sleeptight.isr.uc.pt/) |
| CodedFlickerTargets | BCI | VEP | task | 28 | 1100 | 4 | 12 | 2160 | 720 | 500 | local | [Zenodo 8255618 (Castillos 2023)](https://doi.org/10.5281/zenodo.8255618) |
| CodedSymbols | BCI | VEP | task | 8 | 16128 | 20 | 30 | 2200 | 800 | 512 | local | [Radboud 9txv-z787 v3 (Thielen 2021)](https://doi.org/10.34973/9txv-z787) |
| CognitiveLoadTasks | Psy | Cognitive | task | 8 | 1000 | 4 | 40 | 3600 | 1200 | 250 | local | [Mendeley pxysmjn3j2 v3 (Nirabi CLATEEG)](https://doi.org/10.17632/pxysmjn3j2.3) |
| DementiaPhotic | Med | Clinical | other | 19 | 9000 | 3 | 73 | 37 | 36 | 500 | aeon/Zenodo | [OpenNeuro ds006036 v1.0.2 (Ntetska 2025)](https://openneuro.org/datasets/ds006036/versions/1.0.2) |
| DepressionRest | Med | Clinical | resting (mixed) | 63 | 1000 | 2 | 121 | 2700 | 930 | 500 | local | [OpenNeuro ds003478 v1.1.0 (Cavanagh 2019)](https://openneuro.org/datasets/ds003478/versions/1.1.0) |
| EpilepticSeizures | Med | &mdash; | other | 1 | 178 | 2 | &mdash; | 80 | 11420 | 178 | aeon/Zenodo | [UCI 388 / Bonn EEG (Andrzejak 2001)](https://archive.ics.uci.edu/dataset/388/epileptic+seizure+recognition) |
| EyesOpenShut | BCI | &mdash; | resting (mixed) | 14 | 128 | 2 | &mdash; | 56 | 42 | 128 | aeon/Zenodo | [UCI 264 EEG Eye State (Roesler 2013)](https://doi.org/10.24432/C57G7J) |
| FaceDetection | Psy | &mdash; | task | 144 | 62 | 2 | &mdash; | 5890 | 3524 | 250 | aeon/Zenodo | [Kaggle Decoding the Human Brain (MEG)](https://www.kaggle.com/c/decoding-the-human-brain/data) |
| FaceStimuli | Psy | Cognitive | task | 30 | 1024 | 4 | 40 | 9600 | 3200 | 1024 | local | [ERP CORE N170 / OpenNeuro ds003061 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| FamilialAlzheimersRest | Med | Clinical | resting (closed) | 58 | 4000 | 2 | 43 | 960 | 330 | 1000 | local | [OpenNeuro ds007427 v1.0.2 (Antioquia PSEN1)](https://openneuro.org/datasets/ds007427/versions/1.0.2) |
| FeedbackButton | Psy | &mdash; | task | 61 | 450 | 2 | 57 | 1700 | 1150 | 500 | aeon/Zenodo | [Zenodo 18957700 (Rushbrooke 2026)](https://zenodo.org/records/18957700) |
| FeetHands | BCI | ME | task | 64 | 640 | 2 | 105 | 2835 | 1890 | 160 | aeon/Zenodo | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| FibroLiverpool | Med | &mdash; | resting (open) | 64 | 15360 | 2 | 36 | 15 | 21 | 512 | restricted | Univ. of Liverpool FMS cohort (restricted) |
| FibroUEA | Med | &mdash; | resting (unknown) | 64 | 15000 | 2 | 41 | 17 | 23 | 500 | restricted | UEA FMS/VR cohort (restricted) |
| FingerMovements | BCI | ME | task | 28 | 50 | 2 | &mdash; | 316 | 100 | 100 | aeon/Zenodo | [BCI Comp II Dataset IV (Blankertz 2002)](https://www.bbci.de/competition/ii/berlin_desc.html) |
| FlankerConflict | Psy | Cognitive | task | 29 | 500 | 6 | 60 | 12148 | 4050 | 500 | local | [OpenNeuro ds005866 v1.0.1 (Holcomb & Emmorey)](https://openneuro.org/datasets/ds005866/versions/1.0.1) |
| FlickerAttention | BCI | VEP | task | 8 | 512 | 4 | 12 | 576 | 352 | 256 | local | [Zenodo 2392979 (Kalunga 2016)](https://doi.org/10.5281/zenodo.2392979) |
| FlickerSymbols | BCI | VEP | task | 64 | 1500 | 40 | 35 | 6240 | 2160 | 250 | local | [Zenodo 14865172 / Tsinghua SSVEP (Wang 2016)](https://doi.org/10.5281/zenodo.14865172) |
| FlickerTargets | BCI | VEP | task | 8 | 1114 | 12 | 10 | 1440 | 360 | 256 | local | [PLOS ONE 12JFPM SSVEP (Nakanishi 2015)](https://doi.org/10.1371/journal.pone.0140703) |
| GameTargets | BCI | ERP | task | 8 | 225 | 2 | 22 | 20400 | 6000 | 250 | local | [Zenodo 17225966 (BrainForm 2025)](https://doi.org/10.5281/zenodo.17225966) |
| HaaglandenSleepStages | Med | Sleep | sleep | 4 | 2560 | 5 | 151 | 2260 | 760 | 256 | local | [PhysioNet hmc-sleep-staging v1.1 (Alvarez-Estevez 2021)](https://physionet.org/content/hmc-sleep-staging/1.1/) |
| HandMovementDirection | BCI | &mdash; | task | 10 | 400 | 4 | &mdash; | 160 | 74 | 400 | aeon/Zenodo | [BCI Comp IV Dataset 3 (MEG)](https://www.bbci.de/competition/iv/desc_3.pdf) |
| IllusoryMovement | Psy | Cognitive | task | 16 | 1500 | 2 | 20 | 3168 | 1080 | 500 | local | [OpenNeuro ds003343 v2.0.1 (Schneider 2021)](https://openneuro.org/datasets/ds003343/versions/2.0.1) |
| ImaginedAnkleRest | BCI | MI | task | 28 | 1000 | 2 | 6 | 264 | 132 | 250 | local | [Zenodo 14672334 (Polo-Hortiguela 2025)](https://doi.org/10.5281/zenodo.14672334) |
| ImaginedArmGraspElbow | BCI | MI | task | 32 | 2960 | 3 | 12 | 2160 | 720 | 1000 | local | [Zenodo 18967205 / Dryad 6qs86 (Tavakolan 2017)](https://zenodo.org/records/18967205) |
| ImaginedArmMovements | BCI | MI | task | 61 | 1536 | 7 | 15 | 4620 | 1680 | 512 | local | [Zenodo 834976 (Ofner 2017)](https://doi.org/10.5281/zenodo.834976) |
| ImaginedArmTasks | BCI | MI | task | 17 | 3960 | 10 | 12 | 3240 | 1080 | 1000 | local | [Figshare 5579461 v1 (Zhang 2017)](https://doi.org/10.6084/m9.figshare.5579461.v1) |
| ImaginedCommands | BCI | Speech | task | 64 | 600 | 5 | 15 | 5250 | 750 | 200 | local | [OSF pq7vb (BCI Comp 2020 Track 3)](https://osf.io/pq7vb/) |
| ImaginedDominantHandRest | BCI | MI | task | 15 | 375 | 2 | 10 | 600 | 600 | 125 | aeon/Zenodo | [OpenNeuro ds003810 (Peterson 2022)](https://openneuro.org/datasets/ds003810) |
| ImaginedFeetHands | BCI | MI | task | 64 | 640 | 2 | 106 | 2835 | 1935 | 160 | aeon/Zenodo | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| ImaginedFingers | BCI | MI | task | 60 | 3072 | 5 | 20 | 4481 | 1500 | 512 | local | [OpenNeuro ds008446 v1.0.1 (Damm 2026)](https://openneuro.org/datasets/ds008446/versions/1.0.1) |
| ImaginedGrasps | BCI | MI | task | 60 | 1000 | 3 | 15 | 4500 | 2250 | 250 | local | [OSF pq7vb (BCI Comp 2020 Track 4)](https://osf.io/pq7vb/) |
| ImaginedGripForce | BCI | MI | task | 14 | 640 | 3 | 10 | 240 | 60 | 128 | local | [Figshare 25773342 v1 (Martinez-Peon 2024)](https://doi.org/10.6084/m9.figshare.25773342.v1) |
| ImaginedHandFeetTongue | BCI | MI | task | 22 | 800 | 4 | 9 | 3456 | 1728 | 200 | local | [BNCI 001-2014 (BCI Comp IV 2a)](https://bnci-horizon-2020.eu/database/data-sets) |
| ImaginedHandFootActions | BCI | MI | task | 11 | 500 | 8 | 60 | 2727 | 930 | 125 | local | [Mendeley x8psbz3f6x v2 (MILimbEEG)](https://doi.org/10.17632/x8psbz3f6x.2) |
| ImaginedHandGestures | BCI | MI | task | 17 | 3000 | 4 | 11 | 382 | 143 | 500 | local | [Zenodo 12804784 (MOVING 2024)](https://doi.org/10.5281/zenodo.12804784) |
| ImaginedHandMusicTempo | BCI | MI | task | 19 | 20000 | 2 | 18 | 1698 | 643 | 1000 | local | [OpenNeuro ds002720 v1.0.1 (Daly 2020)](https://openneuro.org/datasets/ds002720/versions/1.0.1) |
| ImaginedHandPupils | BCI | MI | task | 32 | 3072 | 2 | 30 | 1150 | 400 | 512 | local | [Harvard Dataverse DVN/28932 (Rozado 2015)](https://doi.org/10.7910/DVN/28932) |
| ImaginedHandSides | BCI | MI | task | 3 | 1125 | 2 | 9 | 3680 | 2840 | 250 | local | [BNCI 004-2014 (BCI Comp IV 2b)](https://bnci-horizon-2020.eu/database/data-sets) |
| ImaginedHandTraining | BCI | MI | task | 22 | 2560 | 2 | 18 | 5568 | 1588 | 512 | local | [Zenodo 10694880 (Kumar 2024)](https://doi.org/10.5281/zenodo.10694880) |
| ImaginedHandsCrossSession | BCI | MI | task | 28 | 1000 | 2 | 14 | 2400 | 960 | 250 | local | [Harvard Dataverse DVN/251NOW (Pan 2023)](https://doi.org/10.7910/DVN/251NOW) |
| ImaginedHandsEmbodiment | BCI | MI | task | 32 | 4997 | 2 | 26 | 798 | 240 | 500 | local | [Zenodo 8086086 (Vagaja 2023)](https://doi.org/10.5281/zenodo.8086086) |
| ImaginedHandsFeedback | BCI | MI | task | 16 | 1250 | 2 | 55 | 6560 | 2240 | 250 | local | [DataverseNL Z7ZVOD (Leeuwis 2021)](https://doi.org/10.34894/Z7ZVOD) |
| ImaginedHandsFeet | BCI | MI | task | 13 | 1250 | 3 | 4 | 1365 | 435 | 250 | local | [Zenodo 16534752 (Zhou 2016)](https://doi.org/10.5281/zenodo.16534752) |
| ImaginedHandsHaptics | BCI | MI | task | 32 | 2495 | 2 | 20 | 3083 | 1034 | 500 | local | [Zenodo 7664069 (Batista 2022 NeuRow)](https://doi.org/10.5281/zenodo.7664069) |
| ImaginedHandsOnline | BCI | MI | task | 28 | 1000 | 2 | 10 | 2123 | 1519 | 250 | local | [Harvard Dataverse DVN/GH74ZG (Pan 2025)](https://doi.org/10.7910/DVN/GH74ZG) |
| ImaginedHandsPhysiology | BCI | MI | task | 64 | 1536 | 2 | 52 | 7880 | 2640 | 512 | local | [GigaDB 100295 (Cho 2017)](https://doi.org/10.5524/100295) |
| ImaginedHandsRobot | BCI | MI | task | 32 | 1000 | 2 | 12 | 2880 | 2880 | 250 | local | [Zenodo 5882500 (Farabbi 2020)](https://doi.org/10.5281/zenodo.5882500) |
| ImaginedHandsStroke | BCI | MI | task | 29 | 2000 | 2 | 46 | 1400 | 440 | 500 | local | [Figshare 21679035 v5 (Liu 2024)](https://doi.org/10.6084/m9.figshare.21679035.v5) |
| ImaginedLeftRightHand | BCI | MI | task | 60 | 800 | 2 | 10 | 1260 | 320 | 200 | local | [Harvard Dataverse DVN/27306 (Weibo 2014)](https://doi.org/10.7910/DVN/27306) |
| ImaginedLeftRightHandRest | BCI | &mdash; | task | 24 | 750 | 3 | 1 | 480 | 240 | 250 | local | [Zenodo 18087806 (NeuroTUM 2025 P2)](https://doi.org/10.5281/zenodo.18087806) |
| ImaginedLimbActions | BCI | MI | task | 18 | 2500 | 4 | 7 | 600 | 240 | 500 | local | [OpenNeuro ds004022 v1.0.0 (Lee 2022)](https://openneuro.org/datasets/ds004022/versions/1.0.0) |
| ImaginedOpenCloseFist | BCI | MI | task | 64 | 640 | 2 | 105 | 2835 | 1890 | 160 | aeon/Zenodo | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| ImaginedRightHandFeet | BCI | MI | task | 16 | 1536 | 2 | 8 | 240 | 80 | 512 | local | [Zenodo 806023 (Barachant 2012 AlexMI)](https://doi.org/10.5281/zenodo.806023) |
| ImaginedRightHandFeetRest | BCI | &mdash; | task | 24 | 750 | 3 | 1 | 150 | 40 | 250 | local | [Zenodo 18087806 (NeuroTUM 2025 P1)](https://doi.org/10.5281/zenodo.18087806) |
| ImaginedSitStand | BCI | MI | task | 17 | 1250 | 4 | 32 | 3200 | 3200 | 250 | aeon/Zenodo | [OpenNeuro ds005342 (Triana-Guzman 2024)](https://openneuro.org/datasets/ds005342) |
| InnerSpeech | BCI | Speech | task | 128 | 3584 | 4 | 9 | 250 | 200 | 1024 | aeon/Zenodo | [OpenNeuro ds003626 v2.1.0 (Nieto 2022)](https://openneuro.org/datasets/ds003626/versions/2.1.0) |
| InternalAttention | Psy | Cognitive | task | 32 | 500 | 2 | 20 | 6071 | 2093 | 250 | local | [OpenNeuro ds002691 v1.1.0 (Delorme)](https://openneuro.org/datasets/ds002691/versions/1.1.0) |
| LearningDifficulties | Med | Clinical | resting (open) | 32 | 1024 | 2 | 75 | 1680 | 570 | 256 | local | [OpenNeuro ds006260 v1.0.1 (Corona-Gonzalez)](https://openneuro.org/datasets/ds006260/versions/1.0.1) |
| LongIntervalTask | Med | &mdash; | task | 63 | 4750 | 2 | 139 | 1660 | 1120 | 500 | aeon/Zenodo | [OpenNeuro ds004579 (Singh 2023, 7 s)](https://openneuro.org/datasets/ds004579) |
| MatchWords | Psy | &mdash; | task | 156 | 1500 | 2 | &mdash; | 360 | 360 | 1000 | local | [OpenNeuro ds004276 v1.0.0 (MEG)](https://openneuro.org/datasets/ds004276/versions/1.0.0) |
| MatchingPennies | Psy | ME | task | 10 | 10000 | 2 | 7 | 700 | 700 | 5000 | aeon/Zenodo | [GIN sappelhoff/eeg-matchingpennies (2018)](https://gin.g-node.org/sappelhoff/eeg_matchingpennies) |
| MentalArithmetic | BCI | Cognitive | task | 19 | 1000 | 2 | 36 | 1515 | 192 | 200 | local | [PhysioNet eegmat v1.0.0 (Zyma 2019)](https://physionet.org/content/eegmat/1.0.0/) |
| MigraineRest | Med | Clinical | resting (open) | 128 | 2048 | 2 | 33 | 1920 | 750 | 512 | local | [CMU KiltHub 12636731 (Chamanzar 2020)](https://doi.org/10.1184/R1/12636731) |
| MindReading | BCI | &mdash; | task | 204 | 200 | 5 | &mdash; | 727 | 653 | 200 | aeon/Zenodo | [ICANN/PASCAL2 Mind Reading 2011 (MEG)](https://research.cs.aalto.fi/pml/info/Klami11meg2.shtml) |
| MoralConflict | Psy | Cognitive | task | 32 | 512 | 4 | 31 | 2488 | 866 | 512 | local | [OpenNeuro ds004860 v1.0.0](https://openneuro.org/datasets/ds004860/versions/1.0.0) |
| MotorImagery | BCI | &mdash; | task | 64 | 3000 | 2 | &mdash; | 278 | 100 | 1000 | aeon/Zenodo | [BCI Comp III Dataset I (ECoG)](https://www.bbci.de/competition/iii/desc_I.html) |
| MultitaskWorkload | Psy | Cognitive | task | 61 | 500 | 3 | 15 | 9834 | 3576 | 250 | local | [Zenodo 5055046 (Hinss Neuroergonomics 2021)](https://doi.org/10.5281/zenodo.5055046) |
| NBackAudioCondition | Psy | &mdash; | task | 16 | 600 | 12 | 23 | 11520 | 5040 | 200 | local | [Tremmel direct deposit (public DOI pending)](nback-location.md) |
| NBackDifficulty | Psy | Cognitive | task | 19 | 375 | 4 | 18 | 5200 | 2000 | 250 | local | [OpenNeuro ds007169 v1.0.5 (Barras & Booth)](https://openneuro.org/datasets/ds007169/versions/1.0.5) |
| NarrativeReward | Psy | Cognitive | task | 30 | 1000 | 4 | 40 | 4319 | 1440 | 1000 | local | [OpenNeuro ds007968 v1.0.0 (MacEwan Univ.)](https://openneuro.org/datasets/ds007968/versions/1.0.0) |
| NaturalisticEmotion | Psy | Cognitive | task | 128 | 1000 | 4 | 9 | 780 | 405 | 250 | local | [OpenNeuro ds003751 v1.0.6 (Mishra DENS)](https://openneuro.org/datasets/ds003751/versions/1.0.6) |
| ObsessiveCompulsiveSymptoms | Med | Clinical | task | 52 | 2000 | 2 | 35 | 7754 | 2660 | 500 | local | [PRED+CT d008 (Gruendler 2009)](https://predict.cs.unm.edu/downloads.php) |
| OpenCloseFist | BCI | ME | task | 64 | 640 | 2 | 105 | 2835 | 1890 | 160 | aeon/Zenodo | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| ParkinsonsPedalling | Med | Clinical | task | 63 | 2000 | 2 | 39 | 2123 | 842 | 500 | local | [PRED+CT d011 (Singh 2020)](https://predict.cs.unm.edu/downloads.php) |
| ParkinsonsReinforcement | Med | Clinical | task | 63 | 2000 | 2 | 56 | 1260 | 420 | 500 | local | [OpenNeuro ds003506 v1.1.0 (Brown 2020)](https://openneuro.org/datasets/ds003506/versions/1.1.0) |
| ParkinsonsRest | Med | Clinical | resting (mixed) | 63 | 2000 | 2 | 55 | 1216 | 420 | 500 | local | [PRED+CT d002 / OpenNeuro ds003490 (Cavanagh 2018)](https://openneuro.org/datasets/ds003490/versions/1.1.0) |
| ParkinsonsRestIowa | Med | Clinical | resting (open) | 60 | 2000 | 2 | 149 | 4598 | 1306 | 500 | local | [OpenNeuro ds004584 v1.0.0 (Singh Iowa)](https://openneuro.org/datasets/ds004584/versions/1.0.0) |
| ParkinsonsRestUCSD | Med | Clinical | resting (open) | 32 | 2048 | 2 | 31 | 1126 | 380 | 512 | local | [OpenNeuro ds002778 v1.0.5 (Rockhill UCSD)](https://openneuro.org/datasets/ds002778/versions/1.0.5) |
| ParkinsonsShortInterval | Med | Clinical | task | 63 | 2750 | 2 | 139 | 1660 | 1120 | 500 | aeon/Zenodo | [OpenNeuro ds004579 (Singh 2023, 3 s)](https://openneuro.org/datasets/ds004579) |
| ParkinsonsWalking | Med | Clinical | task | 53 | 1000 | 2 | 133 | 6493 | 2100 | 250 | local | [OpenNeuro ds007526 v1.0.2 (Katzir PD-EEG)](https://openneuro.org/datasets/ds007526/versions/1.0.2) |
| PostCovidRest | Med | Clinical | resting (closed) | 19 | 400 | 2 | 172 | 25319 | 11216 | 200 | local | [OpenNeuro ds007823 / ds008082](https://openneuro.org/datasets/ds008082) |
| PostCovidVigilance | Med | Clinical | task | 127 | 4000 | 2 | 97 | 1800 | 625 | 1000 | local | [OpenNeuro ds007605 v1.0.0 (Neumann EPOC)](https://openneuro.org/datasets/ds007605/versions/1.0.0) |
| ProbabilisticFeedback | Psy | Cognitive | task | 59 | 500 | 4 | 25 | 2877 | 1120 | 500 | local | [OpenNeuro ds003753 v1.1.0 (Brown 2022)](https://openneuro.org/datasets/ds003753/versions/1.1.0) |
| PronouncedSpeech | BCI | Speech | task | 128 | 3584 | 4 | 9 | 250 | 200 | 1024 | aeon/Zenodo | [OpenNeuro ds003626 v2.1.0 (Nieto 2022)](https://openneuro.org/datasets/ds003626/versions/2.1.0) |
| PsychosisRestCohort1 | Med | Clinical | resting (open) | 61 | 4000 | 2 | 82 | 4657 | 1601 | 1000 | local | [OpenNeuro ds003944 v1.0.1 (Phalen FEP 1)](https://openneuro.org/datasets/ds003944/versions/1.0.1) |
| PsychosisRestCohort2 | Med | Clinical | resting (open) | 61 | 4000 | 2 | 61 | 3472 | 1239 | 1000 | local | [OpenNeuro ds003947 v1.0.1 (Phalen FEP 2)](https://openneuro.org/datasets/ds003947/versions/1.0.1) |
| PythonCodeReading | Psy | Cognitive | task | 32 | 334 | 4 | 61 | 7177 | 2560 | 256 | local | [OpenNeuro ds004771 v1.0.0 (Kuo & Prat)](https://openneuro.org/datasets/ds004771/versions/1.0.0) |
| RestingEyeState | BCI | Cognitive | resting (mixed) | 16 | 5120 | 2 | 19 | 140 | 50 | 512 | local | [Zenodo 2605110 (Rodrigues 2017 Alpha Waves)](https://doi.org/10.5281/zenodo.2605110) |
| SchizophreniaConflict | Med | Clinical | task | 60 | 4000 | 2 | 76 | 1680 | 600 | 1000 | local | [PRED+CT d004 (Albrecht 2019)](https://predict.cs.unm.edu/downloads.php) |
| SchizophreniaMotion | Med | Clinical | task | 61 | 3600 | 2 | 40 | 870 | 330 | 1200 | local | [OpenNeuro ds004367 v1.0.2 (Rouy Meta-RDK)](https://openneuro.org/datasets/ds004367/versions/1.0.2) |
| SchizophreniaUltimatum | Med | Clinical | task | 128 | 3072 | 2 | 43 | 768 | 264 | 2048 | local | [OpenNeuro ds004000 v1.0.0 (Padee Fribourg)](https://openneuro.org/datasets/ds004000/versions/1.0.0) |
| SelfRegulationSCP1 | BCI | ERP | task | 6 | 896 | 2 | &mdash; | 268 | 293 | 256 | aeon/Zenodo | [BCI Comp II Dataset Ia (Birbaumer 1999)](https://www.bbci.de/competition/ii/tuebingen_desc_i.html) |
| SelfRegulationSCP2 | BCI | ERP | task | 7 | 1152 | 2 | &mdash; | 200 | 180 | 256 | aeon/Zenodo | [BCI Comp II Dataset Ib (Birbaumer 1999)](https://www.bbci.de/competition/ii/tuebingen_desc_ii.html) |
| SemanticTargets | Psy | Cognitive | task | 30 | 200 | 2 | 30 | 8780 | 3191 | 200 | local | [OpenNeuro ds005383 v1.0.0 (TMNRED)](https://openneuro.org/datasets/ds005383/versions/1.0.0) |
| SentenceViolations | Psy | Cognitive | task | 29 | 500 | 5 | 64 | 8640 | 2880 | 500 | local | [OpenNeuro ds008711 v1.0.0 (Holcomb SDSU)](https://openneuro.org/datasets/ds008711/versions/1.0.0) |
| Sleep | Psy | &mdash; | sleep | 1 | 178 | 5 | 82 | 2394 | 1205 | 100 | aeon/Zenodo | [PhysioNet sleep-edfx / TF-C SleepEEG](https://physionet.org/content/sleep-edfx/) |
| SleepDeprivationRest | Psy | Cognitive | resting (open) | 61 | 2000 | 2 | 68 | 3060 | 1020 | 500 | local | [OpenNeuro ds004902 v1.0.8 (Xiang 2024)](https://openneuro.org/datasets/ds004902/versions/1.0.8) |
| SongFamiliarity | Psy | Cognitive | task | 32 | 3000 | 2 | 29 | 700 | 750 | 1000 | aeon/Zenodo | [OpenNeuro ds005876 (Girard 2025)](https://openneuro.org/datasets/ds005876) |
| SpatialAttention | Psy | Cognitive | task | 30 | 1024 | 2 | 40 | 9607 | 3200 | 1024 | local | [ERP CORE N2pc / OpenNeuro ds003065 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| SpellerFlashes | BCI | ERP | task | 8 | 205 | 2 | 10 | 12600 | 12600 | 256 | local | [BNCI 003-2015 (Guger 2009)](https://bnci-horizon-2020.eu/database/data-sets) |
| SternbergMemory | Psy | Cognitive | task | 69 | 500 | 3 | 23 | 1534 | 558 | 250 | local | [OpenNeuro ds004117 v1.0.1 (Onton & Makeig)](https://openneuro.org/datasets/ds004117/versions/1.0.1) |
| StrokeHandCues | Med | Clinical | task | 58 | 4000 | 2 | 18 | 520 | 200 | 1000 | local | [Zenodo 19599466 (Pardo-Garcia 2026)](https://doi.org/10.5281/zenodo.19599466) |
| StylisedFaceEmotion | Psy | Cognitive | task | 28 | 450 | 3 | 26 | 5700 | 2100 | 500 | local | [OpenNeuro ds004324 v1.0.0 (Barradas Chacon 2023)](https://openneuro.org/datasets/ds004324/versions/1.0.0) |
| SymbolAttention | BCI | ERP | task | 8 | 256 | 2 | 19 | 521259 | 175180 | 256 | local | [OpenNeuro ds003190 v1.0.1 (Chailloux 2020)](https://openneuro.org/datasets/ds003190/versions/1.0.1) |
| TBIAuditoryOddball | Med | Clinical | task | 61 | 500 | 3 | 87 | 4848 | 1748 | 500 | local | [OpenNeuro ds003522 v1.1.0 (Cavanagh & Quinn)](https://openneuro.org/datasets/ds003522/versions/1.1.0) |
| TaskStress | Psy | Cognitive | task | 32 | 640 | 4 | 40 | 1800 | 600 | 128 | local | [Figshare 14562090 v1 (Ghosh 2022 SAM40)](https://doi.org/10.6084/m9.figshare.14562090.v1) |
| VerbalWorkingMemory | Psy | Cognitive | task | 19 | 1000 | 6 | 155 | 13910 | 4676 | 500 | local | [OpenNeuro ds003655 v1.0.2 (Pavlov & Kotchoubey)](https://openneuro.org/datasets/ds003655/versions/1.0.2) |
| VideoEmotions | Psy | Cognitive | task | 25 | 2000 | 8 | 123 | 15629 | 3588 | 200 | local | [Synapse syn50614194 (FACED)](https://www.synapse.org/Synapse:syn50614194) |
| VisualSpeech | BCI | Speech | task | 128 | 3584 | 4 | 9 | 250 | 200 | 1024 | aeon/Zenodo | [OpenNeuro ds003626 v2.1.0 (Nieto 2022)](https://openneuro.org/datasets/ds003626/versions/2.1.0) |
| VisualSubjects | BCI | ERP | task | 16 | 512 | 2 | 64 | 42189 | 18826 | 512 | local | [Zenodo 3266223 (Korczowski 2019 BI2014a)](https://doi.org/10.5281/zenodo.3266223) |
| VisualSymmetry | Psy | Cognitive | task | 64 | 512 | 2 | 24 | 2879 | 960 | 512 | local | [OpenNeuro ds004347 v1.0.0 (Makin SPN1)](https://openneuro.org/datasets/ds004347/versions/1.0.0) |
| WalkingTargets | BCI | ERP | task | 42 | 100 | 2 | 15 | 3600 | 900 | 100 | local | [OSF pq7vb (BCI Comp 2020 Track 5)](https://osf.io/pq7vb/) |
| WirelessFlicker | BCI | VEP | task | 14 | 640 | 5 | 11 | 1000 | 375 | 128 | local | [Figshare 3413851 v3 (MAMEM III)](https://doi.org/10.6084/m9.figshare.3413851.v3) |
| WordRelatedness | Psy | Cognitive | task | 30 | 1024 | 2 | 40 | 3600 | 1200 | 1024 | local | [ERP CORE N400 / OpenNeuro ds003068 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| ZosterNeuralgiaSleep | Med | Clinical | sleep | 19 | 1024 | 2 | 58 | 1290 | 450 | 256 | local | [OpenNeuro ds007181 v1.0.1 (Li ZAN PSG)](https://openneuro.org/datasets/ds007181/versions/1.0.1) |
<!-- DATASETS:END -->

## Additional local preparations

<!-- PREDCT:START -->
### ParkinsonsRest

Parkinson's disease versus controls at rest. One OFF-medication visit per patient and control visit 1: 27 patients and 28 controls. Author-rejected patient 803/OFF visit 1 is excluded. Both native eye conditions are retained. Consecutive marker sequences prevent an isolated marker in control 896 from introducing instruction-period windows.

1,216 train / 420 test cases; 63 EEG channels,
2000 samples at 500 Hz. Four-second non-overlapping windows,
float64 microvolts and a fixed class-stratified participant split. No shared
participants, duplicate cases or archived validation partition. Data licence:
PDDL-1.0 verified against the original PRED+CT catalogue and pinned mirror.
No constant/effectively flat sensors required removal.
Files: `D:/Data/EEG/ParkinsonsRest/`. See
[provenance, metadata and validation](predct-preparation.md).

### ObsessiveCompulsiveSymptoms

High versus low obsessive-compulsive symptoms in 35 students (12 high, 23 low), using an OCI score threshold of 21. This is not a clinical OCD diagnosis task. The 11 processed `_ready` recordings are excluded because their processing history is uncertain and five yield impossible sample counts under the chosen reader. The native 64 EEG channels become 52 after the global flat-channel removal; HEOG, VEOG and EKG are excluded.

7,754 train / 2,660 test cases; 52 EEG channels,
2000 samples at 500 Hz. Four-second non-overlapping windows,
float64 microvolts and a fixed class-stratified participant split. No shared
participants, duplicate cases or archived validation partition. Data licence:
PDDL-1.0 verified against the original PRED+CT catalogue and pinned mirror.
12 sensors removed under the archive flat-channel policy.
Files: `D:/Data/EEG/ObsessiveCompulsiveSymptoms/`. See
[provenance, metadata and validation](predct-preparation.md).

### ParkinsonsPedalling

Parkinson's disease versus controls during a lower-limb pedalling recording. All 39 participants (26 PD, 13 controls) are retained. Native Aa/Bb/Cc labels are preserved; X/Y/Z accelerometers are excluded.

2,123 train / 842 test cases; 63 EEG channels,
2000 samples at 500 Hz. Four-second non-overlapping windows,
float64 microvolts and a fixed class-stratified participant split. No shared
participants, duplicate cases or archived validation partition. Data licence:
PDDL-1.0 verified against the original PRED+CT catalogue and pinned mirror.
No constant/effectively flat sensors required removal.
Files: `D:/Data/EEG/ParkinsonsPedalling/`. See
[provenance, metadata and validation](predct-preparation.md).

<!-- PREDCT:END -->

### ImaginedGripForce

Imagine squeezing the right hand at **10%, 40% or 70% of maximum voluntary
contraction**. This is MartinezPeon2024 / Figshare `25773342` version 1, ten
participants in one documented session each. The preparation has 240 training
and 60 test cases, each with 14 EEG channels and 640 samples (5 seconds at 128 Hz).
Original participants `001`-`008` train and `009`-`010` test; all three classes
are balanced. No validation partition is archived.

Native microvolt values are preserved in float64, with no filtering or resampling.
No constant/effectively flat sensors or duplicate cases were found. Channel names
come from the documented column mapping; cue times are inferred from the fixed
protocol, not recorded triggers. Files and ordered sidecars are in
`D:/Data/EEG/ImaginedGripForce/`. See [provenance, extraction and validation](imagined-grip-force-preparation.md).

### ImaginedHandsStroke

Liu2024 adds imagined left/right hand grasping in acute stroke patients:
1400 train / 440 test cases, 46 retained release IDs, 29 EEG channels and
2000 samples at 500 Hz. Source IDs 05/15/49 are excluded as known derived
products, and 43 is excluded for ambiguous native stage markers. The source
licence is CC BY 4.0. See [source evidence, extraction and validation](imagined-hands-stroke-preparation.md).

### Four further open MOABB conversions

RestingEyeState (Rodrigues2017), GameTargets (BrainForm), CodedFlickerTargets
(Castillos2023) and ImaginedHandTraining (Kumar2024) are prepared in
`D:/Data/EEG/` with ordered sidecars and validated subject splits. All four original
data releases are CC BY 4.0. See [task descriptions, source identities, sensor
harmonisation and measured validation](open-moabb-conversions.md).

### Other local preparations

The local additions use the same `Name/Name_TRAIN.ts`, `Name_TEST.ts` layout,
with ordered channel information, case metadata, provenance and validation
sidecars. Original validation is appended to training; test membership is retained.
The three OpenEEGBench preparations below have passed full signal/label readback, subject-separation and duplicate
checks, plus an aeon load/fit/predict compatibility check. They are prepared for
local research, with source terms and release-review notes included in each folder.

| Dataset | Domain | Channels | Length | Classes | Subjects | Train | Test | Hz |
|---|---|---|---|---|---|---|---|---|
| ImaginedHandFeetTongue | BCI | 22 | 800 | 4 | 9 | 3456 | 1728 | 200 |
| ClinicalSleepStages | Med | 6 | 6000 | 5 | 82 | 64889 | 8803 | 200 |
| VideoEmotions | Psy | 25 | 2000 | 8 | 123 | 15629 | 3588 | 200 |

### Compact MOABB additions

Six further source collections have been prepared with subject IDs on every
case, ordered sensor metadata, source checksums and exact float64 exports.
All cases are in microvolt numeric scale. See the
[full preparation and provenance report](small-moabb-preparations.md).

- **FlickerTargets:** Nakanishi2015, identify one of 12 attended flicker targets.
  Ten subjects, 8 channels ? 1114 points at 256 Hz, 1440/360 subject-disjoint cases.
- **ImaginedHandSides:** BCI IV 2b, imagined left/right hand movement. Nine subjects,
  3 bipolar channels ? 1125 points at 250 Hz, 3680/2840 cases. Original first-three/
  last-two session protocol intentionally shares subjects.
- **SpellerFlashes:** BNCI2015_003, attended/unattended visual speller flashes.
  Ten subjects, 8 channels ? 205 points at 256 Hz, 12600/12600 cases. Original
  train/test runs intentionally share subjects; character and row/column modes
  are identified in the metadata.
- **ImaginedHandsFeet:** Zhou2016, imagined left hand, right hand or feet. Four
  subjects, 13 channels ? 1250 points at 250 Hz, 1365/435 subject-disjoint cases.
  Fp2 was removed globally after three saturated constant windows were found;
  all cases and the original 14-channel source remain available.
- **ALSAttention:** BNCI2014_008, attended/unattended speller flashes in eight ALS
  participants. This predicts attention, not ALS diagnosis. Eight channels ? 256
  points at 256 Hz, 14400/19200 calibration/feedback cases; subjects intentionally
  occur in both partitions.
- **WirelessFlicker:** MAMEM3, attend one of five simultaneous flickering boxes.
  Eleven subjects, 14 wireless channels ? 640 points at 128 Hz, 1000/375
  subject-disjoint cases. Original sensor names/units and exact trial markers
  are recovered from each native file. Source a?e blocks are not asserted as
  five separate acquisition visits.

All six passed complete numeric readback, row/label/count and sensor-order
checks, with zero cross-partition signal duplicates or overlapping recording
intervals and successful aeon load/fit/predict checks. Source-specific licence
and missing-metadata notes accompany each dataset. No validation split is
archived, and no data have been uploaded.

### FlickerSymbols

Classify which of **40 frequency/phase-coded visual symbols** is attended, from
Wang2016 / the Tsinghua SSVEP Benchmark. There are 35 participants, one session
and six blocks per person. All 8400 native six-second epochs are retained:
64 channels ? 1500 points at 250 Hz, in microvolt numeric scale with exact
float64 decimal export. Source acquisition was at 1000 Hz. There is no added
filtering, demeaning, reference change, gain, crop or resampling.

The fixed subject-disjoint split has 6240 training and 2160 test cases, balancing
experienced/novice groups. Labels 1?40 retain the source target indices;
frequency and phase are in the sidecars. Original channel names and polar
positions are retained, including CB1/CB2 without unverified aliases. See the
[preparation and provenance report](flicker-symbols-preparation.md) for source
terms, unavailable recording offsets and the different original block protocol.
Files are in `D:/Data/EEG/FlickerSymbols/`.

### ImaginedHandFeetTongue

Classify four imagined movements: **left hand, right hand, both feet and tongue**.
The source is BCI Competition IV dataset 2a, also known as BNCI2014_001 or the
Graz four-class motor-imagery dataset. Nine people completed two recording
sessions. Our fixed split uses subjects 1â€“6 for training and 7â€“9 for test, keeping
both sessions within each person's assigned partition. Each case is four seconds
of 22 EEG channels, resampled upstream from 250 to 200 Hz; the original EOG
channels are excluded. Labels are feet=0, left hand=1, right hand=2, tongue=3.

Previously stored locally as `BCIIV2a`. The [original publisher](https://bnci-horizon-2020.eu/database/data-sets)
specifies CC BY-ND 4.0; release of the upstream processed signals needs review.
The folder is `D:/Data/EEG/ImaginedHandFeetTongue/`.

### ClinicalSleepStages

Classify overnight clinical EEG into **Wake, N1, N2, N3 and REM** sleep stages.
This preparation comes from ISRUC-Sleep, a separate collection from the
Sleep-EDF-derived `Sleep` problem. The fixed protocol retains 82 cohort-I
participants: 72 for training and 10 for test. Each case is 30 seconds of six
EEG derivations at 200 Hz. Their true array order is
`C3-M2, C4-M1, F3-M2, F4-M1, O1-M2, O2-M1`; the sidecars retain the inverse
mapping from the unrelated electrode names assigned upstream. Stage labels are
Wake=0, N1=1, N2=2, N3=3, REM=4. Second-scorer labels are retained where supplied.

Previously stored locally as `ISRUCSleep`. The [original source](https://sleeptight.isr.uc.pt/)
provides research access; redistribution permission remains unverified.
The folder is `D:/Data/EEG/ClinicalSleepStages/`. Full arrays occupy 10.61 GB as
float32 or 21.22 GB as float64, before loading overhead and classifier memory.

### VideoEmotions

Classify EEG recorded while participants watched emotion-eliciting video clips.
The source is FACED, the Finer-grained Affective Computing EEG Dataset, with 123
participants. This pinned preparation contains **anger, disgust, fear, sadness,
amusement, inspiration, joy and tenderness**. Neutral is absent upstream, so
there are eight observed classes. Original codes `0,1,2,3,5,6,7,8` are preserved;
the missing Neutral code is 4. Each case is ten seconds of 25 selected EEG
channels at 200 Hz. Training uses source subjects 000â€“099 and test uses 100â€“122.
Video identifiers are retained in the case metadata.
The upstream export had 26 channels; F8 (original index 6) was subsequently
removed globally after the flat-channel audit. Units remain microvolts.

Previously stored locally as `FACED`. See the [original study](https://doi.org/10.1038/s41597-023-02650-w)
and [data-specific CC BY 4.0 evidence](https://doi.org/10.1016/j.neuroimage.2024.120890).
The original Synapse terms remain a release-review item. The folder is
`D:/Data/EEG/VideoEmotions/`.

Full pins, processing, metadata completeness and local preparation commands are
in [the preparation guide](openeegbench-local-preparations.md).

### ImaginedLeftRightHand

Classify **imagined left-hand versus right-hand movement** from the Weibo Yi
2014 study, originally released as *EEG data of simple and compound limb motor
imagery*. This preparation retains two of the original seven classes. Ten
participants contribute four-second windows of 60 EEG channels at 200 Hz;
subjects 1â€“8 form training and 9â€“10 form test. There are 1,260 training and 320
test cases, balanced between the two classes. Source labels 1=left hand and
2=right hand are retained alongside the exported text labels. The sidecars give
participant IDs, source files, original trial indices and crop boundaries.

Previously stored locally as `Weibo2014`. Source data:
[Harvard Dataverse, DOI 10.7910/DVN/27306](https://doi.org/10.7910/DVN/27306), CC0;
[Yi et al. (2014)](https://doi.org/10.1371/journal.pone.0114853).
The folder is `D:/Data/EEG/ImaginedLeftRightHand/`.

### ImaginedRightHandFeet

Classify **imagined right-hand versus both-feet movement** from the AlexMI source
dataset. The current preparation retains two classes and excludes Rest. Eight
participants contribute three-second windows of 16 EEG channels at 512 Hz;
subjects 1â€“6 form training and 7â€“8 form test. There are 240 training and 80 test
cases, balanced between right-hand and feet imagery. Participant IDs, source
recordings, event samples and crop information are retained in the sidecars.
Source: [Alexandre Barachant's dataset](https://doi.org/10.5281/zenodo.806023).
The previous local name is `AlexMI`; files are now in
`D:/Data/EEG/ImaginedRightHandFeet/`.

### NBackAudioCondition

Data attributed to **Christoph Tremmel**. **More information to follow.**
Classify the joint condition of an N-back working-memory level (0-, 1- or 2-back)
and one of four audio conditions (codes 0-3). The twelve unchanged original labels
are `10 * audio_condition + nback_level`: `0,1,2,10,11,12,20,21,22,30,31,32`.
Audio-condition descriptions are pending.

The source has 25 participants with 720 trials each. Participants 10 and 16 are
excluded, retaining 23; the archive owner confirmed the subject blocks and
exclusions. The existing NBack subject split is preserved: 16 people / 11,520 cases
for training, seven / 5,040 for test, with 960 / 420 per joint class. Each case has
16 channels and 600 timepoints at 200 Hz (3 seconds), confirmed by the archive
owner on 9 November 2026. Signal values, channel-axis order and source order
within partitions are preserved, with no filtering or resampling added.

The folder is `D:/Data/EEG/NBackAudioCondition/`, with ordered case tables,
component labels, source row indices, participant strings, provenance, validation
and a hashed manifest. Older NBack, NBackR and noise-subset preparations use the
same collection. Sensor names, sessions, original recording boundaries,
publication and data licence are pending. Channel indices are not anatomical
names. See [NBack provenance](nback-location.md).

### VisualSubjects

Classify **attended-target versus non-target flashes** in the Brain Invaders 2014a
visual P300 task, also known as BI2014a or BrainInvaders2014a. This is a new source
collection for EEGBench, from Korczowski et al. (2019),
[Zenodo v1, DOI 10.5281/zenodo.3266223](https://doi.org/10.5281/zenodo.3266223).
The original data record explicitly declares **CC BY 4.0**.

All 64 distributed participants are retained. Subjects `01`-`48` form training
and `49`-`64` form test; this is an EEGBench-defined subject split, with no separate
validation partition. Each case is one second of 16 EEG channels at the native
512 Hz, giving 512 timepoints. Original codes are `1=NonTarget`, `2=Target`.
Target and non-target counts are imbalanced; there is no class subsampling.

The original header order is `Fp1, Fp2, F5, AFZ, F6, T7, Cz, T8, P7, P3, PZ, P4,
P8, O1, Oz, O2`. We retain **F5/F6**, recording the conflict with the loaders'
F3/F4 aliases. Arrays are not reordered. No filtering, resampling, baseline or
reference change is added; float32 conversion is documented and validated.

The folder is `D:/Data/EEG/VisualSubjects/`, with aligned case tables, source
participant/file/event identifiers, original sample/time bounds, ordered sensor
metadata, attribution, source snapshots and validation manifests. Overlapping
epochs stay within one participant's assigned partition. Physical game-session
boundaries and individual sensor positions remain unavailable; loader session/run
`0/0` are kept separately. See [preparation and provenance](moabb-preparations.md).

### FlickerAttention

Classify attention to **13, 17 or 21 Hz flickering LEDs, or rest**, from
Kalunga2016 / SSVEP-exoskeleton. The original [Zenodo v1 release](https://zenodo.org/records/2392979)
specifies CC BY 4.0. The preparation retains 12 participant IDs and 29 distinct
recordings after documented duplicate exclusions, including a numeric duplicate
that the MOABB loader still includes. Subjects 01-09 form training (576 cases),
10-12 form test (352 cases); all four classes are balanced. Each case has eight
EEG channels by 512 points: [2,4) seconds after a FIF marker, at 256 Hz.

Native order is `Oz, O1, O2, PO3, POz, PO7, PO8, PO4`. Original codes are
`1=rest, 2=13Hz, 3=21Hz, 4=17Hz`, preserving the source's corrected frequency
mapping. Files are in `D:/Data/EEG/FlickerAttention/`, with recovered participant,
recording, measurement-time and event/sample metadata. Source FIF millivolt (`mV`)
values are rescaled by `1e3` in `float64` to archive-standard microvolts (`uV`),
with explicit sensor-position caveats retained. See
[source audit and preparation](kalunga-preparation.md) and
[validation summary](kalunga-local-results.json).

### WordRelatedness

Classify **semantically related versus unrelated visual word pairs** from the
ERP CORE N400 experiment, a separate recording collection from the auditory MEG
MatchWords problem. All 40 participants are retained: 001-030 for training
(3,600 cases), 031-040 for test (1,200 cases). Classes are balanced. Each case has
30 EEG channels by 1,024 timepoints, one second at the native 1,024 Hz around the
target-word marker. Three EOG channels are excluded from features but retained
in sensor metadata. No filtering, baseline, resampling or reference change is added.

Files are in `D:/Data/EEG/WordRelatedness/`, with ordered channel names/types,
millimetre electrode coordinates, participant demographics, original event and
urevent IDs, word-list conditions, prime/response information and sample bounds.
The original one-based EEGLAB latencies are converted explicitly to zero-based
array indices. Original LICENSE and the authors' website specify **CC BY-SA 4.0**;
conflicting CC0/CC BY metadata are preserved and documented. See
[provenance and preparation](word-relatedness-preparation.md) and
[validation summary](word-relatedness-local-results.json).

### Other additions

- **MentalArithmetic:** arithmetic versus eyes-closed rest; PhysioNet EEGmat,
  36 participants, 19 EEG channels and five-second windows at 200 Hz.
- **ImaginedCommands:** five imagined spoken commands; BCI Competition 2020
  Track 3, 15 participants, 64 channels and three-second trials at 200 Hz.
  Its fixed run split intentionally includes each participant in train and test.
- **ChildhoodSeizures:** seizure versus background EEG; CHB-MIT, 22 known people,
  17 bipolar derivations and ten-second windows at 200 Hz. These three sources
  are described in [Additional EEG datasets](additional-datasets.md).
- **PostCovidRest** *(formerly `CovidSurvivors`)*: COVID-survivor versus close-contact cohort membership
  during eyes-closed resting EEG, using 19 channels and two-second windows at 200 Hz. The local split retains
  172 participants; the target is cohort membership.
- **MatchWords:** semantic-relatedness Yes/No judgements following auditory
  words, from [OpenNeuro ds004276](https://openneuro.org/datasets/ds004276/versions/1.0.0).
  Cases have 156 retained MEG channels and 1,500 points, in femtotesla after
  removing constant original axis 55 and applying a gain of 1e15. The source roster lists 18 people,
  but local case-to-person IDs and independently verified array channel identities
  are unavailable; the table leaves the retained participant count unspecified.

### ArmMovements and ImaginedArmMovements

Ofner2017 contributes two seven-class problems: executed and imagined right
upper-limb movements. Both retain elbow flexion/extension, forearm supination/
pronation, hand closing/opening and rest. Each has 15 participants, 61 EEG
channels and 1,536 samples per case (three seconds at 512 Hz), with 4,620 training
and 1,680 test cases. Participants `01`â€“`11` train and `12`â€“`15` test in both tasks.
There is no validation split.

They use different recording days from the same people. Each problem has one
session and ten runs per person; the source study has two sessions per person
across tasks. Do not count these as independent participant cohorts or repeat
imagery sessions. Files are in `D:/Data/EEG/ArmMovements/` and
`D:/Data/EEG/ImaginedArmMovements/`, under the original CC BY 4.0 data licence.

Aligned case sidecars retain subject/session/run, original class events, sample
bounds and labels. Sensor sidecars preserve the exact channel order. Generic
names in participant 1's execution files are mapped using the publisher's table,
without reordering signals. No filtering, resampling, scaling or reference change
is added; ambiguous original unit metadata are explicitly flagged. See the
[source, conversion and metadata report](ofner-preparations.md).

### CodedSymbols

Thielen2021's offline visual-speller task: predict the attended target among
20 coded symbols. Thirty participants each contribute one session with five
blocks of 20 trials. Cases have eight EEG channels and 16,128 samples (31.5 seconds
at the original 512 Hz). Training participants `01`â€“`22` contribute 2,200 cases;
test participants `23`â€“`30` contribute 800. All original target IDs 1â€“20 are retained,
with no validation partition.

Files are in `D:/Data/EEG/CodedSymbols/`, under the original version-3 deposit's
CC0 licence, with exact case/subject/session/block/marker metadata and ordered
sensor lists. These are raw-GDF trials; the separate 180 Hz MATLAB buffers are
not used. The STATUS channel is excluded and EEG axes are preserved in order.

The first sensor is labelled Fpz from the original `.loc` file, but other source
materials say Fp1 or Fz. Its physical identity is explicitly flagged as unresolved;
all aliases and template positions are preserved. See the
[source, conversion and metadata report](coded-symbols-preparation.md).

## Lists

```python
from neuroverse.datasets import (
    by_domain,
    by_type,
    local_only,
    metadata,
    neuroverse,
    neuroverse_90,
    neuroverse_114,
    neuroverse_open,
    neuroverse_paper,
)

len(neuroverse)        # 128, the full archive registry
len(neuroverse_90)     # 90, the primary 30/30/30 scalp EEG benchmark (neuroverse_study)
len(neuroverse_114)    # 114, the extended open-access scalp EEG study
len(neuroverse_paper)  # 30, the original Rushbrooke et al. (2026) subset
len(local_only)        # 98, prepared additions without automatic aeon downloads
len(neuroverse_open)   # 28, open Zenodo downloads (aeon's 'eeg2026')
by_type("MI")          # 30 strict scalp-EEG motor imagery problems
by_type("Clinical")    # 30 open-access clinical scalp-EEG problems
by_type("Cognitive")   # 30 open-access cognitive and affective scalp-EEG problems
by_domain("Med")       # all registered medical problems
metadata()             # the table above as a DataFrame
```

`neuroverse_open` is the 28-problem automatic-download subset, matching aeon's
`eeg2026`. `local_only` contains 98 additional preparations to load from local
`.ts` files (across `D:/Data/EEG/` and `C:/Data/EEG/`). FibroLiverpool and FibroUEA
require research access through Tony Bagnall and are excluded from the active 90/114
open-access lists while retained in `neuroverse_paper`. `neuroverse_90` (`neuroverse_study`)
defines the primary symmetric `30 / 30 / 30` scalp EEG benchmark, and `neuroverse_114`
defines the extended 114-problem scalp EEG study evaluated on the active leaderboard.

## Downloading and loading

The open datasets are on Zenodo in the
[tsml community](https://zenodo.org/communities/tsml/) and are fetched and cached by
aeon:

```python
from aeon.datasets import load_classification

X_train, y_train = load_classification("Blink", split="train")
X_test, y_test = load_classification("Blink", split="test")
```

`X` has shape `(n_cases, n_channels, n_timepoints)`. Some of these are large:
The current local Alzheimers short variant is 19 channels of 15,000 points a case.
Its retained reported 500 Hz is unverified from the local files.

## The train and test split

Every dataset has a default split, and the leaderboard uses only that. Split
evidence varies by source; consult the sidecars and provenance page.

- For subject-disjoint protocols, no subject has cases on both sides. A classifier
  that learns to recognise a subject or a recording session, rather than the class, gets
  no credit for it.
- ImaginedCommands intentionally shares subjects across its run-based split.
- Single-subject sources may split by session, but the SCP sources have documented
  day/session exceptions.
- Subject indices are supplied where recovered. Some legacy exports, including
  MatchWords, still lack reliable case-to-person mappings.

This is why results here are not resampled. A random or class-stratified resample puts
the same subject in train and test, and scores on it are not comparable to the ones
here. Resampling that keeps subjects together needs the subject index, and is not yet
part of this repository.


## ImaginedHandGestures (MOVING2024)

Imagine opening/closing the right hand, rotating the wrist or tapping fingers,
or rest: four classes from11 participants. TRAIN `(382,17,3000)`, TEST
`(143,17,3000)`,500Hz, whole-subject01-08/09-11 split. Native EDF names/order and
calibration retained, X/Y/Z accelerometers excluded,15 globally flat sensors
removed. Native markers give525 cases, with three expected markers absent.
The movement order is fixed, a source protocol confound. Original
[Zenodo12804784 v1](https://zenodo.org/records/12804784), CC BY4.0;
Mattei et al.(2024), [paper](https://doi.org/10.3390/s24165207).
See [full preparation and metadata](compact-imagery-preparation.md).

## ImaginedArmTasks (Zhang2017)

Nine imagined elbow-centred actions plus rest, including drawer/door opening,
spoon feeding, lifting, cleaning, combing, cutting and picking/placing. TRAIN
`(3240,17,3960)`, TEST `(1080,17,3960)`,1000Hz,12 participants, H1-H9/H10-H12
whole-subject split. Native stimulus captions and codes define the classes;
3.96-second crops stay within every retained cue, one40-sample file-boundary
state fragment excluded. Explicit per-channel gain/offset calibration produces
float64 microvolts; no hemisphere flip or extra filtering/resampling.

**Sensor metadata flag:** all180 native headers have empty ChannelNames. Array
columns remain in their original order, identified only by source_column_00..16.
These are ordinal IDs, not recovered anatomical names. Anatomical correspondence
between recordings is unknown; no guessed EGI mapping or montage is applied.
Published participant demographics are retained separately from native fields.
Original [Figshare5579461 v1](https://doi.org/10.6084/m9.figshare.5579461.v1),
CC BY4.0; Zhang, Yong and Menon(2017),
[paper](https://doi.org/10.1371/journal.pone.0188293).
See [full preparation, validation and limitations](compact-imagery-preparation.md).

MIMED/ImaginedHandsTrunk was downloaded but **not added**: cross-ID copies,
including a conflicting-label waveform, stopped the complete-source conversion.
See [source evidence](mimed-native-quality-audit.json).


## Latest motor imagery preparations

The following three problems are now in **D:/Data/EEG/** after verified transfer
from temporary C:/Temp staging. Existing
problem files/results are unchanged. These add three problems from two source
studies; the two NeuroTUM entries have distinct individual recordings.

### ImaginedRightHandFeetRest (NeuroTUM P1)

Rest, imagined right hand or imagined legs/feet, one tetraplegic participant;
TRAIN `(150,24,750)`, TEST `(40,24,750)`,250Hz. Native sessionsS1-S4 train,S5test.
Intentional within-person session transfer. Exact native XDF sensor spelling,
order and XYZ descriptors retained. Physical coordinate units/reference unknown;
numeric microvolt interpretation inferred, source values unchanged float64.

### ImaginedLeftRightHandRest (NeuroTUM P2)

Rest, imagined left hand or imagined right hand, one healthy participant;
TRAIN `(480,24,750)`, TEST `(240,24,750)`,250Hz. SessionsS1-S2 train,S3test.
Same source study/hardware as P1 but different participant recordings/class map.
The original YAML maps, native markers/sample bounds, clock metadata and shared
participant exception accompany both. No signal/timestamp filtering or resampling.
Original [Zenodo18087806 v1.0.0](https://doi.org/10.5281/zenodo.18087806), CC BY4.0;
Tscherniak et al., [paper](https://doi.org/10.48550/arXiv.2511.23384).
[Full two-problem metadata and validation](neurotum-preparation.md).

### ImaginedHandFootActions (MILimbEEG imagery)

Eight original classes: eyes-open baseline, left/right hand closing, left/right
foot dorsal/plantar flexion, and rest between tasks. TRAIN `(2727,11,500)`, TEST
`(930,11,500)`,125Hz,60 participants; whole-subjectS1-S45/S46-S60 split.
The original source includes a mixed healthy/clinical cohort. Native participant
annotations and exact filename/epoch IDs accompany cases. Sensor identities are
recovered from the author's numbered placement figure, matching checked native
numeric CSV columns; original microvolt numbers unchanged.

**Source-quality subset:** all62ambiguous rest epochs copied across S1/S2 are
excluded symmetrically, without guessing their correct owner; both people retain
unambiguous baseline/imagery trials. S22left-hand trial5 is absent at source.
Five globally flat/effectively flat sensors F4,FC1,Cz,CP1,T8 removed under the
archive policy. Remaining order FC5,F3,Fz,FC6,FC2,T7,CP5,C3,CP2,C4,CP6. Unknown
original continuous offsets/visits stay unknown; R1 is a repetition token.
Original [Mendeley x8psbz3f6x v2](https://doi.org/10.17632/x8psbz3f6x.2), CC BY4.0;
Asanza et al.(2023), [paper](https://doi.org/10.1016/j.dib.2023.109540).
[Complete source audit, exclusions and validation](milimb-preparation.md).


### ImaginedHandsRobot (Farabbi2020)

Left versus right hand/arm motor imagery with first-/third-person Baxter robot
feedback.12participants,3sessions each,144MIrecordings; TRAIN/TEST each
`(2880,32,1000)`,250Hz. Original training-phase recordings form TRAIN and
online-test-phase recordings form TEST. All participants/sessions are intentionally
shared; pooling across days is not unseen-person evaluation or strict chronological
session transfer. Four-second windows start at recorded class cues. Native GDF
calibration is applied in float64 and volts converted to microvolts. Exact32EEG
identities/order and author polar locations come from the original numbered
chanlocs file;3accelerometers and separate rest runs excluded. No additional DSP
or flat-sensor removals. No duplicates; full readback/metadata/aeon checks passed.
Original [Zenodo5882500 v1](https://doi.org/10.5281/zenodo.5882500), CC BY4.0;
[full provenance, protocol and missing metadata](imagined-hands-robot-preparation.md).


### ImaginedGrasps (BCI Competition2020 Track4)

Cylindrical, spherical and lumbrical grasp imagination.15participants across
three days each; TRAIN `(4500,60,1000)`, TEST `(2250,60,1000)`,250Hz. Original
training day then validation day form TRAIN; original test day unchanged, all15
people intentionally shared. Native four-second imagery segment only; deliberately
zeroed test visual-cue interval excluded consistently. Native60EEG names/order
and montage recovered and consistent across45files; FCz reference/Fpz ground
from original organiser PDF. True test labels come from the original organiser
workbook, independently checked against pinned MOABB vectors. Native float64
values unchanged; microvolt interpretation inferred, explicit physical unit and
original continuous offsets unavailable. No EEG removals or duplicate cases.
Original [OSFpq7vb Track4](https://osf.io/pq7vb/), CC BY4.0;
Jeong et al.(2022), [competition review](https://doi.org/10.3389/fnhum.2022.898300).
Distinct recording task from Track3ImaginedCommands and Track5WalkingTargets;
shared project/paper does not prove independent participant cohorts.
[Detailed provenance and validation](imagined-grasps-preparation.md).


### ImaginedHandsEmbodiment (Vagaja2023)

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


### ImaginedHandsHaptics (Batista2022)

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


### ImaginedAnkleRest (PoloHortiguela2025)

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


### ImaginedHandsFeedback (Leeuwis2021)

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

## Further motor imagery preparations

### ImaginedHandsOnline (Pan2025)

10 participants; 2123 training and 1519 test cases, 28 channels x 1000 samples at 250 Hz. Classes: imagined_left_hand, imagined_right_hand.

Original session1 and session2 first30 trials TRAIN, remaining session2 trials TEST; intentional shared participants. No separate validation archive. Native numbers cast to float64; presumed microvolts according to pinned loader, physical unit not embedded. No added filtering, resampling, demeaning, baseline or reference. Native epoch/crop identity retained; original continuous offsets unavailable.

Original source [10.7910/DVN/GH74ZG](https://doi.org/10.7910/DVN/GH74ZG), CC0-1.0. Directly recovered native ordered channel labels. Array-aligned case tables, sensor information, source receipts and all quality exclusions accompany `D:/Data/EEG/ImaginedHandsOnline`. Native and documented/inferred metadata are distinguished. See [pan25 source lock](pan25-to-30-source-lock.json) and [conversion result](pan25-to-30-conversion-result.json).

### ImaginedHandsCrossSession (Pan2023)

14 participants; 2400 training and 960 test cases, 28 channels x 1000 samples at 250 Hz. Classes: imagined_left_hand, imagined_right_hand.

Whole-subject original01-10 TRAIN,11-14 TEST. No separate validation archive. Native numbers cast to float64; presumed microvolts according to pinned loader, physical unit not embedded. No added filtering, resampling, demeaning, baseline or reference. Native epoch/crop identity retained; original continuous offsets unavailable.

Original source [10.7910/DVN/251NOW](https://doi.org/10.7910/DVN/251NOW), CC0-1.0. Unverified anatomical identities: opaque original column IDs. Array-aligned case tables, sensor information, source receipts and all quality exclusions accompany `D:/Data/EEG/ImaginedHandsCrossSession`. Native and documented/inferred metadata are distinguished. See [pan23 source lock](pan23-to-30-source-lock.json) and [conversion result](pan23-to-30-conversion-result.json).

### ImaginedHandPupils (Rozado2015)

30 participants; 1150 training and 400 test cases, 32 channels x 3072 samples at 512 Hz. Classes: imagined_left_hand_grasp, rest.

Whole-subject1-11 and16-26 TRAIN;12-15 and27-30 TEST. No separate validation archive. Explicit native XDF EEG microvolts cast to float64; select32 EEG by native type/order, exclude trigger/EX/AUX. Six seconds at nominal512Hz per cue. Raw common-host timestamps retained; no clock correction, interpolation, filter or reference change. Known noisy subjects retained with flags.

Original source [10.7910/DVN/28932](https://doi.org/10.7910/DVN/28932), CC0-1.0. Directly recovered native ordered channel labels. Array-aligned case tables, sensor information, source receipts and all quality exclusions accompany `D:/Data/EEG/ImaginedHandPupils`. Native and documented/inferred metadata are distinguished. See [rozado source lock](rozado-to-30-source-lock.json) and [conversion result](rozado-to-30-conversion-result.json).

### ImaginedHandsPhysiology (Cho2017)

52 participants; 7880 training and 2640 test cases, 64 channels x 1536 samples at 512 Hz. Classes: imagined_left_hand, imagined_right_hand.

Whole-subject01-39 TRAIN,40-52 TEST. No separate validation archive. Native class-array values cast to float64, presumed microvolts; actual imagery_event onsets define3-second crops. Original trial_sequence values order cases across classes. No mean removal, synthetic gaps or extra DSP. Native coordinates retained; no anatomical names embedded.

Original source [10.5524/100295](https://doi.org/10.5524/100295), CC0-1.0. Opaque original EEG column identifiers; native anatomical names absent. Array-aligned case tables, sensor information, source receipts and all quality exclusions accompany `D:/Data/EEG/ImaginedHandsPhysiology`. Native and documented/inferred metadata are distinguished. See [cho source lock](cho-to-30-source-lock.json) and [conversion result](cho-to-30-conversion-result.json).

### ImaginedHandMusicTempo (Daly2020)

18 participants; 1698 training and 643 test cases, 19 channels x 20000 samples at 1000 Hz. Classes: lower_alpha_imagined_right_hand_squeezing, raise_alpha_relaxation.

Whole-subject01-13 TRAIN,14-18 TEST; all native labelled non-calibration runs retained. No separate validation archive. Original calibrated EDF volts multiplied by1e6 in float64; native BIDS event onsets define20-second cases. Both byte-identical09/15run10 copies excluded because true participant attribution is unresolved; all other unique complete runs retained and strictly audited for duplicates. No extra DSP. Original README CC BY4.0 and dataset_description CC0 discrepancy retained, conservative attribution terms.

Original source [10.18112/openneuro.ds002720.v1.0.1](https://doi.org/10.18112/openneuro.ds002720.v1.0.1), CC-BY-4.0. Directly recovered native ordered channel labels. Array-aligned case tables, sensor information, source receipts and all quality exclusions accompany `D:/Data/EEG/ImaginedHandMusicTempo`. Native and documented/inferred metadata are distinguished. See [daly source lock](daly-to-30-source-lock.json) and [conversion result](daly-to-30-conversion-result.json).

### AlzheimersAuditory

Lahijanian2024 / OpenNeuro ds005048 / EEGDash on005048. 33 participants; 2020/1000 TRAIN/TEST cases, 19 channels x 1000 samples at 250 Hz. Classes: normal, mild_cognitive_impairment, alzheimers_disease.

Participant diagnosis classification during original40Hz auditory stimulation; Normal/MCI/AD, mild+moderate AD merged, unknown-group participants excluded. All complete4second windows within40second Stimulus events, rest excluded. Native250Hz float32 FDT numbers cast to float64; inferred microvolt format convention, no extra DSP. Distributed data already preprocessed; native history/reference/geometry and BIDS differences retained.

Fixed whole-subject within each diagnosis: sorted original IDs, floor0.75*n TRAIN, remainder TEST; known group membership only. Actual memberships saved; no validation archive. Native sensor/history metadata, case-aligned tables, exclusions and validation accompany D:/Data/EEG/AlzheimersAuditory. See [clinical assimilation plan](eegdash-diagnosis-plan.md).

### ParkinsonsRestIowa

Singh et al./Iowa resting eyes-open / OpenNeuro ds004584. 149 participants; 4598/1306 TRAIN/TEST cases, 60 channels x 2000 samples at 500 Hz. Classes: control, parkinsons_disease.

PD/control diagnostic groups from original participant GROUP; full source Rest recordings,4second windows at500Hz, no added DSP. Exact named sensor intersection across149source layouts; Resp and nonshared electrodes excluded explicitly. Native float32 FDT values castfloat64, interpreted as microvolts by EEGLAB convention; BIDS unit/type fields n/a. Source cohort related to existing Iowa interval-timing tasks, distinct rest recordings, not an independent participant study.

Fixed whole-subject within original GROUP: sorted string IDs, floor0.75*n TRAIN, remainder TEST.149subjects, explicit memberships saved; no validation archive Native sensor/history metadata, case-aligned tables, exclusions and validation accompany D:/Data/EEG/ParkinsonsRestIowa. See [clinical assimilation plan](eegdash-diagnosis-plan.md).

### ParkinsonsRestUCSD

UCSD / OpenNeuro ds002778 / EEGDash on002778. 31 participants; 1126/380 TRAIN/TEST cases, 32 channels x 2048 samples at 512 Hz. Classes: healthy_control, parkinsons_disease_off_medication.

Clinically diagnosed PD OFF medication versus controls. Complete non-overlapping4s rest windows, native512Hz,32named scalp channels before flat review. ON medication sessions excluded to keep one acquisition condition and avoid mixing raw with2processed substitutions. Float64 calibrated microvolts; no new DSP. Original README explicitly discourages diagnostic ML on this31person cohort because of small test-group size and clinical heterogeneity; requests pre-publication author contact. User explicitly authorised inclusion9November2026. Benchmark preparation is not evidence of clinical diagnostic validity.

Within hc and pd groups: sorted original string IDs, floor0.75*n TRAIN, remainder TEST; all windows of each participant together, no validation export Native sensor/history metadata, case-aligned tables, exclusions and validation accompany D:/Data/EEG/ParkinsonsRestUCSD. See [clinical assimilation plan](eegdash-diagnosis-plan.md).

### ImaginedFingers (Damm2026)

20 participants; 4481 training and 1500 test cases, 60 channels x 3072 samples at 512 Hz. Classes: `imagined_thumb`, `imagined_index_finger`, `imagined_middle_finger`, `imagined_ring_finger`, `imagined_pinky_finger`.

Fixed whole-subject 75/25 split (`01-09,11,12,14,17,18,19` TRAIN; `10,13,15,16,20` TEST), stratified simultaneously across `sourcedata/counterbalancing_log.json` and `_eeg.json` block-order assignments, handedness (`1` left-handed participant in each partition), and gender, with `sub-18`'s single early-terminated run (`task-random_run-01`, 56 complete cues + 1 incomplete 2,858-sample final cue excluded) placed in TRAIN so TEST has 1,500 exact balanced trials (300 per finger). All four runs per participant (two random-order, two sequential-order) are combined. Of the 62 native scalp EEG channels (`10-05` montage, g.tec GmbH, Linked Mastoids reference; `Ref1`, `Ref2` and `Marker` excluded), `FT8` (9 flat trials) and `TP8` (80 flat trials) were removed globally under the flat-sensor policy (`std <= 1e-7 uV`), leaving 60 channels in native header order; calibrated EDF volts are multiplied by `1e6` in `float64` with no filtering, resampling, demeaning or rereferencing. Every 6-second cue block (`3..7` -> `1..5`) is cross-verified 100% sample-for-sample between the embedded EDF `Marker` channel and BIDS `_events.tsv` (whose `onset` column was divided by `512` twice in `ds008446` v1.0.1).

Original source [OpenNeuro ds008446 v1.0.1](https://doi.org/10.18112/openneuro.ds008446.v1.0.1), CC0-1.0. Array-aligned case tables, sensor sidecars, source receipts and full numeric validation accompany `D:/Data/EEG/ImaginedFingers`. See [source lock](damm2026-source-lock.json), [conversion result](damm2026-conversion-result.json) and [scalp MI candidate queue](scalp-mi-candidates.md).

### PsychosisRestCohort1

Salisbury, Curtis and Coffman (2022) / OpenNeuro `ds003944` v1.0.1. 82 participants; 4657 training and 1601 test cases, 61 channels x 4000 samples at 1000 Hz. Classes: `healthy_control`, `first_episode_psychosis`.

Participant diagnosis classification from resting-state scalp EEG (`sub-1448`..`sub-2223`; 31 healthy controls and 51 first-episode schizophrenia-spectrum psychosis patients). Fixed whole-subject 75/25 split within each diagnostic group (`61` TRAIN / `21` TEST). The 61 scalp EEG channels (`type == "EEG"` in native header order; `VEOG`, `HEOG`, `ECG` and `StimTrak` excluded) are converted from calibrated BrainVision microvolts in `float64` across non-overlapping 4-second windows inside continuous non-zero segments, with no added filtering, resampling, demeaning or rereferencing and zero sensors removed under the flat-sensor policy (`std <= 1e-7 uV`).

Original source [OpenNeuro ds003944 v1.0.1](https://doi.org/10.18112/openneuro.ds003944.v1.0.1), CC0-1.0. Zero shared participant IDs and zero shared case hashes with `PsychosisRestCohort2` ([cross-cohort audit](psychosis-cross-cohort-identity-audit.json)). Array-aligned case tables, sensor sidecars and validation accompany `D:/Data/EEG/PsychosisRestCohort1`. See [source lock](ds003944-diagnosis-source-lock.json) and [conversion result](ds003944-diagnosis-conversion-result.json).

### PsychosisRestCohort2

Salisbury, Curtis and Coffman (2022) / OpenNeuro `ds003947` v1.0.1. 61 participants; 3472 training and 1239 test cases, 61 channels x 4000 samples at 1000 Hz. Classes: `healthy_control`, `first_episode_psychosis`.

Independent second cohort (`sub-2235A`..`sub-2581A`; 30 healthy controls and 31 first-episode psychosis patients), disjoint from `PsychosisRestCohort1`. Fixed whole-subject 75/25 split within each diagnostic group (`45` TRAIN / `16` TEST). Identical 61-channel scalp EEG selection and non-overlapping 4-second windowing at native 1000 Hz in calibrated `float64` microvolts, with zero flat sensors removed and no extra DSP.

Original source [OpenNeuro ds003947 v1.0.1](https://doi.org/10.18112/openneuro.ds003947.v1.0.1), CC0-1.0. Array-aligned case tables, sensor sidecars and validation accompany `D:/Data/EEG/PsychosisRestCohort2`. See [source lock](ds003947-diagnosis-source-lock.json), [conversion result](ds003947-diagnosis-conversion-result.json) and [cross-cohort audit](psychosis-cross-cohort-identity-audit.json).

### ParkinsonsWalking

Katzir et al. (2025) / OpenNeuro `ds007526` v1.0.2. 133 participants; 6493 training and 2100 test cases, 53 channels x 1000 samples at 250 Hz. Classes: `healthy_control`, `parkinsons_disease`.

Overground baseline walking (`ses-01`, `task-walk`, `acq-base`) scalp EEG from older-adult controls (`23` retained after excluding `sub-017` lacking `acq-base`) and Parkinson's disease patients (`110` retained after excluding `16` participants missing `acq-base` or continuous walking segments). Fixed whole-subject 75/25 split within each diagnostic group (`99` TRAIN / `34` TEST). Non-overlapping 4-second windows inside walking intervals (excluding turn/stand segments and `bad` BIDS events) at native 250 Hz in `float64` microvolts. From the 60 native scalp EEG channels (`EOG1`–`EOG4` and flat `VREF` excluded), 7 channels (`C3`, `P1`, `P9`, `PO3`, `TP8`, `FC4`, `FC6`) exhibited `std <= 1e-7 uV` in one or more retained windows and were removed globally under the archive flat-sensor rule, yielding 53 channels.

Original source [OpenNeuro ds007526 v1.0.2](https://doi.org/10.18112/openneuro.ds007526.v1.0.2), CC0-1.0. Array-aligned case tables, sensor sidecars and validation accompany `D:/Data/EEG/ParkinsonsWalking`. See [source lock](ds007526-diagnosis-source-lock.json) and [conversion result](ds007526-diagnosis-conversion-result.json).

### TBIAuditoryOddball

Cavanagh et al. (2019) / OpenNeuro `ds003522` v1.1.0. 87 participants; 4848 training and 1748 test cases, 61 channels x 500 samples at 500 Hz. Classes: `control`, `subacute_mtbi`, `chronic_tbi`.

Three-class traumatic brain injury diagnosis (`25` healthy controls, `40` sub-acute mTBI, `22` chronic TBI) during a 3-stimulus auditory oddball paradigm (`ses-01`, `task-AuditoryOddball`), verified strictly disjoint (`0` shared `URSI` or `Original_ID`) from `ParkinsonsRest`. Nine of 96 BIDS participants were excluded on documented clinical/recording integrity grounds (`sub-004` sub-threshold GCS, `sub-033` truncated `.eeg`, `sub-053` missing `ses-01` EEG, and 6 participants with zero stimulus trigger markers). Fixed whole-subject 75/25 split within each diagnostic group (`64` TRAIN / `23` TEST). Non-overlapping 1.0-second (`[0, 500)` sample) post-stimulus epochs locked to target (`S200`) and novel (`S202`) auditory oddball cues across the shared 61-channel BrainVision scalp EEG intersection (`VEOG` and `EKG` excluded; `CPz` online reference), calibrated to `float64` microvolts with zero flat sensors removed.

Original source [OpenNeuro ds003522 v1.1.0](https://doi.org/10.18112/openneuro.ds003522.v1.1.0), CC0-1.0. Array-aligned case tables, sensor sidecars and validation accompany `D:/Data/EEG/TBIAuditoryOddball`. See [source lock](ds003522-diagnosis-source-lock.json) and [conversion result](ds003522-diagnosis-conversion-result.json).

### MigraineRest

Chamanzar et al. (2020, 2021) / CMU KiltHub Figshare `12636731` v1. 33 participants; 1920 training and 750 test cases, 128 channels x 2048 samples at 512 Hz. Classes: `healthy_control`, `migraine_interictal`.

High-density BioSemi ActiveTwo (`A1`–`D32`) resting-state scalp EEG comparing healthy controls (`18` retained) and interictal unmedicated migraine patients (`15` retained; `M5` and `M7` taking daily topiramate prophylaxis excluded per study protocol, and 3 control IDs absent from the upstream archive noted). Fixed whole-subject 75/25 split within each diagnostic group (`24` TRAIN / `9` TEST). Non-overlapping 4-second (`2048`-sample) windows extracted inside `254` (`eyes_closed`) and `255` (`eyes_open`) BioSemi `Status` trigger blocks, excluding the initial 0.5-second transition after each marker (`EXG1`–`EXG8` and `Status` excluded), calibrated from 24-bit BDF integers to `float64` microvolts with zero flat sensors removed and no added DSP.

Original source [Figshare 12636731 v1](https://doi.org/10.1184/R1/12636731.v1), CC-BY-4.0. Array-aligned case tables, sensor sidecars and validation accompany `D:/Data/EEG/MigraineRest`. See [source lock](chamanzar2020-source-lock.json) and [conversion result](chamanzar2020-conversion-result.json).

### ArithmeticDifficulty

Barras and Booth / University of Hull / OpenNeuro `ds007262` v1.1.0. 18 participants; 819 training and 315 test cases, 19 channels x 1500 samples at 250 Hz. Classes: `0.6_to_1.5`, `1.5_to_2.4`, `2.4_to_3.3`, `3.3_to_4.2`, `4.2_to_5.1`, `5.1_to_6.0`, `6.0_to_6.9`.

Seven-class graded mental arithmetic Q-value difficulty classification across the 18 QC-passed participants (`analysis_included == true`; `sub-002` and `sub-017` excluded per source QC), partitioned by a fixed whole-subject 75/25 split (`13` TRAIN / `5` TEST). Each 6.0-second (`1500`-sample) non-overlapping epoch starts at the arithmetic question stimulus marker immediately preceding the paired post-answer outcome marker on non-tutorial trials (`istutorial == false`), across the 19 10-20 scalp EEG channels (`D1` ECG and `D2`..`D5` MISC excluded) in calibrated `float64` microvolts with zero flat sensors removed. Recorded from the same University of Hull 20-subject cohort as `NBackDifficulty` (`ds007169`).

Original source [OpenNeuro ds007262 v1.1.0](https://doi.org/10.18112/openneuro.ds007262.v1.1.0), CC0-1.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds007262-cognitive-source-lock.json) and [conversion result](ds007262-cognitive-conversion-result.json).

### NBackDifficulty

Barras and Booth / University of Hull / OpenNeuro `ds007169` v1.0.5. 18 participants; 5200 training and 2000 test cases, 19 channels x 375 samples at 250 Hz. Classes: `1_back`, `2_back`, `3_back`, `4_back`.

Four-class visual n-back working-memory load classification across the 18 QC-passed participants (`analysis_included == true`; `sub-013` and `sub-017` excluded per source QC), partitioned by a fixed whole-subject 75/25 split (`13` TRAIN / `5` TEST). Non-overlapping 1.5-second (`375`-sample) post-stimulus epochs on non-tutorial trials (`istutorial == false`, SOA ~1.70 s) across the 19 10-20 scalp EEG channels (`D1` ECG and `D2`..`D5` MISC excluded) in calibrated `float64` microvolts (`1e-6` factor applied to correct the upstream `ds007169` v1.0.5 XDF-to-BIDS double-microvolt scaling in `convert_xdf_to_bids_eeg.py`, matching the `v1.1.0` upstream correction on sister dataset `ds007262`) with zero flat sensors removed. Case order, labels, participant IDs, and split are preserved. Shared laboratory cohort with `ArithmeticDifficulty` (`ds007262`).

Original source [OpenNeuro ds007169 v1.0.5](https://doi.org/10.18112/openneuro.ds007169.v1.0.5), CC0-1.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds007169-cognitive-source-lock.json) and [conversion result](ds007169-cognitive-conversion-result.json).

### MultitaskWorkload

Hinss et al. (2021, 2023) / Neuroergonomics 2021 Passive BCI Competition / Zenodo `5055046` v2. 15 participants; 9834 training and 3576 test cases, 61 channels x 500 samples at 250 Hz. Classes: `easy`, `medium`, `difficult`.

Three-class ecological multitasking workload classification elicited via NASA's Multi-Attribute Task Battery-II (`MATBeasy`, `MATBmed`, `MATBdiff`) across labelled sessions `S1` and `S2` (7 days apart; unlabelled competition session `S3` and resting files excluded). Fixed whole-subject 75/25 split (`11` TRAIN / `4` TEST). Native released 2.0-second (`500`-sample) non-overlapping epochs across 61 actiCHamp scalp EEG channels at 250 Hz cast to `float64` microvolts with zero flat sensors removed. Represents the 15-subject MATB competition release within the broader Hinss et al. (`COG-BCI`) programme.

Original source [Zenodo 5055046](https://doi.org/10.5281/zenodo.5055046), CC-BY-SA-4.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](neuro2021-cognitive-source-lock.json) and [conversion result](neuro2021-cognitive-conversion-result.json).

### CognitiveLoadTasks

Nirabi et al. (2026) / IIUM / Mendeley Data `CLATEEG26` v3 (`10.17632/pxysmjn3j2.3`). 40 participants; 3600 training and 1200 test cases, 8 channels x 1000 samples at 250 Hz. Classes: `neutral`, `low`, `medium`, `high`.

Four-class protocol-defined cognitive load classification pooled across Stroop Colour-Word (`Stroop_Data`) and Mental Arithmetic (`Arithmetic_Data`) tasks across 40 healthy adults (`subject-01`..`subject-40`). Fixed whole-subject 75/25 split (`30` TRAIN / `10` TEST). First 15 consecutive non-overlapping 4.0-second (`1000`-sample) windows (`60 s`) per task-condition recording across the 8 OpenBCI Cyton 10-20 scalp EEG channels (`Fp1`, `Fp2`, `F7`, `F3`, `Fz`, `F4`, `F8`, `C4`) at 250 Hz in `float64` microvolts with zero flat sensors removed.

Original source [Mendeley Data 10.17632/pxysmjn3j2.3](https://doi.org/10.17632/pxysmjn3j2.3), CC-BY-4.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](clateeg26-cognitive-source-lock.json) and [conversion result](clateeg26-cognitive-conversion-result.json).

### SternbergMemory

Onton, Delorme and Makeig (2005) / SCCN UCSD / OpenNeuro `ds004117` v1.0.1. 23 participants; 1534 training and 558 test cases, 69 channels x 500 samples at 250 Hz. Classes: `load_3`, `load_5`, `load_7`.

Three-class modified Sternberg working-memory maintenance load classification (`3`, `5`, or `7` memorised letters presented amongst ignored distractor letters) across 23 participants (`sub-001`..`sub-012`, `sub-014`..`sub-024`), partitioned by a fixed whole-subject 75/25 split (`17` TRAIN / `6` TEST). Non-overlapping 2.0-second (`500`-sample) maintenance-delay epochs starting at `task_role == work_memory` (`show_dash`, minimum delay to probe `2.233 s`), excluding `bad_trial` markers and 3 unmarked `+/-1000 uV` ADC rail-saturated trials (`trials 7, 8, and 25`) in `sub-004_ses-01_run-2`. The 69 scalp EEG channels (`LEYE` and `REYE` EOG excluded) are harmonised to 250 Hz via whole-recording anti-alias rational polyphase resampling where native runs were recorded at 500 Hz, 500.059 Hz, or 1000 Hz, preserving all 69 scalp channels with zero flat sensors removed.

Original source [OpenNeuro ds004117 v1.0.1](https://doi.org/10.18112/openneuro.ds004117.v1.0.1), CC0-1.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds004117-cognitive-source-lock.json) and [conversion result](ds004117-cognitive-conversion-result.json).

### NaturalisticEmotion

Mishra, Asif, Tiwary and Srinivasan (2023) / IIIT Allahabad / OpenNeuro `ds003751` v1.0.6 (`DENS`). 9 participants; 780 training and 405 test cases, 128 channels x 1000 samples at 250 Hz. Classes: `HVHA`, `HVLA`, `LVHA`, `LVLA`.

Four-class circumplex emotion classification (`valence >= 5.0` vs `< 5.0` and `arousal >= 5.0` vs `< 5.0` computed directly from participant numeric self-ratings in `beh/*_beh.tsv`) during naturalistic emotional multimedia videos across the 9 byte-intact rated participants in OpenNeuro `ds003751` v1.0.6 (`6` TRAIN / `3` TEST; 6 recordings lacking `_beh.tsv` and 25 recordings whose `.fdt` binaries are truncated mid-file across all OpenNeuro releases `v1.0.0`..`v1.0.6` relative to `EEG.nbchan * EEG.pnts * 4` are excluded and logged). Consecutive non-overlapping 4.0-second (`1000`-sample) windows within non-neutral `stm` stimulus intervals (1-based 250 Hz sample latencies in `events.tsv`, split around `[IBEG, IEND]` impedance checks) across the 128 active EGI HydroCel scalp channels (`E1`..`E128`; zero-valued vertex reference `E129` and peripheral `ECG`/`EMG` excluded) in `float64` microvolts with zero flat sensors removed.

Original source [OpenNeuro ds003751 v1.0.6](https://doi.org/10.18112/openneuro.ds003751.v1.0.6), CC0-1.0 (`dataset_description.json`; `ODbL-1.0` in root `LICENSE`). See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds003751-cognitive-source-lock.json) and [conversion result](ds003751-cognitive-conversion-result.json).

### SleepDeprivationRest

Xiang, Fan, Bai, Lv and Lei (2024) / Southwest University / OpenNeuro `ds004902` v1.0.8. 68 participants; 3060 training and 1020 test cases, 61 channels x 2000 samples at 500 Hz. Classes: `normal_sleep`, `sleep_deprived`.

Binary vigilance-state classification (`ses-1` normal sleep vs `ses-2` acute sleep deprivation, with counterbalanced chronological visit order recorded in `SessionOrder`) during eyes-open resting-state scalp EEG across the 68 byte-intact paired participants (`sub-01`, `sub-28`, and `sub-44` excluded and logged due to upstream byte-truncated `ses-2` `.fdt` binaries on OpenNeuro). Fixed whole-subject 75/25 split (`51` TRAIN / `17` TEST). First 30 consecutive non-overlapping 4.0-second (`2000`-sample) windows (`120 s`) per session across the 61 scalp EEG channels harmonised to 500 Hz in `float64` microvolts (`sub-39_ses-2` and `sub-43_ses-2` recorded at 5000 Hz are anti-alias decimated 10x before windowing) with zero flat sensors removed.

Original source [OpenNeuro ds004902 v1.0.8](https://doi.org/10.18112/openneuro.ds004902.v1.0.8), CC0-1.0. See [cognitive plan](cognitive-group-a-plan.md), [source lock](ds004902-cognitive-source-lock.json) and [conversion result](ds004902-cognitive-conversion-result.json).

### PythonCodeReading

Kuo and Prat (2024) / University of Washington / OpenNeuro `ds004771` v1.0.0. 61 participants; 7177 training and 2560 test cases, 32 channels x 334 samples at 256 Hz. Classes: `well_formed`, `semantically_implausible`, `structurally_invalid`, `doubly_anomalous`.

Four-class Python code comprehension ERP classification across 61 programmers (`45` TRAIN / `16` TEST whole-subject split). Native pre-epoched 334-sample (`~1.305 s` at native 256 Hz) trials locked to critical Python tokens across the 32 scalp EEG channels (`LIO` and `ROC` ocular channels excluded) in `float64` microvolts with zero flat sensors removed and no added DSP. Prepared in `D:/Data/EEG/PythonCodeReading`.

Original source [OpenNeuro ds004771 v1.0.0](https://doi.org/10.18112/openneuro.ds004771.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004771-cognitive-source-lock.json) and [conversion result](ds004771-cognitive-conversion-result.json).

### SemanticTargets

TMNRED / OpenNeuro `ds005383` v1.0.0. 30 participants; 8780 training and 3191 test cases, 30 channels x 200 samples at 200 Hz. Classes: `semantic_target`, `non_target`.

Binary fuzzy semantic target versus non-target classification during Chinese natural reading RSVP across 30 participants (`22` TRAIN / `8` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`200` samples at native 200 Hz) across the 30 scalp EEG channels (`Status` trigger channel excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/SemanticTargets`.

Original source [OpenNeuro ds005383 v1.0.0](https://doi.org/10.18112/openneuro.ds005383.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds005383-cognitive-source-lock.json) and [conversion result](ds005383-cognitive-conversion-result.json).

### InternalAttention

Delorme et al. / OpenNeuro `ds002691` v1.1.0. 20 participants; 6071 training and 2093 test cases, 32 channels x 500 samples at 250 Hz. Classes: `concentration`, `relaxation`.

Binary sustained internal mental concentration versus relaxation classification across 20 participants (`15` TRAIN / `5` TEST whole-subject split). Consecutive non-overlapping 2.0-second (`500`-sample) windows extracted strictly inside instructed concentration and relaxation task blocks at native 250 Hz across all 32 scalp EEG channels in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/InternalAttention`.

Original source [OpenNeuro ds002691 v1.1.0](https://doi.org/10.18112/openneuro.ds002691.v1.1.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds002691-cognitive-source-lock.json) and [conversion result](ds002691-cognitive-conversion-result.json).

### VisualSymmetry

Makin et al. (2022) / University of Liverpool `SPN1` / OpenNeuro `ds004347` v1.0.0. 24 participants; 2879 training and 960 test cases, 64 channels x 512 samples at 512 Hz. Classes: `regular`, `random`.

Binary sustained posterior negativity (`SPN`) visual symmetry perception classification (regular reflection/rotation symmetry vs random dot patterns) across 24 participants (`18` TRAIN / `6` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`512` samples at native 512 Hz) decoded directly from 24-bit BioSemi BDF recordings across the 64 scalp EEG channels (`EXG1`..`EXG8` and `Status` excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/VisualSymmetry`.

Original source [OpenNeuro ds004347 v1.0.0](https://doi.org/10.18112/openneuro.ds004347.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004347-cognitive-source-lock.json) and [conversion result](ds004347-cognitive-conversion-result.json).

### MoralConflict

OpenNeuro `ds004860` v1.0.0. 31 participants; 2488 training and 866 test cases, 32 channels x 512 samples at 512 Hz. Classes: `accidental_congruent`, `accidental_incongruent`, `intentional_congruent`, `intentional_incongruent`.

Four-class moral intentionality by target congruency ERP classification (`accidental` vs `intentional` harm crossed with `congruent` vs `incongruent` target) across 31 participants (`23` TRAIN / `8` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`512` samples at 512 Hz; 30 participants native 512 Hz, `sub-110` anti-alias decimated `4x` from 2,048 Hz) across the 32 BioSemi scalp EEG channels (`EXG1`..`EXG8` and `Status` excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/MoralConflict`.

Original source [OpenNeuro ds004860 v1.0.0](https://doi.org/10.18112/openneuro.ds004860.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds004860-cognitive-source-lock.json) and [conversion result](ds004860-cognitive-conversion-result.json).

### ProbabilisticFeedback

Brown, Jackson and Cavanagh (2022) / University of New Mexico / OpenNeuro `ds003753` v1.1.0. 25 participants; 2877 training and 1120 test cases, 59 channels x 500 samples at 500 Hz. Classes: `win_puppy`, `win_cow`, `lose_puppy`, `lose_cow`.

Four-class probabilistic reinforcement learning feedback x affective stimulus classification (`win` vs `lose` feedback crossed with high-liking `puppy` vs neutral `cow` cues) across 25 participants (`18` TRAIN / `7` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`500` samples at native 500 Hz) aligned onto the verified 59-channel shared 10-10 scalp EEG sensor order (`VEOG`, `HEOG`, `EKG`, and unshared auxiliary channels excluded) in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/ProbabilisticFeedback`.

Original source [OpenNeuro ds003753 v1.1.0](https://doi.org/10.18112/openneuro.ds003753.v1.1.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003753-cognitive-source-lock.json) and [conversion result](ds003753-cognitive-conversion-result.json).

### SentenceViolations

Holcomb / San Diego State University NCL / OpenNeuro `ds008711` v1.0.0. 64 participants; 8640 training and 2880 test cases, 29 channels x 500 samples at 500 Hz. Classes: `control`, `syntactic_violation`, `semantic_violation`, `double_violation`, `word_order_anomaly`.

Five-class psycholinguistic critical-word RSVP classification across 64 participants (`48` TRAIN / `16` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`500` samples at native 500 Hz) locked to critical target words across the 29 scalp EEG channels (`LE`, `HE`, and `A2` right-mastoid channels excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/SentenceViolations`.

Original source [OpenNeuro ds008711 v1.0.0](https://doi.org/10.18112/openneuro.ds008711.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds008711-cognitive-source-lock.json) and [conversion result](ds008711-cognitive-conversion-result.json).

### NarrativeReward

MacEwan University / OpenNeuro `ds007968` v1.0.0. 40 participants; 4319 training and 1440 test cases, 30 channels x 1000 samples at 1000 Hz. Classes: `narrative_win`, `narrative_loss`, `nonnarrative_win`, `nonnarrative_loss`.

Four-class narrative context x monetary reward feedback classification (`S  7` narrative win, `S  8` narrative loss, `S 17` non-narrative win, `S 18` non-narrative loss, cross-verified 1-to-1 against `beh/*_beh.tsv`) across 40 participants (`30` TRAIN / `10` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`1000` samples at native 1000 Hz) across the 30 BrainVision scalp EEG channels (`M1` and `M2` mastoids excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/NarrativeReward`.

Original source [OpenNeuro ds007968 v1.0.0](https://doi.org/10.18112/openneuro.ds007968.v1.0.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds007968-cognitive-source-lock.json) and [conversion result](ds007968-cognitive-conversion-result.json).

### FlankerConflict

Holcomb and Emmorey / San Diego State University NCL / OpenNeuro `ds005866` v1.0.1 (`Flankers-NEAR`). 60 participants; 12148 training and 4050 test cases, 29 channels x 500 samples at 500 Hz. Classes: `word_none`, `word_same`, `word_different`, `pseudoword_none`, `pseudoword_same`, `pseudoword_different`.

Six-class lexicality x orthographic flanker interference classification (`word` vs `pseudoword` crossed with `none`, `same`, or `different` flankers) across 60 participants (`45` TRAIN / `15` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`500` samples at native 500 Hz) across the 29 scalp EEG channels (`LE`, `HE`, and `A2` excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/FlankerConflict`.

Original source [OpenNeuro ds005866 v1.0.1](https://doi.org/10.18112/openneuro.ds005866.v1.0.1), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds005866-cognitive-source-lock.json) and [conversion result](ds005866-cognitive-conversion-result.json).

### BanditGambling

Cavanagh / University of New Mexico / OpenNeuro `ds003458` v1.1.0. 23 participants; 8146 training and 2870 test cases, 63 channels x 500 samples at 500 Hz. Classes: `feedback_win`, `feedback_loss`.

Binary oscillating three-armed bandit reward (`S  5`) versus loss (`S  6`) feedback classification across 23 participants (`17` TRAIN / `6` TEST whole-subject split). Epochs span `[-0.2, 0.8) s` (`500` samples at native 500 Hz) aligned onto the verified 63-channel shared scalp EEG sensor order (`VEOG` excluded) in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/BanditGambling`.

Original source [OpenNeuro ds003458 v1.1.0](https://doi.org/10.18112/openneuro.ds003458.v1.1.0), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003458-cognitive-source-lock.json) and [conversion result](ds003458-cognitive-conversion-result.json).

### AffectiveMusic

Daly et al. (2020) / University of Reading / OpenNeuro `ds002721` v1.0.3. 31 participants; 2588 training and 904 test cases, 19 channels x 4000 samples at 1000 Hz. Classes: `HPHE`, `HPLE`, `LPHE`, `LPLE`.

Four-class music-induced affect circumplex classification derived from per-trial participant pleasantness (`Q800`) and energy (`Q801`) ratings (`> 5` vs `< 5`, neutral midpoint `5` excluded) across all 31 participants (`23` TRAIN / `8` TEST whole-subject split) during acoustic music listening (`run2`..`run5`; resting `run1`/`run6` excluded). Extracts up to four consecutive non-overlapping 4.0-second (`4000`-sample) windows strictly within each 16-second music clip at native 1000 Hz across the 19 10-20 scalp EEG channels (`ECG` and `GSR` excluded) in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/AffectiveMusic`.

Original source [OpenNeuro ds002721 v1.0.3](https://doi.org/10.18112/openneuro.ds002721.v1.0.3), CC0-1.0 in `dataset_description.json` (`CC-BY-4.0` noted in `README`). See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds002721-cognitive-source-lock.json) and [conversion result](ds002721-cognitive-conversion-result.json).

### VerbalWorkingMemory

Pavlov and Kotchoubey (2022) / Ural Federal University / OpenNeuro `ds003655` v1.0.2. 155 participants; 13910 training and 4676 test cases, 19 channels x 1000 samples at 500 Hz. Classes: `retention_5`, `manipulation_5`, `retention_6`, `manipulation_6`, `retention_7`, `manipulation_7`.

Six-class modified Sternberg verbal working-memory maintenance classification (`5`, `6`, or `7` consonants crossed with simple retention `R` vs alphabetical manipulation `M`) across 155 unique retained participants (`sub-001`..`sub-148`, `sub-150`..`sub-156`; `sub-149` excluded automatically as an exact duplicate waveform recording; `116` TRAIN / `39` TEST whole-subject split). Non-overlapping 2.0-second (`1000`-sample) delay-period windows at native 500 Hz across the 19 10-20 scalp EEG channels (`EOGv` and `EOGh` excluded) in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/VerbalWorkingMemory`.

Original source [OpenNeuro ds003655 v1.0.2](https://doi.org/10.18112/openneuro.ds003655.v1.0.2), CC0-1.0. See [cognitive Group B plan](cognitive-group-b-plan.md), [source lock](ds003655-cognitive-source-lock.json) and [conversion result](ds003655-cognitive-conversion-result.json).

### FaceStimuli

Kappenman et al. (2021) / `ERP CORE` `N170` (`ds003061` v1.0.0 / Zenodo `14866307`). 40 participants; 9600 training and 3200 test cases, 30 channels x 1024 samples at 1024 Hz. Classes: `faces`, `cars`, `scrambled_faces`, `scrambled_cars`.

Four-class visual object and face perception ERP classification (`N170` paradigm) across the 40 `ERP CORE` participants (`001`..`030` TRAIN / `031`..`040` TEST, matching `WordRelatedness`). Epochs span `[-0.2, 0.8) s` (`1024` samples at native 1024 Hz) across the 30 scalp EEG channels (`HEOG_left`, `HEOG_right`, `VEOG_lower` excluded) in `float64` microvolts with zero flat sensors removed and no added DSP. Prepared in `D:/Data/EEG/FaceStimuli`.

Original source [OSF/Zenodo ERP CORE](https://doi.org/10.18115/D5JW4R) ([OpenNeuro ds003061 v1.0.0](https://doi.org/10.18112/openneuro.ds003061.v1.0.0)), CC-BY-SA-4.0. Shared 40-participant cohort with `WordRelatedness`, `AuditoryDeviance`, and `SpatialAttention`. See [cognitive Group B plan](cognitive-group-b-plan.md) and [conversion result](erpcore-n170-cognitive-conversion-result.json).

### AuditoryDeviance

Kappenman et al. (2021) / `ERP CORE` `MMN` (`ds003064` v1.0.0 / Zenodo `14866307`). 40 participants; 11934 training and 4000 test cases, 30 channels x 1024 samples at 1024 Hz. Classes: `pre_deviant_standard`, `deviant`.

Binary passive auditory oddball mismatch negativity (`MMN`) classification comparing `70 dB` intensity-deviant tones (`deviant`, code `70`) against the immediately preceding `80 dB` standard tones (`pre_deviant_standard`, matched `1:1` trial counts) across the 40 `ERP CORE` participants (`001`..`030` TRAIN / `031`..`040` TEST). Epochs span `[-0.2, 0.8) s` (`1024` samples at native 1024 Hz) across the 30 scalp EEG channels (`3` EOG channels excluded) in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/AuditoryDeviance`.

Original source [OSF/Zenodo ERP CORE](https://doi.org/10.18115/D5JW4R) ([OpenNeuro ds003064 v1.0.0](https://doi.org/10.18112/openneuro.ds003064.v1.0.0)), CC-BY-SA-4.0. Shared 40-participant cohort with `WordRelatedness`, `FaceStimuli`, and `SpatialAttention`. See [cognitive Group B plan](cognitive-group-b-plan.md) and [conversion result](erpcore-mmn-cognitive-conversion-result.json).

### SpatialAttention

Kappenman et al. (2021) / `ERP CORE` `N2pc` (`ds003065` v1.0.0 / Zenodo `14866307`). 40 participants; 9607 training and 3200 test cases, 30 channels x 1024 samples at 1024 Hz. Classes: `target_left`, `target_right`.

Binary covert visual spatial attention (`N2pc`) classification (`target_left` vs `target_right` lateralised target pop-out arrays) across the 40 `ERP CORE` participants (`001`..`030` TRAIN / `031`..`040` TEST). Epochs span `[-0.2, 0.8) s` (`1024` samples at native 1024 Hz) across the 30 scalp EEG channels (`3` EOG channels excluded) in `float64` microvolts with zero flat sensors removed. Prepared in `D:/Data/EEG/SpatialAttention`.

Original source [OSF/Zenodo ERP CORE](https://doi.org/10.18115/D5JW4R) ([OpenNeuro ds003065 v1.0.0](https://doi.org/10.18112/openneuro.ds003065.v1.0.0)), CC-BY-SA-4.0. Shared 40-participant cohort with `WordRelatedness`, `FaceStimuli`, and `AuditoryDeviance`. See [cognitive Group B plan](cognitive-group-b-plan.md) and [conversion result](erpcore-n2pc-cognitive-conversion-result.json).

### LearningDifficulties

OpenNeuro `ds006260` v1.0.1. 75 participants; 1680 training and 570 test cases, 32 channels x 1024 samples at 256 Hz. Classes: `math_learning_difficulty`, `reading_learning_difficulty`.

Binary paediatric learning-difficulty subtype classification at pre-intervention eyes-open resting state (`ses-1`, `run-1`) comparing children diagnosed with mathematical learning difficulty (`sub-M*`, 40 baseline recordings; `sub-Mc22` has no baseline EEG) against children diagnosed with reading learning difficulty (`sub-R*`, 35 baseline recordings) across 75 participants (`56` TRAIN / `19` TEST stratified whole-subject split). Extracts 30 non-overlapping 4.0-second (`1024`-sample) windows per participant across the uniform 32-channel 10-20 scalp EEG montage at native 256 Hz in `float64` microvolts with zero flat sensors removed. Prepared in `C:/Data/EEG/LearningDifficulties` as an open-access replacement for restricted `FibroLiverpool` in the 30-problem `Clinical` benchmark.

Original source [OpenNeuro ds006260 v1.0.1](https://doi.org/10.18112/openneuro.ds006260.v1.0.1), CC0-1.0. See [source lock](ds006260-diagnosis-source-lock.json) and [conversion result](ds006260-diagnosis-conversion-result.json).

### FamilialAlzheimersRest

OpenNeuro `ds007427` v1.0.2. 43 participants; 960 training and 330 test cases, 58 channels x 4000 samples at 1000 Hz. Classes: `psen1_e280a_carrier`, `non_carrier_control`.

Binary autosomal-dominant familial Alzheimer's disease resting-state classification across the Antioquia `PSEN1-E280A` kindred (`27` asymptomatic `PSEN1-E280A` mutation carriers `sub-G1*` vs `16` matched non-carrier family controls `sub-G2*`, `32` TRAIN / `11` TEST stratified whole-subject split; derivatives-only sporadic rows and lone raw `sub-CTR011` excluded for protocol homogeneity). Extracts 30 non-overlapping 4.0-second (`4000`-sample) eyes-closed resting windows (`task-rest`) per participant decoded from raw BrainVision recordings across the uniform 58 Neuroscan scalp EEG channels (`HEO` and `VEO` excluded) at native 1000 Hz in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `C:/Data/EEG/FamilialAlzheimersRest` as an open-access replacement for restricted `FibroUEA` in the 30-problem `Clinical` benchmark.

Original source [OpenNeuro ds007427 v1.0.2](https://doi.org/10.18112/openneuro.ds007427.v1.0.2), CC0-1.0. See [source lock](ds007427-diagnosis-source-lock.json) and [conversion result](ds007427-diagnosis-conversion-result.json).

### IllusoryMovement

Schneider et al. (2021) / CHUV & University of Lausanne / OpenNeuro `ds003343` v2.0.1. 20 participants; 3168 training and 1080 test cases, 16 channels x 1500 samples at 500 Hz. Classes: `illusory_movement`, `sham_vibration`.

Binary somatosensory kinesthetic illusion classification comparing wrist-flexor tendon vibration (`illusory_movement`, trigger `82`) against control bone vibration (`sham_vibration`, trigger `62`) across all 20 healthy participants (`59` runs; `15` TRAIN `sub-13`..`sub-29`, `5` TEST `sub-30`..`sub-34` whole-subject split, exact 50/50 class balance in both splits). Extracts non-overlapping 3.0-second (`1500`-sample) vibration epochs (`1 s` ramp-up + `1 s` plateau + `1 s` ramp-down) at native 500 Hz across the 16 g.tec 10-10 sensorimotor scalp EEG channels (`Fz`..`CP4`, referenced to right earlobe; `TRIG1`..`TRIG3` and `STATUS` excluded), 100% cross-verified sample-for-sample against embedded `STATUS` hardware triggers in calibrated `float64` microvolts with zero flat sensors removed. Prepared in `C:/Data/EEG/IllusoryMovement` as an open-access multi-subject replacement for unresolved-provenance `FeedbackButton` in the 30-problem `Cognitive` benchmark.

Original source [OpenNeuro ds003343 v2.0.1](https://doi.org/10.18112/openneuro.ds003343.v2.0.1), CC0-1.0. See [cognitive replacements plan](cognitive-replacements-plan.md), [source lock](ds003343-cognitive-source-lock.json) and [conversion result](ds003343-cognitive-conversion-result.json).

### StylisedFaceEmotion

Barradas Chacon, Brunner and Wriessnegger (2023) / Graz University of Technology / OpenNeuro `ds004324` v1.0.0 (`ToonFaces`). 26 participants; 5700 training and 2100 test cases, 28 channels x 450 samples at 500 Hz. Classes: `original_face`, `scrambled_face`, `stylised_toon_face`.

Three-class affective visual face-transformation classification comparing AffectNet emotional photographs (`original_face`, `img/*`), 3x3 grid-scrambled low-level controls (`scrambled_face`, `sf/*`), and neural style-transfer exaggerated emotional faces (`stylised_toon_face`, `toon/*`) during active Self-Assessment Manikin (`SAM`) affective-rating RSVP Block 1 across all 26 healthy participants (`19` TRAIN `sub-01`..`sub-19`, `7` TEST `sub-20`..`sub-26` whole-subject split; `300` unique non-repeated stimuli per participant, exact 1/3 class balance in both splits). Extracts non-overlapping 0.90-second (`450`-sample, `[0, 900 ms)`) stimulus-locked epochs at native 500 Hz across the 28 Brain Products LiveAmp extended 10-20 scalp EEG channels (`Fp1`..`Fp2`; `4` EOG, `ECG`, `GSR`, 3-axis accelerometer, and `MkIdx` excluded) in calibrated `float64` microvolts with per-trial per-channel mean subtraction (removing standing DC-coupled LiveAmp electrode half-cell offsets without filtering or rereferencing) and zero flat sensors removed. Prepared in `C:/Data/EEG/StylisedFaceEmotion` as an open-access multi-subject replacement for single-subject `EyesOpenShut` in the 30-problem `Cognitive` benchmark.

Original source [OpenNeuro ds004324 v1.0.0](https://doi.org/10.18112/openneuro.ds004324.v1.0.0), CC0-1.0. See [cognitive replacements plan](cognitive-replacements-plan.md), [source lock](ds004324-cognitive-source-lock.json) and [conversion result](ds004324-cognitive-conversion-result.json).

### HaaglandenSleepStages

Alvarez-Estevez and Rijsman (2021) / Haaglanden Medisch Centrum (The Hague) / PhysioNet `hmc-sleep-staging` v1.1. 151 participants; 2260 training and 760 test cases, 4 channels x 2560 samples at 256 Hz. Classes: `Wake`, `N1`, `N2`, `N3`, `REM`.

Five-class clinical AASM sleep staging across all 151 adult sleep-disorder patients referred for overnight polysomnography (`SN001`..`SN154`; `113` TRAIN `SN001`..`SN115`, `38` TEST `SN116`..`SN154` deterministic whole-patient split). Retains all 4 uniform mastoid-referenced scalp EEG derivations (`F4-M1`, `C4-M1`, `O2-M1`, `C3-M2`; `EMG chin`, `EOG E1-M2`, `EOG E2-M2`, and `ECG` excluded) at native 256 Hz in calibrated `float64` microvolts with zero flat sensors removed and no added DSP. Extracts the central 10.0-second (`2560`-sample, `[onset + 10 s, onset + 20 s)`) window strictly inside each expert-scored 30-second AASM epoch, selecting 20 non-overlapping epochs per patient via deterministic largest-remainder proportional stage allocation and evenly spaced mid-quantile sampling across the night so natural sleep-stage priors match across both splits. Prepared in `C:/Data/EEG/HaaglandenSleepStages` as an open-access (`CC-BY-4.0`), tractable replacement for oversized `ClinicalSleepStages` (`ISRUC-Sleep`, `73,692` cases) in the 30-problem `Clinical` benchmark.

Original source [PhysioNet hmc-sleep-staging v1.1](https://doi.org/10.13026/t79q-fr32), CC-BY-4.0. See [Haaglanden sleep plan](haaglanden-sleep-plan.md), [source lock](hmc-sleep-source-lock.json) and [conversion result](hmc-sleep-conversion-result.json).
