# Neuroverse missing results audit, 3 December 2026

Baseline commit 904a100. This audit covers every blank in the [115-problem, 119-configuration score matrix](../results/neuroverse/balacc.csv). All 16 headline classifiers have complete Core90 results.

The Iridis pull and the Hali reachability test were denied on SSH port 22 before login. No files were transferred and no jobs were submitted. The desktop prediction tree had no canonical or aliased testResample0.csv for any blank cell. Follow-up studies were excluded.

The [registry summary](../results/registry/summary.md) and [missing registry](../results/registry/missing.csv) were cross-checked with the raw saved snapshots for Hali (2026-12-03 08:07) and Iridis (2026-12-03 08:15). The missing registry directly covers 931 matrix cells after alias resolution. The snapshots add extended, stopped and dormant experiment evidence. Jobs on Iridis are attributed to the cluster named by the experiment. Group d means no submission is evidenced in the sources checked. Group b is a saved record and needs live confirmation.

| Scope | (a) Reported done | (b) Queue or job record | (c) Failed, cancelled or held | (d) No submission evidence | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Core90 | 0 | 355 | 492 | 472 | 1319 |
| Extended only | 164 | 34 | 109 | 283 | 590 |

The snapshots identify 164 distinct fetch candidates (0 Core90), after excluding the four retired configurations. Some appear on multiple clusters. [Fetch candidate paths](#fetch-candidates)

✓ marks 98 provisional short jobs, including 82 Core90 cells. A tick requires at least three completed runs of the same CPU configuration on problems with at least half the target training-array size, and a 75th percentile recorded fit-plus-predict time of at most 30 minutes. Confirm live status before approving any job. Core90 ticked configurations are LogisticRegression, MiniROCKET, RandomForest, RiemannianKNN-OAS, RiemannianMDM-OAS.

The seven 71/90 architectures have missing problems of multiple post-resampling lengths and stopped farm records. Preflight each original architecture on the actual input length. A stopped farm entry does not establish a short-series exception. The TDE exclusion of ClinicalSleepStages is outside the active matrix.

## Refresh gate

Re-export after a successful transfer. Use export_wide_snapshot on D:/Results/EEG with its existing skip set plus CBraMod-LP, LaBraM-LP, REVE-LP and LUNA-LP. Carry forward the previous four DROPPED_FROM_REGISTRY columns. Reject the staged export if any populated score changes or disappears. Then regenerate the dashboard with python -m neuroverse.experiments.tables and run tests with a workspace scratch --basetemp. The transfer gate was not met.

## Core90

| Classifier | Missing problems | Group | Evidence | Proposed action | Short |
| --- | --- | :---: | --- | --- | :---: |
| AUG-TANG-SVM-MOABB | AlzheimersAuditory, ChildhoodSeizures, IllusoryMovement, MultitaskWorkload, NBackDifficulty, PostCovidRest, SchizophreniaUltimatum, SleepDeprivationRest, SternbergMemory, StylisedFaceEmotion, TBIAuditoryOddball, ZosterNeuralgiaSleep | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| AUG-TANG-SVM-MOABB | ImaginedArmMovements, ImaginedGrasps, ImaginedHandsPhysiology | c | Seven-day timeout | Review runtime and resources before proposing a retry. |  |
| AUG-TANG-SVM-MOABB | ImaginedFingers, ImaginedHandsFeedback | c | Non-positive-definite covariance | Diagnose covariance conditioning. Any changed regularisation is a variant. |  |
| AUG-TANG-SVM-MOABB | VerbalWorkingMemory, VideoEmotions | c | Time limit | Review runtime and resources before proposing a retry. |  |
| BIOT-FT-random | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, Alzheimers, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, ChildhoodSeizures, CognitiveLoadTasks, DementiaPhotic, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedAnkleRest, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedDominantHandRest, ImaginedFeetHands, ImaginedFingers, ImaginedGrasps, ImaginedGripForce, ImaginedHandFeetTongue, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandMusicTempo, ImaginedHandPupils, ImaginedHandsCrossSession, ImaginedHandsEmbodiment, ImaginedHandsFeedback, ImaginedHandsFeet, ImaginedHandsHaptics, ImaginedHandSides, ImaginedHandsOnline, ImaginedHandsPhysiology, ImaginedHandsRobot, ImaginedHandsStroke, ImaginedHandTraining, ImaginedLeftRightHand, ImaginedLimbActions, ImaginedOpenCloseFist, ImaginedRightHandFeet, ImaginedSitStand, InternalAttention, LearningDifficulties, MentalArithmetic, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ObsessiveCompulsiveSymptoms, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRest, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsShortInterval, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, RestingEyeState, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SongFamiliarity, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VideoEmotions, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | c | Parked by decision | Leave parked unless Tony reinstates this control. |  |
| Catch22 | ImaginedHandsPhysiology | c | Time limit | Review runtime and resources before proposing a retry. |  |
| Catch22 | ObsessiveCompulsiveSymptoms | c | OOM at 230G | Check the original job log and diagnose the failure before retrying. |  |
| CBraMod | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedHandMusicTempo, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CBraMod-random | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedHandMusicTempo, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CNN | AdultSeizures, ArithmeticDifficulty, CognitiveLoadTasks, DepressionRest, MoralConflict, NBackDifficulty, ZosterNeuralgiaSleep | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| ContraWR-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| ContraWR-NB | ImaginedLimbActions, ZosterNeuralgiaSleep | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| CSP+LDA | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| CSP+LDA | ImaginedHandSides | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| CSP+SVM | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| CSP+SVM | ImaginedHandSides | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| CTNet-NB | IllusoryMovement, StylisedFaceEmotion | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| Deep4Net-NB | AlcoholUseBandit, PostCovidVigilance | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| DrCIF-200 | AdultADHDAttention, AffectiveMusic, AuditoryDeviance, BanditGambling, DepressionRest, FaceStimuli, FlankerConflict, MultitaskWorkload, ParkinsonsWalking, SchizophreniaConflict, SchizophreniaUltimatum, SleepDeprivationRest, SpatialAttention, TaskStress, VerbalWorkingMemory | c | cancelled by user | Keep cancelled unless Tony reinstates the cell. |  |
| DrCIF-200 | ImaginedArmGraspElbow, ImaginedLimbActions | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| EEGConformer-NB | AcuteTBIVisualMemory, FamilialAlzheimersRest, ParkinsonsReinforcement | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| EEGNet-NB | IllusoryMovement, PostCovidVigilance, StylisedFaceEmotion | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| EEGPT-FT-random | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, Alzheimers, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, ChildhoodSeizures, CognitiveLoadTasks, DementiaPhotic, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedAnkleRest, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedDominantHandRest, ImaginedFeetHands, ImaginedFingers, ImaginedGrasps, ImaginedGripForce, ImaginedHandFeetTongue, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandMusicTempo, ImaginedHandPupils, ImaginedHandsCrossSession, ImaginedHandsEmbodiment, ImaginedHandsFeedback, ImaginedHandsFeet, ImaginedHandsHaptics, ImaginedHandSides, ImaginedHandsOnline, ImaginedHandsPhysiology, ImaginedHandsRobot, ImaginedHandsStroke, ImaginedHandTraining, ImaginedLeftRightHand, ImaginedLimbActions, ImaginedOpenCloseFist, ImaginedRightHandFeet, ImaginedSitStand, InternalAttention, LearningDifficulties, MentalArithmetic, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ObsessiveCompulsiveSymptoms, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRest, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsShortInterval, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, RestingEyeState, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SongFamiliarity, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VideoEmotions, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | c | Parked by decision | Leave parked unless Tony reinstates this control. |  |
| EEGSimpleConv-NB | PostCovidVigilance | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| EEGTCNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ParkinsonsReinforcement, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| EEGTCNet-NB | PostCovidVigilance, SchizophreniaConflict | d | Stopped or dormant plan, no submission | Verify cluster history, inputs and resource requirements before scheduling. |  |
| FBCNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| FBLightConvNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, AuditoryDeviance, BanditGambling, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, InternalAttention, LearningDifficulties, MoralConflict, MultitaskWorkload, NarrativeReward, NBackDifficulty, ParkinsonsReinforcement, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| FBLightConvNet-NB | AffectiveMusic, ArithmeticDifficulty, CognitiveLoadTasks, ImaginedFingers, MigraineRest, NaturalisticEmotion, ParkinsonsWalking, PsychosisRestCohort1, PsychosisRestCohort2, SleepDeprivationRest | c | Retired, historical completion recorded | Preserve the prior column and leave gaps empty. |  |
| FBMSNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| FreshPRINCE | AdultADHDAttention, DepressionRest | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| FreshPRINCE | AffectiveMusic, ChildhoodSeizures, ImaginedArmMovements, ImaginedArmTasks, ImaginedFingers, ImaginedHandMusicTempo, ImaginedHandsHaptics, ImaginedHandsPhysiology, MigraineRest, ObsessiveCompulsiveSymptoms, ParkinsonsShortInterval, PostCovidVigilance, PsychosisRestCohort1, PsychosisRestCohort2, SchizophreniaConflict, SchizophreniaMotion, SleepDeprivationRest, VideoEmotions | c | Time limit | Review runtime and resources before proposing a retry. |  |
| FreshPRINCE | FamilialAlzheimersRest | c | Killed | Check the original job log and diagnose the failure before retrying. |  |
| FreshPRINCE | ImaginedArmGraspElbow | b | Submitted at snapshot (iridisx) | Check the owning cluster and collect completed results before replacing jobs. |  |
| FreshPRINCE | ParkinsonsRestIowa, SchizophreniaUltimatum | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| HC2-500-pc | AdultADHDAttention, AuditoryDeviance, ChildhoodSeizures, DepressionRest, FaceStimuli, FlankerConflict, ImaginedArmGraspElbow, ImaginedHandMusicTempo, ImaginedLimbActions, MultitaskWorkload, ObsessiveCompulsiveSymptoms, ParkinsonsWalking, PostCovidRest, PsychosisRestCohort1, SentenceViolations, SpatialAttention, StylisedFaceEmotion, TaskStress, VerbalWorkingMemory, VideoEmotions | d | No run in available registry or snapshots | Check component train/test files including TDE. Assemble only complete inputs. |  |
| IFNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| LaBraM | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedFingers, ImaginedHandMusicTempo, ImaginedHandsCrossSession, ImaginedHandsPhysiology, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM-FT-random | Alzheimers, DementiaPhotic, ImaginedHandMusicTempo | d | Longer than the 16 s input limit | Propose the matched centred 16 s random-weight control. |  |
| LaBraM-random | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedFingers, ImaginedHandMusicTempo, ImaginedHandsCrossSession, ImaginedHandsPhysiology, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LITETime-MV | AffectiveMusic, FaceStimuli, FlankerConflict, ImaginedArmGraspElbow, ImaginedFingers, PostCovidVigilance, SchizophreniaConflict, SpatialAttention | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| LITETime-MV | ChildhoodSeizures, ImaginedHandMusicTempo, ObsessiveCompulsiveSymptoms, VideoEmotions | c | Time limit | Review runtime and resources before proposing a retry. |  |
| LITETime-MV | PsychosisRestCohort1, PsychosisRestCohort2 | d | Stopped or dormant plan, no submission | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LogisticRegression | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow, ImaginedLimbActions | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| LogVar-SVM-MOABB | ImaginedHandFootActions | c | Time limit | Review runtime and resources before proposing a retry. |  |
| MiniROCKET | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedAnkleRest, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedGrasps, ImaginedGripForce, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandMusicTempo, ImaginedHandPupils, ImaginedHandsCrossSession, ImaginedHandsEmbodiment, ImaginedHandsFeedback, ImaginedHandsFeet, ImaginedHandsHaptics, ImaginedHandSides, ImaginedHandsOnline, ImaginedHandsRobot, ImaginedHandsStroke, ImaginedHandTraining, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRest, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidRest, ProbabilisticFeedback, PythonCodeReading, RestingEyeState, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| MiniROCKET | ChildhoodSeizures, ImaginedFingers, ImaginedHandsPhysiology, ObsessiveCompulsiveSymptoms, PostCovidVigilance, PsychosisRestCohort1, PsychosisRestCohort2 | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RandomForest | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow, ImaginedLimbActions | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| RiemannianKNN | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| RiemannianKNN | ChildhoodSeizures | b | Waiting at snapshot (iridis6) | Check the owning cluster and collect completed results before replacing jobs. |  |
| RiemannianKNN-OAS | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-OAS | ImaginedLimbActions | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| RiemannianMDM | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| RiemannianMDM | AlzheimersAuditory, ImaginedHandsFeedback, PostCovidRest | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| RiemannianMDM | ChildhoodSeizures | b | Waiting at snapshot (iridis6) | Check the owning cluster and collect completed results before replacing jobs. |  |
| RiemannianMDM-OAS | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow, ImaginedLimbActions | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| ROCKET | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, ChildhoodSeizures, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedAnkleRest, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedFingers, ImaginedGrasps, ImaginedGripForce, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandMusicTempo, ImaginedHandPupils, ImaginedHandsCrossSession, ImaginedHandsEmbodiment, ImaginedHandsFeedback, ImaginedHandsFeet, ImaginedHandsHaptics, ImaginedHandSides, ImaginedHandsOnline, ImaginedHandsPhysiology, ImaginedHandsRobot, ImaginedHandsStroke, ImaginedHandTraining, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ObsessiveCompulsiveSymptoms, ParkinsonsPedalling, ParkinsonsReinforcement, ParkinsonsRest, ParkinsonsRestIowa, ParkinsonsRestUCSD, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, RestingEyeState, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VideoEmotions, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| RotationForest | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, PsychosisRestCohort1, PsychosisRestCohort2 | c | cancelled by user | Keep cancelled unless Tony reinstates the cell. |  |
| RotationForest | ChildhoodSeizures, VideoEmotions | b | Submitted at snapshot (iridis6, iridisx) | Check the owning cluster and collect completed results before replacing jobs. |  |
| RotationForest | ImaginedHandsPhysiology | c | Time limit | Review runtime and resources before proposing a retry. |  |
| SCCNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| ShallowFBCSPNet-NB | AdultSeizures, ZosterNeuralgiaSleep | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| SincShallowNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| SleepStagerChambon2018-NB | AcuteTBIVisualMemory, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, CognitiveLoadTasks, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MultitaskWorkload, NaturalisticEmotion, ParkinsonsReinforcement, ParkinsonsWalking, PsychosisRestCohort1, PsychosisRestCohort2, SchizophreniaMotion, SleepDeprivationRest, SternbergMemory, StrokeHandCues, TaskStress, VerbalWorkingMemory, ZosterNeuralgiaSleep | c | Retired, historical completion recorded | Preserve the prior column and leave gaps empty. |  |
| SleepStagerChambon2018-NB | AdultADHDAttention, AuditoryDeviance, BanditGambling, FaceStimuli, FlankerConflict, MoralConflict, NarrativeReward, NBackDifficulty, PostCovidVigilance, ProbabilisticFeedback, PythonCodeReading, SchizophreniaConflict, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SpatialAttention, StylisedFaceEmotion, TBIAuditoryOddball, VisualSymmetry, WordRelatedness | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| SSTDPN-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, WordRelatedness, ZosterNeuralgiaSleep | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| SVM | AdultADHDAttention, DepressionRest, ImaginedArmGraspElbow, ImaginedLimbActions | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| TDE | AdultADHDAttention, AuditoryDeviance, ChildhoodSeizures, DepressionRest, FaceStimuli, FlankerConflict, ImaginedArmGraspElbow, ImaginedLimbActions, MultitaskWorkload, ObsessiveCompulsiveSymptoms, ParkinsonsWalking, PostCovidRest, PsychosisRestCohort1, SentenceViolations, SpatialAttention, StylisedFaceEmotion, TaskStress, VerbalWorkingMemory | c | cancelled by user | Keep cancelled unless Tony reinstates the cell. |  |
| TDE | VideoEmotions | c | TDE deliberately dropped | Leave empty under the current protocol. |  |
| TIDNet-NB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AlcoholUseBandit, DepressionRest, FamilialAlzheimersRest, IllusoryMovement, ImaginedArmGraspElbow, ImaginedLimbActions, LearningDifficulties, ParkinsonsReinforcement, PostCovidVigilance, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, StrokeHandCues, StylisedFaceEmotion, TaskStress, ZosterNeuralgiaSleep | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| TRACE | BanditGambling, ChildhoodSeizures, ImaginedHandsPhysiology, MultitaskWorkload, ObsessiveCompulsiveSymptoms, PostCovidRest, VideoEmotions | c | Time limit | Review runtime and resources before proposing a retry. |  |
| TRACE | NBackDifficulty, SternbergMemory | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| TRCSP-LDA-MOABB | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, Alzheimers, AlzheimersAuditory, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, ChildhoodSeizures, CognitiveLoadTasks, DementiaPhotic, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedArmMovements, ImaginedArmTasks, ImaginedFingers, ImaginedGrasps, ImaginedGripForce, ImaginedHandFeetTongue, ImaginedHandFootActions, ImaginedHandGestures, ImaginedHandsFeet, ImaginedLimbActions, ImaginedSitStand, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidRest, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TaskStress, TBIAuditoryOddball, VerbalWorkingMemory, VideoEmotions, VisualSymmetry, ZosterNeuralgiaSleep | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| XDAWN | AcuteTBIVisualMemory, AdultADHDAttention, AdultSeizures, AffectiveMusic, AlcoholUseBandit, ArithmeticDifficulty, AuditoryDeviance, BanditGambling, CognitiveLoadTasks, DepressionRest, FaceStimuli, FamilialAlzheimersRest, FlankerConflict, IllusoryMovement, ImaginedArmGraspElbow, ImaginedFingers, ImaginedLimbActions, InternalAttention, LearningDifficulties, MigraineRest, MoralConflict, MultitaskWorkload, NarrativeReward, NaturalisticEmotion, NBackDifficulty, ParkinsonsReinforcement, ParkinsonsWalking, PostCovidVigilance, ProbabilisticFeedback, PsychosisRestCohort1, PsychosisRestCohort2, PythonCodeReading, SchizophreniaConflict, SchizophreniaMotion, SchizophreniaUltimatum, SemanticTargets, SentenceViolations, SleepDeprivationRest, SpatialAttention, SternbergMemory, StrokeHandCues, StylisedFaceEmotion, TBIAuditoryOddball, VerbalWorkingMemory, VisualSymmetry, ZosterNeuralgiaSleep | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| XdawnCov-MDM-MOABB | StylisedFaceEmotion | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| XdawnCov-TS-SVM-MOABB | ImaginedHandsFeedback | c | Time limit | Review runtime and resources before proposing a retry. |  |
| XdawnCov-TS-SVM-MOABB | StylisedFaceEmotion | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |

## Extended only

| Classifier | Missing problems | Group | Evidence | Proposed action | Short |
| --- | --- | :---: | --- | --- | :---: |
| Arsenal | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| ATCNet-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| AttentionBaseNet-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| AUG-TANG-SVM-MOABB | ALSAttention, FlickerSymbols, GameTargets, VisualSubjects | c | Time limit | Review runtime and resources before proposing a retry. |  |
| AUG-TANG-SVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| AUG-TANG-SVM-MOABB | ImaginedCommands | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| AUG-TANG-SVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| BDTCN-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| BDTCN-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| BIOT-FT | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| BIOT-FT-random | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | c | Parked by decision | Leave parked unless Tony reinstates this control. |  |
| BrainModule-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| BrainModule-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| Catch22 | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| Catch22 | SymbolAttention | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| CBraMod | FlickerAttention, HaaglandenSleepStages | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CBraMod-FT | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CBraMod-FT | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CBraMod-FT-enc | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CBraMod-FT-random | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CBraMod-random | FlickerAttention, HaaglandenSleepStages | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CNN | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| ContraWR-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| ContraWR-NB | HaaglandenSleepStages | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| CoSpectraLR-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+LDA | FlickerAttention | a | Done at snapshot (hali, iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+LDA | HaaglandenSleepStages | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| CSP+LDA-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+LDA-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| CSP+LDA-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+LDA-BP830 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| CSP+SVM | FlickerAttention | a | Done at snapshot (hali, iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+SVM | HaaglandenSleepStages | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| CSP+SVM | SymbolAttention | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| CSP+SVM-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+SVM-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| CSP+SVM-BP140 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CSP+SVM-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP+SVM-BP830 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| CSP+SVM-BP830 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CSP-LDA-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP-SVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| CSP-SVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| CTNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DE-LR | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DE-SVM | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DE-SVM | SymbolAttention | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| Deep4Net-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DLCSP-shLDA-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DrCIF | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DrCIF | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| DrCIF-200 | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| DrCIF-200 | HaaglandenSleepStages | c | cancelled by user | Keep cancelled unless Tony reinstates the cell. |  |
| DrCIF-200 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| EEGConformer-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGInceptionERP-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGInceptionMI-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGInceptionMI-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| EEGITNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGITNet-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| EEGMiner-NB | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerSymbols, FlickerTargets, GameTargets, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| EEGMiner-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGMiner-NB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| EEGNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGNeX-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGNeX-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| EEGPT-FT | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| EEGPT-FT-random | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | c | Parked by decision | Leave parked unless Tony reinstates this control. |  |
| EEGSimpleConv-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGSimpleConv-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| EEGTCNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| EEGTCNet-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| ERPCov-MDM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| ERPCov-MDM-MOABB | FlickerSymbols | c | OOM at 480G | Check the original job log and diagnose the failure before retrying. |  |
| FBCNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FBCNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| FBCSP-SVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FBCSP-SVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| FBCSP-SVM-MOABB | VisualSubjects | c | Time limit | Review runtime and resources before proposing a retry. |  |
| FBLightConvNet-NB | ALSAttention, FingerMovements, FlickerAttention, GameTargets, HaaglandenSleepStages, MatchingPennies, SpellerFlashes, SymbolAttention, VisualSubjects, WalkingTargets | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| FBMSNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FBMSNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| FBTRCA | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FgMDM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FreshPRINCE | ArmCoordination, MatchingPennies | c | Time limit | Review runtime and resources before proposing a retry. |  |
| FreshPRINCE | ArmMovements, CodedSymbols, FlickerSymbols, ImaginedCommands, InnerSpeech, PronouncedSpeech, SymbolAttention, VisualSpeech, VisualSubjects | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| FreshPRINCE | FeetHands, OpenCloseFist | b | Submitted at snapshot (iridisx) | Check the owning cluster and collect completed results before replacing jobs. |  |
| FreshPRINCE | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| FreshPRINCE | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| GCNsNet-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| HC2 | CodedSymbols, FlickerAttention | d | Stopped or dormant plan, no submission | Verify cluster history, inputs and resource requirements before scheduling. |  |
| HC2 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| HC2-500-pc | CodedSymbols, FlickerAttention, HaaglandenSleepStages, SymbolAttention, VisualSubjects | d | No run in available registry or snapshots | Check component train/test files including TDE. Assemble only complete inputs. |  |
| IFNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| IFNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| InceptionTime | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| InceptionTime | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM | ArmMovements, FlickerAttention, HaaglandenSleepStages, InnerSpeech, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, VisualSpeech, WalkingTargets | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM-FT | ArmMovements, FingerMovements, FlickerAttention, InnerSpeech, PronouncedSpeech, VisualSpeech | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| LaBraM-FT | CodedSymbols, SelfRegulationSCP1, SelfRegulationSCP2, SymbolAttention, WalkingTargets | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM-FT-random | ArmMovements, VisualSpeech | d | Stopped or dormant plan, no submission | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM-FT-random | CodedSymbols | d | Longer than the 16 s input limit | Propose the matched centred 16 s random-weight control. |  |
| LaBraM-FT-random | FingerMovements, FlickerAttention | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| LaBraM-FT-random | SelfRegulationSCP1, SelfRegulationSCP2, SymbolAttention, WalkingTargets | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LaBraM-random | ArmMovements, FlickerAttention, HaaglandenSleepStages, InnerSpeech, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, VisualSpeech, WalkingTargets | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LITETime-MV | CodedSymbols, VisualSubjects | c | Time limit | Review runtime and resources before proposing a retry. |  |
| LITETime-MV | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| LITETime-MV | FlickerSymbols | a | Done at snapshot (iridisx) | Fetch after reconnecting and verify the fixed split. |  |
| LITETime-MV | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LogisticRegression | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| LogisticRegression | HaaglandenSleepStages | a | Done at snapshot (iridis6) | Fetch after reconnecting and verify the fixed split. |  |
| LogVar-LDA-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| LogVar-SVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| LogVar-SVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LUNA-FT | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| LUNA-FT-random | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| MDM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| MiniROCKET | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, SpellerFlashes, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Confirm absent on both clusters. Short fixed-split candidate based on desktop timings. | ✓ |
| MiniROCKET | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| MRHydra | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| MRHydra | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| MSCFormer-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| MSVTNet-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| QUANT | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RandomForest | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RandomForest | HaaglandenSleepStages | a | Done at snapshot (iridis6) | Fetch after reconnecting and verify the fixed split. |  |
| RDST | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RDST | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| REVE-FT | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| REVE-FT-random | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FeetHands, FingerMovements, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, MatchingPennies, OpenCloseFist, PronouncedSpeech, SelfRegulationSCP1, SelfRegulationSCP2, SpellerFlashes, SymbolAttention, VisualSpeech, VisualSubjects, WalkingTargets, WirelessFlicker | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN | FlickerAttention | a | Done at snapshot (hali, iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN | HaaglandenSleepStages | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| RiemannianKNN | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-LWF | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-LWF | HaaglandenSleepStages, VisualSubjects | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-LWF | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-LWF-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-LWF-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-LWF-BP140 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-LWF-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-LWF-BP830 | HaaglandenSleepStages, VisualSubjects | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-LWF-BP830 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-OAS | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-OAS | HaaglandenSleepStages | a | Done at snapshot (iridis6) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-OAS | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-OAS-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-OAS-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-OAS-BP140 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianKNN-OAS-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianKNN-OAS-BP830 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianKNN-OAS-BP830 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianMDM | FlickerAttention | a | Done at snapshot (hali, iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM | HaaglandenSleepStages | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| RiemannianMDM-LWF | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-LWF | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianMDM-LWF | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianMDM-LWF-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-LWF-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianMDM-LWF-BP140 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianMDM-LWF-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-LWF-BP830 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianMDM-LWF-BP830 | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RiemannianMDM-OAS | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-OAS | HaaglandenSleepStages | a | Done at snapshot (iridis6) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianMDM-OAS-BP140 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-OAS-BP140 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| RiemannianMDM-OAS-BP830 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RiemannianMDM-OAS-BP830 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| ROCKET | ALSAttention, ArmCoordination, ArmMovements, CodedFlickerTargets, CodedSymbols, FlickerAttention, FlickerSymbols, FlickerTargets, GameTargets, HaaglandenSleepStages, SpellerFlashes, VisualSubjects, WalkingTargets, WirelessFlicker | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| ROCKET | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| RotationForest | ArmMovements, CodedSymbols | a | Done at snapshot (iridis6, iridisx) | Fetch after reconnecting and verify the fixed split. |  |
| RotationForest | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| RotationForest | FlickerSymbols | b | Submitted at snapshot (iridis6, iridisx) | Check the owning cluster and collect completed results before replacing jobs. |  |
| RotationForest | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| SCCNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| SCCNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| ShallowFBCSPNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| ShallowFBCSPNet-NB | HaaglandenSleepStages | b | Submitted at snapshot (hali) | Check the owning cluster and collect completed results before replacing jobs. |  |
| SincShallowNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| SincShallowNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| SleepStagerChambon2018-NB | ALSAttention, FingerMovements, GameTargets, SpellerFlashes, SymbolAttention, VisualSubjects, WalkingTargets | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| SleepStagerChambon2018-NB | FlickerAttention, HaaglandenSleepStages | c | Retired, historical completion recorded | Preserve the prior column and leave gaps empty. |  |
| SPARCNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| SPARCNet-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| SSTDPN-NB | ALSAttention, FingerMovements, FlickerAttention, GameTargets, HaaglandenSleepStages, MatchingPennies, SpellerFlashes, SymbolAttention, VisualSubjects, WalkingTargets | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| STC | CodedSymbols | b | Submitted at snapshot (iridis6) | Check the owning cluster and collect completed results before replacing jobs. |  |
| STC | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| STC | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| SVM | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| SVM | FlickerSymbols, HaaglandenSleepStages | a | Done at snapshot (iridis6) | Fetch after reconnecting and verify the fixed split. |  |
| SVM | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| SyncNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| SyncNet-NB | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| TCFormer-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TDE | FlickerAttention | a | Done at snapshot (iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TDE | HaaglandenSleepStages, VisualSubjects | c | cancelled by user | Keep cancelled unless Tony reinstates the cell. |  |
| TDE | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| TemplateCCA-BP640 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TemplateCCA-BP640 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| TIDNet-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TIDNet-NB | HaaglandenSleepStages | d | Stopped or dormant plan, no submission | Preflight post-resampling length and the original architecture settings. |  |
| TMSANet-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TRACE | ArmMovements, ImaginedCommands | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| TRACE | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TRACE | FlickerSymbols, VisualSubjects | c | Time limit | Review runtime and resources before proposing a retry. |  |
| TRACE | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| TRCA-BP640 | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TRCA-BP640 | HaaglandenSleepStages | a | Done at snapshot (hali) | Fetch after reconnecting and verify the fixed split. |  |
| TRCSP-LDA-MOABB | ArmMovements, CodedFlickerTargets, CodedSymbols, FlickerAttention, FlickerSymbols, FlickerTargets, HaaglandenSleepStages, ImaginedCommands, InnerSpeech, PronouncedSpeech, VisualSpeech, WirelessFlicker | c | Retired configuration | Preserve the prior column and leave gaps empty. |  |
| TSception-NB | ArmMovements, CodedSymbols, FlickerSymbols, InnerSpeech, PronouncedSpeech, VisualSpeech, VisualSubjects | a | Done at snapshot (iridisx) | Fetch after reconnecting and verify the fixed split. |  |
| TSception-NB | FlickerAttention | a | Done at snapshot (iridisx) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TSception-NB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| TSEN-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TSLR-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TSLR-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TSSVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| TSSVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| XDAWN | CodedSymbols | b | Waiting at snapshot (iridis6) | Check the owning cluster and collect completed results before replacing jobs. |  |
| XDAWN | FlickerAttention | a | Done at snapshot (hali, iridis6) | Fetch only after confirming this run used the revised microvolt archive. |  |
| XDAWN | FlickerSymbols | c | Killed | Check the original job log and diagnose the failure before retrying. |  |
| XDAWN | HaaglandenSleepStages | b | Queued at snapshot (hali) | Confirm queue or farm state before any replacement. |  |
| xDAWN-LDA-MOABB | CodedSymbols | c | Python exception | Check the original job log and diagnose the failure before retrying. |  |
| xDAWN-LDA-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| XdawnCov-MDM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| XdawnCov-TS-SVM-MOABB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |
| XdawnCov-TS-SVM-MOABB | SymbolAttention | d | No run in available registry or snapshots | Verify cluster history, inputs and resource requirements before scheduling. |  |
| XdawnCov-TS-SVM-MOABB | VisualSubjects | c | Time limit | Review runtime and resources before proposing a retry. |  |
| XdawnTSLR-NB | FlickerAttention | a | Done at snapshot (hali) | Fetch only after confirming this run used the revised microvolt archive. |  |

## Fetch candidates

Paths are relative to the named cluster's Results/EEG directory. Check benchmark split labels and case count before installing predictions, and reconcile duplicate results.

| Cluster | Experiment | Classifier | Problem | Raw prediction path |
| --- | --- | --- | --- | --- |
| hali | eeg-baselines | TSLR-NB | FlickerAttention | FeatureBased/TSLR-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines-mi | TSLR-MOABB | FlickerAttention | FeatureBased/TSLR-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines2 | DE-LR | FlickerAttention | FeatureBased/DE-LR/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines2 | DE-SVM | FlickerAttention | FeatureBased/DE-SVM/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines2 | TRCA-BP640 | FlickerAttention | DistanceBased/TRCA-BP640/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines2 | TRCA-BP640 | HaaglandenSleepStages | DistanceBased/TRCA-BP640/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-baselines2 | TemplateCCA-BP640 | FlickerAttention | DistanceBased/TemplateCCA-BP640/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines2 | TemplateCCA-BP640 | HaaglandenSleepStages | DistanceBased/TemplateCCA-BP640/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-baselines3 | CoSpectraLR-NB | FlickerAttention | FeatureBased/CoSpectraLR-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines3 | FBTRCA | FlickerAttention | DistanceBased/FBTRCA/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-baselines3 | XdawnTSLR-NB | FlickerAttention | FeatureBased/XdawnTSLR-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-cpu | CSP+LDA | FlickerAttention | FeatureBased/CSP+LDA/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-cpu | CSP+SVM | FlickerAttention | FeatureBased/CSP+SVM/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-cpu | RiemannianKNN | FlickerAttention | DistanceBased/RiemannianKNN/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-cpu | RiemannianMDM | FlickerAttention | DistanceBased/RiemannianMDM/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-cpu | XDAWN | FlickerAttention | FeatureBased/XDAWN/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-ctnet | CTNet-NB | FlickerAttention | DeepLearning/CTNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | ALSAttention | DeepLearning/EEGMiner-NB/Predictions/ALSAttention/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | ArmCoordination | DeepLearning/EEGMiner-NB/Predictions/ArmCoordination/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | ArmMovements | DeepLearning/EEGMiner-NB/Predictions/ArmMovements/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | CodedFlickerTargets | DeepLearning/EEGMiner-NB/Predictions/CodedFlickerTargets/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | CodedSymbols | DeepLearning/EEGMiner-NB/Predictions/CodedSymbols/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | FeetHands | DeepLearning/EEGMiner-NB/Predictions/FeetHands/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | FingerMovements | DeepLearning/EEGMiner-NB/Predictions/FingerMovements/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | FlickerAttention | DeepLearning/EEGMiner-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | FlickerSymbols | DeepLearning/EEGMiner-NB/Predictions/FlickerSymbols/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | FlickerTargets | DeepLearning/EEGMiner-NB/Predictions/FlickerTargets/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | GameTargets | DeepLearning/EEGMiner-NB/Predictions/GameTargets/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | ImaginedCommands | DeepLearning/EEGMiner-NB/Predictions/ImaginedCommands/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | InnerSpeech | DeepLearning/EEGMiner-NB/Predictions/InnerSpeech/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | MatchingPennies | DeepLearning/EEGMiner-NB/Predictions/MatchingPennies/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | OpenCloseFist | DeepLearning/EEGMiner-NB/Predictions/OpenCloseFist/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | PronouncedSpeech | DeepLearning/EEGMiner-NB/Predictions/PronouncedSpeech/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | SelfRegulationSCP1 | DeepLearning/EEGMiner-NB/Predictions/SelfRegulationSCP1/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | SelfRegulationSCP2 | DeepLearning/EEGMiner-NB/Predictions/SelfRegulationSCP2/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | SpellerFlashes | DeepLearning/EEGMiner-NB/Predictions/SpellerFlashes/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | VisualSpeech | DeepLearning/EEGMiner-NB/Predictions/VisualSpeech/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | VisualSubjects | DeepLearning/EEGMiner-NB/Predictions/VisualSubjects/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | WalkingTargets | DeepLearning/EEGMiner-NB/Predictions/WalkingTargets/testResample0.csv |
| hali | eeg-eegminer-cpu | EEGMiner-NB | WirelessFlicker | DeepLearning/EEGMiner-NB/Predictions/WirelessFlicker/testResample0.csv |
| hali | eeg-eegnet-nb | EEGNet-NB | FlickerAttention | DeepLearning/EEGNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | CSP+LDA-BP140 | FlickerAttention | FeatureBased/CSP+LDA-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | CSP+LDA-BP140 | HaaglandenSleepStages | FeatureBased/CSP+LDA-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | CSP+LDA-BP830 | FlickerAttention | FeatureBased/CSP+LDA-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | CSP+LDA-BP830 | HaaglandenSleepStages | FeatureBased/CSP+LDA-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | CSP+SVM-BP140 | FlickerAttention | FeatureBased/CSP+SVM-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | CSP+SVM-BP140 | HaaglandenSleepStages | FeatureBased/CSP+SVM-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | CSP+SVM-BP830 | FlickerAttention | FeatureBased/CSP+SVM-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | CSP+SVM-BP830 | HaaglandenSleepStages | FeatureBased/CSP+SVM-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | RiemannianKNN-OAS-BP140 | FlickerAttention | DistanceBased/RiemannianKNN-OAS-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | RiemannianKNN-OAS-BP140 | HaaglandenSleepStages | DistanceBased/RiemannianKNN-OAS-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | RiemannianKNN-OAS-BP830 | FlickerAttention | DistanceBased/RiemannianKNN-OAS-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | RiemannianKNN-OAS-BP830 | HaaglandenSleepStages | DistanceBased/RiemannianKNN-OAS-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | RiemannianMDM-OAS-BP140 | FlickerAttention | DistanceBased/RiemannianMDM-OAS-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | RiemannianMDM-OAS-BP140 | HaaglandenSleepStages | DistanceBased/RiemannianMDM-OAS-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-filtered | RiemannianMDM-OAS-BP830 | FlickerAttention | DistanceBased/RiemannianMDM-OAS-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-filtered | RiemannianMDM-OAS-BP830 | HaaglandenSleepStages | DistanceBased/RiemannianMDM-OAS-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-fm-ft | CBraMod-FT | FlickerAttention | DeepLearning/CBraMod-FT/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-freshprince | FreshPRINCE | HaaglandenSleepStages | FeatureBased/FreshPRINCE/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF | FlickerAttention | DistanceBased/RiemannianKNN-LWF/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF | HaaglandenSleepStages | DistanceBased/RiemannianKNN-LWF/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF | VisualSubjects | DistanceBased/RiemannianKNN-LWF/Predictions/VisualSubjects/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF-BP140 | FlickerAttention | DistanceBased/RiemannianKNN-LWF-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF-BP140 | HaaglandenSleepStages | DistanceBased/RiemannianKNN-LWF-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF-BP830 | FlickerAttention | DistanceBased/RiemannianKNN-LWF-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF-BP830 | HaaglandenSleepStages | DistanceBased/RiemannianKNN-LWF-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianKNN-LWF-BP830 | VisualSubjects | DistanceBased/RiemannianKNN-LWF-BP830/Predictions/VisualSubjects/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF | FlickerAttention | DistanceBased/RiemannianMDM-LWF/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF | HaaglandenSleepStages | DistanceBased/RiemannianMDM-LWF/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF-BP140 | FlickerAttention | DistanceBased/RiemannianMDM-LWF-BP140/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF-BP140 | HaaglandenSleepStages | DistanceBased/RiemannianMDM-LWF-BP140/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF-BP830 | FlickerAttention | DistanceBased/RiemannianMDM-LWF-BP830/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-lwf | RiemannianMDM-LWF-BP830 | HaaglandenSleepStages | DistanceBased/RiemannianMDM-LWF-BP830/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-moabb-erp | ERPCov-MDM-MOABB | FlickerAttention | DistanceBased/ERPCov-MDM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-erp | XdawnCov-MDM-MOABB | FlickerAttention | DistanceBased/XdawnCov-MDM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-erp | XdawnCov-TS-SVM-MOABB | FlickerAttention | FeatureBased/XdawnCov-TS-SVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-erp | xDAWN-LDA-MOABB | FlickerAttention | FeatureBased/xDAWN-LDA-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi | CSP-LDA-MOABB | FlickerAttention | FeatureBased/CSP-LDA-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi | MDM-MOABB | FlickerAttention | DistanceBased/MDM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | AUG-TANG-SVM-MOABB | FlickerAttention | FeatureBased/AUG-TANG-SVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | AUG-TANG-SVM-MOABB | ImaginedCommands | FeatureBased/AUG-TANG-SVM-MOABB/Predictions/ImaginedCommands/testResample0.csv |
| hali | eeg-moabb-mi-more | CSP-SVM-MOABB | FlickerAttention | FeatureBased/CSP-SVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | DLCSP-shLDA-MOABB | FlickerAttention | FeatureBased/DLCSP-shLDA-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | FBCSP-SVM-MOABB | FlickerAttention | FeatureBased/FBCSP-SVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | FgMDM-MOABB | FlickerAttention | DistanceBased/FgMDM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | LogVar-LDA-MOABB | FlickerAttention | FeatureBased/LogVar-LDA-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | LogVar-SVM-MOABB | FlickerAttention | FeatureBased/LogVar-SVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | TSEN-MOABB | FlickerAttention | FeatureBased/TSEN-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-moabb-mi-more | TSSVM-MOABB | FlickerAttention | FeatureBased/TSSVM-MOABB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-deep | Deep4Net-NB | FlickerAttention | DeepLearning/Deep4Net-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-deep | EEGConformer-NB | FlickerAttention | DeepLearning/EEGConformer-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-deep | ShallowFBCSPNet-NB | FlickerAttention | DeepLearning/ShallowFBCSPNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGITNet-NB | FlickerAttention | DeepLearning/EEGITNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGITNet-NB | HaaglandenSleepStages | DeepLearning/EEGITNet-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more | EEGInceptionMI-NB | FlickerAttention | DeepLearning/EEGInceptionMI-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGInceptionMI-NB | HaaglandenSleepStages | DeepLearning/EEGInceptionMI-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more | EEGNeX-NB | FlickerAttention | DeepLearning/EEGNeX-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGNeX-NB | HaaglandenSleepStages | DeepLearning/EEGNeX-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more | EEGSimpleConv-NB | FlickerAttention | DeepLearning/EEGSimpleConv-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGSimpleConv-NB | HaaglandenSleepStages | DeepLearning/EEGSimpleConv-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more | EEGTCNet-NB | FlickerAttention | DeepLearning/EEGTCNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | EEGTCNet-NB | HaaglandenSleepStages | DeepLearning/EEGTCNet-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more | FBCNet-NB | FlickerAttention | DeepLearning/FBCNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | FBMSNet-NB | FlickerAttention | DeepLearning/FBMSNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | IFNet-NB | FlickerAttention | DeepLearning/IFNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | SCCNet-NB | FlickerAttention | DeepLearning/SCCNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | SincShallowNet-NB | FlickerAttention | DeepLearning/SincShallowNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more | TIDNet-NB | FlickerAttention | DeepLearning/TIDNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | BDTCN-NB | FlickerAttention | DeepLearning/BDTCN-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | BDTCN-NB | HaaglandenSleepStages | DeepLearning/BDTCN-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more2 | BrainModule-NB | FlickerAttention | DeepLearning/BrainModule-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | BrainModule-NB | HaaglandenSleepStages | DeepLearning/BrainModule-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more2 | ContraWR-NB | FlickerAttention | DeepLearning/ContraWR-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | SPARCNet-NB | FlickerAttention | DeepLearning/SPARCNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | SPARCNet-NB | HaaglandenSleepStages | DeepLearning/SPARCNet-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-nb-more2 | SyncNet-NB | FlickerAttention | DeepLearning/SyncNet-NB/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-nb-more2 | SyncNet-NB | HaaglandenSleepStages | DeepLearning/SyncNet-NB/Predictions/HaaglandenSleepStages/testResample0.csv |
| hali | eeg-trace | TRACE | FlickerAttention | DistanceBased/TRACE/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-trace-train | TRACE | ArmMovements | DistanceBased/TRACE/Predictions/ArmMovements/testResample0.csv |
| hali | eeg-trace-train | TRACE | FlickerAttention | DistanceBased/TRACE/Predictions/FlickerAttention/testResample0.csv |
| hali | eeg-trace-train | TRACE | ImaginedCommands | DistanceBased/TRACE/Predictions/ImaginedCommands/testResample0.csv |
| iridis6 | eeg-aeon | CSP+LDA | FlickerAttention | FeatureBased/CSP+LDA/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | CSP+SVM | FlickerAttention | FeatureBased/CSP+SVM/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | LogisticRegression | FlickerAttention | Tabular/LogisticRegression/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | QUANT | FlickerAttention | IntervalBased/QUANT/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RDST | FlickerAttention | ShapeletBased/RDST/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RandomForest | FlickerAttention | Tabular/RandomForest/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RiemannianKNN | FlickerAttention | DistanceBased/RiemannianKNN/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RiemannianKNN-OAS | FlickerAttention | DistanceBased/RiemannianKNN-OAS/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RiemannianMDM | FlickerAttention | DistanceBased/RiemannianMDM/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RiemannianMDM-OAS | FlickerAttention | DistanceBased/RiemannianMDM-OAS/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | RotationForest | ArmMovements | Tabular/RotationForest/Predictions/ArmMovements/testResample0.csv |
| iridis6 | eeg-aeon | RotationForest | CodedSymbols | Tabular/RotationForest/Predictions/CodedSymbols/testResample0.csv |
| iridis6 | eeg-aeon | RotationForest | FlickerAttention | Tabular/RotationForest/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | SVM | FlickerAttention | Tabular/SVM/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-aeon | SVM | FlickerSymbols | Tabular/SVM/Predictions/FlickerSymbols/testResample0.csv |
| iridis6 | eeg-aeon | XDAWN | FlickerAttention | FeatureBased/XDAWN/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-core-baseline-gaps-6 | LogisticRegression | HaaglandenSleepStages | Tabular/LogisticRegression/Predictions/HaaglandenSleepStages/testResample0.csv |
| iridis6 | eeg-core-baseline-gaps-6 | RandomForest | HaaglandenSleepStages | Tabular/RandomForest/Predictions/HaaglandenSleepStages/testResample0.csv |
| iridis6 | eeg-core-baseline-gaps-6 | RiemannianKNN-OAS | HaaglandenSleepStages | DistanceBased/RiemannianKNN-OAS/Predictions/HaaglandenSleepStages/testResample0.csv |
| iridis6 | eeg-core-baseline-gaps-6 | RiemannianMDM-OAS | HaaglandenSleepStages | DistanceBased/RiemannianMDM-OAS/Predictions/HaaglandenSleepStages/testResample0.csv |
| iridis6 | eeg-core-baseline-gaps-6 | SVM | HaaglandenSleepStages | Tabular/SVM/Predictions/HaaglandenSleepStages/testResample0.csv |
| iridis6 | eeg-cpu | CSP+LDA | FlickerAttention | FeatureBased/CSP+LDA/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | CSP+SVM | FlickerAttention | FeatureBased/CSP+SVM/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | RiemannianKNN | FlickerAttention | DistanceBased/RiemannianKNN/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | RiemannianKNN-OAS | FlickerAttention | DistanceBased/RiemannianKNN-OAS/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | RiemannianMDM | FlickerAttention | DistanceBased/RiemannianMDM/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | RiemannianMDM-OAS | FlickerAttention | DistanceBased/RiemannianMDM-OAS/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-cpu | XDAWN | FlickerAttention | FeatureBased/XDAWN/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-hc2-components | Arsenal | FlickerAttention | ConvolutionBased/Arsenal/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-hc2-components | DrCIF | FlickerAttention | IntervalBased/DrCIF-500/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-hc2-components | DrCIF-200 | FlickerAttention | IntervalBased/DrCIF/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-hc2-components | STC | FlickerAttention | ShapeletBased/STC-aeon/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-hc2-components | TDE | FlickerAttention | DictionaryBased/TDE/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-mrhydra | MRHydra | FlickerAttention | ConvolutionBased/MRHydra/Predictions/FlickerAttention/testResample0.csv |
| iridis6 | eeg-rotf-ch | RotationForest | ArmMovements | Tabular/RotationForest/Predictions/ArmMovements/testResample0.csv |
| iridis6 | eeg-rotf-ch | RotationForest | CodedSymbols | Tabular/RotationForest/Predictions/CodedSymbols/testResample0.csv |
| iridisx | eeg-aeon-gpu | CNN | FlickerAttention | DeepLearning/CNN/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-aeon-gpu | InceptionTime | FlickerAttention | DeepLearning/IT/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-aeon-gpu | LITETime-MV | FlickerAttention | DeepLearning/LITETime-MV/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-aeon-gpu | LITETime-MV | FlickerSymbols | DeepLearning/LITETime-MV/Predictions/FlickerSymbols/testResample0.csv |
| iridisx | eeg-features-x | Catch22 | FlickerAttention | FeatureBased/Catch22/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-freshprince-x | FreshPRINCE | FlickerAttention | FeatureBased/FreshPRINCE/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | ATCNet-NB | FlickerAttention | DeepLearning/ATCNet-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | AttentionBaseNet-NB | FlickerAttention | DeepLearning/AttentionBaseNet-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | EEGInceptionERP-NB | FlickerAttention | DeepLearning/EEGInceptionERP-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | GCNsNet-NB | FlickerAttention | DeepLearning/GCNsNet-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | MSCFormer-NB | FlickerAttention | DeepLearning/MSCFormer-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | MSVTNet-NB | FlickerAttention | DeepLearning/MSVTNet-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | TCFormer-NB | FlickerAttention | DeepLearning/TCFormer-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | TMSANet-NB | FlickerAttention | DeepLearning/TMSANet-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | ArmMovements | DeepLearning/TSception-NB/Predictions/ArmMovements/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | CodedSymbols | DeepLearning/TSception-NB/Predictions/CodedSymbols/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | FlickerAttention | DeepLearning/TSception-NB/Predictions/FlickerAttention/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | FlickerSymbols | DeepLearning/TSception-NB/Predictions/FlickerSymbols/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | InnerSpeech | DeepLearning/TSception-NB/Predictions/InnerSpeech/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | PronouncedSpeech | DeepLearning/TSception-NB/Predictions/PronouncedSpeech/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | VisualSpeech | DeepLearning/TSception-NB/Predictions/VisualSpeech/testResample0.csv |
| iridisx | eeg-nb-more-x | TSception-NB | VisualSubjects | DeepLearning/TSception-NB/Predictions/VisualSubjects/testResample0.csv |
| iridisx | eeg-rotf-ch-x | RotationForest | ArmMovements | Tabular/RotationForest/Predictions/ArmMovements/testResample0.csv |
| iridisx | eeg-rotf-ch-x | RotationForest | CodedSymbols | Tabular/RotationForest/Predictions/CodedSymbols/testResample0.csv |
