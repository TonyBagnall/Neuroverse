# Proposed problem taxonomy

Current core selection: **30 MI / 30 Clinical / 30 Cognitive (`90` Core)** in `eeg.txt`, with **115** selected open-access scalp EEG problems in `eeg_114.txt` (`90` Core + `24` Extended BCI + `HaaglandenSleepStages` in Extended `Sleep`) and **133** registered archive problems.

Snapshot 18 November 2026, based on `eeg.txt` (primary **90-problem `30 / 30 / 30`** open-access multi-subject scalp EEG benchmark: `30 MI + 30 Clinical + 30 Cognitive`) and `eeg_114.txt` (extended **115-problem** open-access scalp EEG study including `6 ME`, `8 ERP`, `6 VEP`, `4 Speech` BCI tasks, and `1 Sleep` staging task `HaaglandenSleepStages`) alongside documented prediction targets. One primary category/subclass per selected problem. These assignments do not overwrite the existing Med/BCI/Psy domains or source sidecars. They are proposed editorial groupings, not newly verified acquisition facts.

**90 primary (`30 / 30 / 30`) open multi-subject scalp EEG problems; 115 extended open scalp EEG problems; 133 registered archive problems.** The study excludes FaceDetection, HandMovementDirection, MatchWords and MindReading (MEG), MotorImagery (ECoG), the two restricted-access fibromyalgia datasets (FibroLiverpool and FibroUEA, replaced in `Clinical` by open-access `LearningDifficulties` and `FamilialAlzheimersRest` so all 90 and 115 selected problems are 100% open-access), oversized `ClinicalSleepStages` (`ISRUC-Sleep`, `73,692` cases, replaced in Extended `Sleep` by `CC-BY-4.0` `HaaglandenSleepStages`), sibling 7 s `LongIntervalTask`, single-subject MI protocols `ImaginedRightHandFeetRest` and `ImaginedLeftRightHandRest` (replaced in `MI` by `ImaginedArmGraspElbow` and `ImaginedLimbActions`), and single-subject `EyesOpenShut` plus unresolved-provenance `FeedbackButton` (replaced in `Cognitive` by multi-subject `StylisedFaceEmotion` and `IllusoryMovement`). Blink, ButtonPress, EpilepticSeizures and Sleep remain excluded for the existing reasons. All registry entries, archived 2026 paper scores, and local files are retained. Planned downloads/pilots are not counted; problems may share studies or source recordings.

| Category | Selected scalp EEG problems |
|---|---:|
| Clinical and physiological states | 32 |
| Brain-computer interfaces | 51 |
| Cognitive and affective states | 30 |
| Behaviour and activity | 2 |
| Individual differences | 0 |
| **Total** | **115** |

*(Note: in `neuroverse.datasets.STUDY_TAXONOMY`, the physiological eye-state task `RestingEyeState` sits in `Cognitive` (`30` total), `HaaglandenSleepStages` sits in Extended `Sleep` (`1` total), and the `30` clinical disorder, seizure, nocturnal pain, and symptom-screening tasks form `by_type("Clinical")` (`30` total), alongside `by_type("BCI")` (`54` total: `30` `MI`, `6` `ME`, `8` `ERP`, `6` `VEP`, `4` `Speech`).)*

The study has **30 strict scalp-EEG motor imagery** problems (`by_type("MI")`, adding `ImaginedFingers` / `Damm2026` to replace the excluded ECoG problem `MotorImagery`, and multi-subject `ImaginedArmGraspElbow` / `Tavakolan2017` plus `ImaginedLimbActions` / `Lee2022` to replace single-subject `ImaginedRightHandFeetRest` and `ImaginedLeftRightHandRest`), **30 open-access clinical scalp-EEG** problems (`by_type("Clinical")`, adding `MigraineRest`, `ParkinsonsWalking`, `PsychosisRestCohort1`, `PsychosisRestCohort2`, `TBIAuditoryOddball`, `AcuteTBIVisualMemory`, `AdultADHDAttention`, `AdultSeizures`, `AlcoholUseBandit`, `DepressionRest`, `FamilialAlzheimersRest`, `LearningDifficulties`, `ParkinsonsReinforcement`, `PostCovidVigilance`, `SchizophreniaConflict`, `SchizophreniaMotion`, `SchizophreniaUltimatum`, `StrokeHandCues`, and `ZosterNeuralgiaSleep`, with `FamilialAlzheimersRest` and `LearningDifficulties` replacing restricted `FibroUEA` and `FibroLiverpool`, and `AdultADHDAttention` plus `DepressionRest` completing the 30-problem Clinical pillar after archiving `LongIntervalTask` and moving `HaaglandenSleepStages` to Extended `Sleep`), **30 cognitive and affective scalp-EEG** problems (`by_type("Cognitive")`, adding Cognitive Group A: `ArithmeticDifficulty`, `CognitiveLoadTasks`, `MultitaskWorkload`, `NBackDifficulty`, `NaturalisticEmotion`, `SleepDeprivationRest`, and `SternbergMemory`; Cognitive Group B: `AffectiveMusic`, `AuditoryDeviance`, `BanditGambling`, `FaceStimuli`, `FlankerConflict`, `SemanticTargets`, `InternalAttention`, `MoralConflict`, `NarrativeReward`, `ProbabilisticFeedback`, `PythonCodeReading`, `SentenceViolations`, `SpatialAttention`, `VerbalWorkingMemory`, and `VisualSymmetry`; plus multi-subject replacements `IllusoryMovement` and `StylisedFaceEmotion` for `FeedbackButton` and `EyesOpenShut`), and **6 executed / movement-intention motor tasks** (`by_type("ME")`: `ArmCoordination`, `ArmMovements`, `FeetHands`, `FingerMovements`, `MatchingPennies`, `OpenCloseFist`).

## Subclasses and complete assignment

| Category | Subclass | Problems | Names |
|---|---|---:|---|
| Clinical and physiological states | Medical diagnosis / clinical cohort | 27 | AcuteTBIVisualMemory, AdultADHDAttention, AlcoholUseBandit, Alzheimers, AlzheimersAuditory, DementiaPhotic, DepressionRest, FamilialAlzheimersRest, LearningDifficulties, MigraineRest, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRest, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsShortInterval, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, PsychosisRestCohort1, PsychosisRestCohort2, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, TBIAuditoryOddball, ZosterNeuralgiaSleep |
| Clinical and physiological states | Seizure detection | 2 | AdultSeizures, ChildhoodSeizures |
| Clinical and physiological states | Sleep staging | 1 | HaaglandenSleepStages |
| Clinical and physiological states | Physiological eye state | 1 | RestingEyeState |
| Clinical and physiological states | Symptom screening (not diagnosis) | 1 | ObsessiveCompulsiveSymptoms |
| Brain-computer interfaces | ERP / P300 target detection | 6 | ALSAttention, GameTargets, SpellerFlashes, SymbolAttention, VisualSubjects, WalkingTargets |
| Brain-computer interfaces | Motor execution | 5 | ArmCoordination, ArmMovements, FeetHands, MatchingPennies, OpenCloseFist |
| Brain-computer interfaces | Code-modulated VEP | 2 | CodedFlickerTargets, CodedSymbols |
| Brain-computer interfaces | SSVEP | 4 | FlickerAttention, FlickerSymbols, FlickerTargets, WirelessFlicker |
| Brain-computer interfaces | Motor imagery | 30 | ImaginedAnkleRest, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedDominantHandRest, ImaginedFeetHands, ImaginedFingers, ImaginedGrasps, ImaginedGripForce, ImaginedHandFeetTongue, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandMusicTempo, ImaginedHandPupils, ImaginedHandSides, ImaginedHandTraining, ImaginedHandsCrossSession, ImaginedHandsEmbodiment, ImaginedHandsFeedback, ImaginedHandsFeet, ImaginedHandsHaptics, ImaginedHandsOnline, ImaginedHandsPhysiology, ImaginedHandsRobot, ImaginedHandsStroke, ImaginedLeftRightHand, ImaginedLimbActions, ImaginedOpenCloseFist, ImaginedRightHandFeet, ImaginedSitStand |
| Brain-computer interfaces | Imagined speech | 2 | ImaginedCommands, InnerSpeech |
| Brain-computer interfaces | Slow cortical potential self-regulation | 2 | SelfRegulationSCP1, SelfRegulationSCP2 |
| Cognitive and affective states | Workload / joint task condition | 6 | ArithmeticDifficulty, CognitiveLoadTasks, MentalArithmetic, MultitaskWorkload, NBackDifficulty, TaskStress |
| Cognitive and affective states | Working memory maintenance | 2 | SternbergMemory, VerbalWorkingMemory |
| Cognitive and affective states | Memory / recognition performance | 1 | SongFamiliarity |
| Cognitive and affective states | Emotion | 3 | AffectiveMusic, NaturalisticEmotion, VideoEmotions |
| Cognitive and affective states | Vigilance / sleep deprivation | 1 | SleepDeprivationRest |
| Cognitive and affective states | Visual imagery | 1 | VisualSpeech |
| Cognitive and affective states | Semantic processing | 4 | SemanticTargets, PythonCodeReading, SentenceViolations, WordRelatedness |
| Cognitive and affective states | Cognitive control and conflict | 2 | FlankerConflict, MoralConflict |
| Cognitive and affective states | Reward and feedback valuation | 3 | BanditGambling, NarrativeReward, ProbabilisticFeedback |
| Cognitive and affective states | Attention and sensory deviance | 3 | AuditoryDeviance, InternalAttention, SpatialAttention |
| Cognitive and affective states | Visual perception | 3 | FaceStimuli, StylisedFaceEmotion, VisualSymmetry |
| Cognitive and affective states | Somatosensory perception | 1 | IllusoryMovement |
| Behaviour and activity | Movement intention | 1 | FingerMovements |
| Behaviour and activity | Overt speech | 1 | PronouncedSpeech |

Subclasses not represented: anaesthesia, consciousness, dedicated error-related-potential decoding, stress, generic human activity recognition, subject identification/authentication and demographic prediction. This does not mean every task has been audited for every possible secondary interpretation. P300 attention targets are counted under BCI rather than counted again as cognitive attention.

## Assignment decisions

Use the **prediction target**, with BCI motor execution following the supplied taxonomy. Clinical cohorts performing a motor task stay clinical when disease/cohort is the label. Motor preparation versus future movement belongs under behaviour/movement intention. Eye-open/closed is a physiological state rather than assumed vigilance. Symptom screening is separated from clinical diagnosis.

ERP is a cross-cutting signal/paradigm family:6 BCI P300 tasks plus1 N400 semantic EEG task (WordRelatedness) gives **7 explicitly documented ERP problems**. Do not turn all7 into P300, or count them twice in the primary-category total. MatchWords is excluded MEG and is not counted.

The previous P300 review missed existing GameTargets (BrainForm/RomaniBF2025ERP) and WalkingTargets. Its baseline4 was incorrect; the correct current baseline is6P300/7explicit ERP. RomaniBF2025ERP must also be removed from proposed new additions because it is already GameTargets.

- **ObsessiveCompulsiveSymptoms:** OCI-threshold symptom grouping in students; not clinical OCD diagnosis.
- **PostCovidRest** (formerly `CovidSurvivors`): COVID-survivor versus close-contact cohort membership during eyes-closed resting EEG (`ds007823 / ds008082`); not acute disease diagnosis.
- **ImaginedArmGraspElbow:** 3-class same-arm motor imagery (`rest`, `right_hand` grasp, `right_elbow_flexion`) across 12 healthy participants (`Tavakolan2017`, Dryad `6qs86` / Zenodo `18967205`, `CC0-1.0`); replaces single-subject `ImaginedRightHandFeetRest` in `by_type("MI")`.
- **ImaginedLimbActions:** 4-class functional right-arm motor imagery (`reaching`, `grasping`, `lifting`, `twisting`) across 7 orthopaedic-impairment patients (`Lee2022`, OpenNeuro `ds004022` v1.0.0, `CC0-1.0`); replaces single-subject `ImaginedLeftRightHandRest` in `by_type("MI")`.
- **ImaginedSitStand** (formerly `SitStand` in `eeg2026`): Mixed imagined transitions and seated/standing idle classes; included in the 30 MI tally.
- **ImaginedDominantHandRest** (formerly `LowCost` in `eeg2026`): Dominant-hand motor imagery versus rest on consumer EEG (`ds003810`).
- **MatchingPennies:** Executed hand raising while imagining the opposite hand; primary assignment motor execution, secondary motor imagery.
- **VisualSpeech:** Visualised circle direction, not spoken or imagined speech.
- **SongFamiliarity:** Correct versus incorrect song identification, not simply familiar versus unfamiliar.
- **TaskStress:** 4-class induced cognitive task-stress classification (`relax`, `stroop`, `arithmetic`, `mirror_image`) across 40 healthy adults (`SAM 40`, Figshare `14562090` v1, `CC-BY-4.0`); replaces unresolved-licence `NBackAudioCondition` in `by_type("Cognitive")`.
- **WordRelatedness:** ERP/N400 semantic task; ERP is also a cross-cutting response/paradigm tag.
- **IllusoryMovement:** Wrist-flexor tendon vibration eliciting illusory movement (`illusory_movement`) versus control bone vibration (`sham_vibration`) across 20 healthy participants (`ds003343` v2.0.1); replaces unresolved-provenance `FeedbackButton` in `by_type("Cognitive")`.
- **StylisedFaceEmotion:** 3-class emotional face visual-transformation encoding (`original_face` AffectNet photographs vs `scrambled_face` 3x3 controls vs `stylised_toon_face` neural style-transfer exaggerated emotional faces) during active SAM affective rating in Block 1 across 26 healthy participants (`ds004324` v1.0.0); replaces single-subject `EyesOpenShut` in `by_type("Cognitive")`.
- **ALSAttention:** Attended versus unattended flashes in ALS participants; not ALS diagnosis.
- **ParkinsonsPedalling:** PD versus control during pedalling; diagnosis target, not activity classification.
- **ParkinsonsWalking:** PD versus control during active treadmill walking; diagnosis target, not gait activity classification.
- **PsychosisRestCohort1 / PsychosisRestCohort2:** Disjoint first-episode psychosis versus healthy control cohorts at eyes-open rest (`ds003944` and `ds003947`).
- **TBIAuditoryOddball:** 3-class TBI diagnosis (control, sub-acute mild TBI, chronic TBI) during Session 1 auditory oddball deviant tones (`ds003522`); diagnosis target, not stimulus-type classification.
- **MigraineRest:** Unmedicated interictal migraineurs versus age- and gender-matched controls during central-cross fixation (`Chamanzar2020`).
- **StrokeHandCues:** Subacute and chronic post-stroke patients versus healthy controls during hand motor imagery (`PardoGarcia2026`, Zenodo `19599466`); clinical cohort target (`Med` / `Clinical`), not left-versus-right MI decoding.
- **AdultSeizures:** Focal ictal seizure versus matched interictal non-seizure 4-second scalp EEG windows across 14 adult epilepsy patients (`Siena Scalp EEG Database`, PhysioNet `siena-scalp-eeg` v1.0.0; activated after `PRED+CT d009` `Cavanagh2019` was verified to duplicate `TBIAuditoryOddball`).
- **AlcoholUseBandit:** Alcohol use disorder (`AUD`) versus non-AUD control cohort during a three-armed bandit task (`ds004595` v1.0.0); clinical cohort target, not reward-valence classification.
- **SchizophreniaConflict / SchizophreniaUltimatum / SchizophreniaMotion:** Three independent clinical schizophrenia cohorts versus healthy controls recorded in distinct cognitive/perceptual paradigms: cognitive control (`Albrecht2019`, `PRED+CT d004`), Ultimatum Game social decision-making (`ds004000` v1.0.0), and coherent motion perception (`ds004367` v1.0.2); diagnosis target in all three.
- **PostCovidVigilance:** Post-COVID neurological fatigue cohort versus healthy controls during psychomotor vigilance testing (`ds007605` v1.0.0); clinical cohort target.
- **ZosterNeuralgiaSleep:** Acute herpes zoster neuralgia (`AHZN`) versus chronic postherpetic neuralgia (`PHN`) pain transition stages during nocturnal sleep EEG (`ds007181` v1.0.1).
- **ParkinsonsReinforcement:** OFF-medication Parkinson's disease patients versus matched controls during probabilistic reinforcement learning (`ds003506` v1.1.0; shared UNM cohort with resting-state `ParkinsonsRest` `ds003490`, separate task recordings).
- **AcuteTBIVisualMemory:** Sub-acute mild traumatic brain injury (3-14 days post-injury, with loss of consciousness) versus matched healthy controls during change-detection visual working memory (`ds003523` v1.1.0; shared UNM baseline cohort with `TBIAuditoryOddball` `ds003522`, separate task recordings).
- **LearningDifficulties:** Paediatric mathematical (`sub-M*`) versus reading (`sub-R*`) learning difficulty subtypes during pre-intervention baseline eyes-open resting EEG (`ses-1`, `run-1` of `ds006260` v1.0.1; clinical diagnostic subtype target, replacing restricted `FibroLiverpool`).
- **FamilialAlzheimersRest:** Asymptomatic `PSEN1-E280A` autosomal-dominant familial Alzheimer's mutation carriers (`sub-G1*`) versus matched non-carrier family controls (`sub-G2*`) during eyes-closed resting EEG in the Antioquia kindred (`ds007427` v1.0.2; completely independent cohort and genetic aetiology from Greek hospital sporadic `Alzheimers` / `DementiaPhotic` and `AlzheimersAuditory`, replacing restricted `FibroUEA`).
- **HaaglandenSleepStages:** 5-class AASM clinical sleep staging (`Wake`, `N1`, `N2`, `N3`, `REM` on central 10.0 s windows of scored 30 s epochs) across 151 adult sleep-disorder patients at Haaglanden Medisch Centrum (`PhysioNet hmc-sleep-staging` v1.1, `CC-BY-4.0`; placed in the Extended `Sleep` niche in `eeg_114.txt` rather than Core `Clinical`, since sleep-stage scoring is physiological state classification rather than disease diagnosis).
- **AdultADHDAttention:** Medication-naive clinically diagnosed adult ADHD (`sub-P*`) versus healthy controls (`sub-T*`) across 56 adults (`28/28`) during `SART` Go/No-Go response-inhibition target trials (`ATTLAPSE`, Zenodo `21472774`, `CC-BY-4.0`).
- **DepressionRest:** Consistently high `BDI >= 13` depression cohort (`46` participants, including `32` DSM `SCID`-interviewed participants) versus consistently low `BDI <= 7` controls (`75` participants) across 30 native `2.0 s` DMDX trigger epochs in baseline `run-01` (`OpenNeuro ds003478` v1.1.0, `CC0-1.0`).
- **ParkinsonsShortInterval** (formerly `ShortIntervalTask` in `eeg2026`): PD versus control in 3 s self-timed interval production (`ds004579`); diagnosis target, not timing-task identity.
- **ArithmeticDifficulty / NBackDifficulty:** Graded mental arithmetic Q-value difficulty (`7` classes, `ds007262`) and visual n-back load (`4` classes, `ds007169`) from the shared University of Hull 20-participant laboratory cohort (Barras & Booth); separate recordings and cognitive paradigms, not independent participant pools.
- **MultitaskWorkload:** 3-level NASA MATB-II multitasking workload across sessions S1 and S2 from the Neuroergonomics 2021 competition (`Zenodo 5055046`), a 15-subject MATB subset of Hinss et al. (`COG-BCI`).
- **CognitiveLoadTasks:** 4-level protocol-defined cognitive load (`neutral`, `low`, `medium`, `high`) pooled across Stroop and mental arithmetic tasks (`CLATEEG26`).
- **SternbergMemory:** 3-level working-memory maintenance load (`3`, `5`, or `7` memorised letters during the 2.0 s post-encoding delay, `ds004117`).
- **NaturalisticEmotion:** 4-quadrant circumplex emotion (`HVHA`, `HVLA`, `LVHA`, `LVLA` from numeric participant ratings `valence >= 5` and `arousal >= 5`) across the 9 byte-intact rated subjects in `DENS` (`ds003751`).
- **SleepDeprivationRest:** Normal sleep versus acute sleep deprivation during eyes-open resting EEG across 68 byte-intact paired participants (`ds004902`).
- **PythonCodeReading / SemanticTargets / SentenceViolations:** Code anomaly (`4` classes, `ds004771`), natural-reading semantic target detection (`2` classes, `ds005383`), and RSVP syntactic/semantic/word-order sentence violations (`5` classes, `ds008711`).
- **FlankerConflict / MoralConflict:** Orthographic flanker interference crossed with lexicality (`6` classes, `ds005866`) and moral intentionality crossed with emotional congruency (`4` classes, `ds004860`).
- **ProbabilisticFeedback / NarrativeReward / BanditGambling:** Reinforcement and gambling win/loss feedback valuation across affective cues (`4` classes, `ds003753`), narrative contexts (`4` classes, `ds007968`), and oscillating 3-armed bandits (`2` classes, `ds003458`).
- **InternalAttention / VisualSymmetry:** Internal mental concentration versus relaxation (`2` classes, `ds002691`) and regular reflection/rotation symmetry versus random dot patterns (`2` classes, `ds004347`).
- **AffectiveMusic / VerbalWorkingMemory:** Self-rated music pleasantness by energy circumplex quadrants (`4` classes, `ds002721`) and verbal Sternberg load (`5`/`6`/`7` letters) crossed with retention versus manipulation (`6` classes, `ds003655`).
- **FaceStimuli / AuditoryDeviance / SpatialAttention:** `ERP CORE` `N170` (`4` visual categories, `ds003061`), `MMN` (`2` passive auditory oddball tones, `ds003064`), and `N2pc` (`2` covert visual attention sides, `ds003065`) recorded at native `1,024 Hz` on the same 40-participant cohort (`001..030` `TRAIN`, `031..040` `TEST`) as `WordRelatedness` (`N400`, `ds003068`); distinct paradigms and recordings, not independent cohorts.

Sources: [dataset descriptions](datasets.md), [provenance](dataset-provenance.md), [BrainForm and other conversions](open-moabb-conversions.md), [selected list](../eeg.txt), [registry](../neuroverse/datasets.py). Machine-readable assignments: [problem-taxonomy.json](problem-taxonomy.json).

## Excluded modalities and restricted datasets retained in the archive

- **FaceDetection:** MEG; excluded from this study, data and registry retained.
- **HandMovementDirection:** MEG; excluded from this study, data and registry retained.
- **MatchWords:** MEG; excluded from this study, data and registry retained.
- **MindReading:** MEG; excluded from this study, data and registry retained.
- **MotorImagery:** ECoG; excluded from this study, data and registry retained.
- **FibroLiverpool:** Restricted-access scalp EEG; excluded from the open-access 90/114 study lists and retained in `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.
- **FibroUEA:** Restricted-access scalp EEG; excluded from the open-access 90/114 study lists and retained in `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.
- **EyesOpenShut:** Single-subject (`N = 1`, 14.9 s continuous UCI `264` recording) scalp EEG; excluded from the multi-subject 90/114 study lists (replaced by `StylisedFaceEmotion`) and retained in `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.
- **FeedbackButton:** Unresolved acquisition provenance and missing subject-to-trial ID mapping; excluded from the 90/114 study lists (replaced by `IllusoryMovement`) and retained in `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.
- **ClinicalSleepStages:** Oversized (`64,889` train + `8,803` test = `73,692` cases, `30.49 GB`) `ISRUC-Sleep` preparation with unverified redistribution terms; excluded from the 90/114 study lists (replaced by `CC-BY-4.0` `HaaglandenSleepStages`) with local data and registry retained.
- **NBackAudioCondition:** Direct local deposit (`23` participants, `16` channels) with public DOI and redistribution licence pending; excluded from the 90/114 open-access study lists (replaced by `CC-BY-4.0` `TaskStress`) with local data and registry retained.
- **LongIntervalTask:** Sibling 7 s interval-timing condition from the same `ds004579` PD/control cohort as `ParkinsonsShortInterval`; archived outside the Core/Extended benchmark lists while retained in `neuroverse_paper` for Rushbrooke et al. (2026) reproduction.
- **ImaginedRightHandFeetRest / ImaginedLeftRightHandRest:** Single-subject (`N = 1` each, `NeuroTUMBCI2025` P1 and P2) scalp-EEG motor imagery protocols; moved to `excluded_archive` (replaced in `by_type("MI")` by multi-subject `ImaginedArmGraspElbow` and `ImaginedLimbActions`) with local files and registry retained.

## Acquisition protocol metadata (`recording_type` and `eyes_condition`)

`neuroverse.datasets.metadata()` exposes two controlled protocol columns derived directly from original acquisition sidecars, BIDS descriptors, and source publications (never inferred solely from dataset names):

- `recording_type`: `resting` (`13` in Core: `11` Clinical, `2` Cognitive), `task` (`73` in Core: `30` MI, `15` Clinical, `28` Cognitive; plus all `24` Extended BCI tasks), `sleep` (`1` in Core Clinical: `ZosterNeuralgiaSleep`; plus `1` in Extended Sleep: `HaaglandenSleepStages`), or `other` (`3` in Core Clinical: continuous inpatient seizure monitoring `AdultSeizures` and `ChildhoodSeizures`, plus routine clinical 10 Hz photic activation `DementiaPhotic`).
- `eyes_condition` (populated only when `recording_type == "resting"`, `None` otherwise): `open` (`7` in Core: `LearningDifficulties`, `MigraineRest`, `ParkinsonsRestIowa`, `ParkinsonsRestUCSD`, `PsychosisRestCohort1`, `PsychosisRestCohort2`, `SleepDeprivationRest`), `closed` (`3` in Core: `Alzheimers`, `FamilialAlzheimersRest`, `PostCovidRest`), `mixed` (`3` in Core: `DepressionRest` with 15 eyes-closed + 15 eyes-open 2.0 s triggers per subject, `ParkinsonsRest` with 60 s eyes-closed + 60 s eyes-open segments per subject, and `RestingEyeState` classifying eyes-closed vs eyes-open resting blocks), or `unknown` (`0` in Core; `FibroUEA` in `excluded_archive`).
