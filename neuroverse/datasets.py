"""The Neuroverse classification archive: dataset lists and metadata.

The archive includes the 30 problems published by Rushbrooke et al. (2026)
and 103 additional local preparations. Use the supplied fixed train/test splits;
some protocols intentionally share subjects and some older identity mappings
remain incomplete. See docs/dataset-provenance.md for dataset-specific evidence.

The lists here are plain lists of dataset names, so they can be passed directly
to the experiment and leaderboard code::

    from neuroverse.datasets import neuroverse_study, by_type

    leaderboard(datasets=by_type("MI"), estimators=["HC2", "MRHydra"])

Published open files are downloaded with ``aeon.datasets.load_classification``;
the newer preparations are loaded from local .ts files. The list is
held here rather than read from ``aeon.datasets.tsc_datasets.eeg2026`` so that
the leaderboard has the metadata beside the names and does not change when aeon
does.
"""

__all__ = [
    "neuroverse",
    "neuroverse_study",
    "neuroverse_core",
    "neuroverse_90",
    "neuroverse_extended",
    "neuroverse_114",
    "neuroverse_104",
    "neuroverse_89",
    "neuroverse_82",
    "neuroverse_77",
    "neuroverse_76",
    "neuroverse_open",
    "neuroverse_paper",
    "excluded_archive",
    "local_only",
    "restricted",
    "DOMAINS",
    "PROBLEM_FAMILIES",
    "BCI_TYPES",
    "CORE_PROBLEM_TYPES",
    "PROBLEM_TYPE_TABS",
    "RECORDING_TYPES",
    "EYES_CONDITIONS",
    "SHARED_COHORTS",
    "SHARED_COHORT_DESCRIPTIONS",
    "STUDY_TAXONOMY",
    "DATASET_SOURCES",
    "DATASET_RECORDING_METADATA",
    "LEGACY_DATASET_NAMES",
    "load_eeg_classification",
    "metadata",
    "by_domain",
    "by_type",
    "metadata_markdown",
    "core_90_markdown",
    "core_90_latex",
]

import os
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import pandas as pd

#: The three application areas the archive covers, as labelled in Table 1.
DOMAINS = {
    "Med": "Medical",
    "BCI": "Brain-computer interface",
    "Psy": "Psychology",
}

#: Top-level problem families for the extended scalp EEG study.
PROBLEM_FAMILIES = {
    "BCI": "Brain-computer interface",
    "Clinical": "Clinical and physiological",
    "Cognitive": "Cognitive and affective",
    "Sleep": "Sleep staging",
}

#: Sub-paradigms within the BCI family.
BCI_TYPES = {
    "MI": "Motor imagery",
    "ME": "Motor execution and movement intention",
    "ERP": "Event-related potentials (P300 / SCP)",
    "VEP": "Visual evoked potentials (SSVEP / c-VEP)",
    "Speech": "Decoded and imagined speech",
}

#: The three symmetric 30-problem pillars of the primary 90-problem benchmark.
CORE_PROBLEM_TYPES = {
    "MI": "Motor Imagery",
    "Clinical": "Clinical",
    "Cognitive": "Cognitive",
}

#: Controlled acquisition-protocol categories across all registered datasets.
RECORDING_TYPES = ("resting", "task", "sleep", "other")

#: Controlled eye-state values for ``recording_type == "resting"`` datasets.
EYES_CONDITIONS = ("open", "closed", "mixed", "unknown")

#: Ordered problem-type tabs used on the interactive leaderboard (Core 30/30/30
#: first, followed by the extended 114-problem scalp EEG tabs).
PROBLEM_TYPE_TABS = {
    "Core90": "Core 90 (30/30/30)",
    "MI": "Motor Imagery",
    "Clinical": "Clinical",
    "Cognitive": "Cognitive",
    "All114": "All Scalp EEG",
    "BCI": "BCI (All)",
    "ME": "Motor Execution",
    "ERP": "ERP / P300",
    "VEP": "VEP / SSVEP",
    "Speech": "Speech BCI",
    "Sleep": "Sleep Staging",
}

_COLUMNS = [
    "dataset",
    "channels",
    "classes",
    "length",
    "subjects",
    "train_size",
    "test_size",
    "frequency",
    "domain",
]

# Original benchmark problems, with documented local corrections to the paper's
# Alzheimers/FingerMovements lengths, FingerMovements sampling rate, and
# ImaginedFeetHands subject count (63 train + 43 test = 106, not 105).
# Subjects is None where unavailable; several problems are MEG rather than EEG.
_TABLE = [
    ("Alzheimers", 19, 3, 15000, 88, 45, 43, 500, "Med"),
    ("Blink", 4, 2, 510, None, 500, 450, 255, "BCI"),
    ("ButtonPress", 32, 2, 1000, 1, 120, 120, 1000, "BCI"),
    ("EpilepticSeizures", 1, 2, 178, None, 80, 11420, 178, "Med"),
    ("EyesOpenShut", 14, 2, 128, None, 56, 42, 128, "BCI"),
    ("FaceDetection", 144, 2, 62, None, 5890, 3524, 250, "Psy"),
    ("FeedbackButton", 61, 2, 450, 57, 1700, 1150, 500, "Psy"),
    ("FeetHands", 64, 2, 640, 105, 2835, 1890, 160, "BCI"),
    ("FibroLiverpool", 64, 2, 15360, 36, 15, 21, 512, "Med"),
    ("FibroUEA", 64, 2, 15000, 41, 17, 23, 500, "Med"),
    ("FingerMovements", 28, 2, 50, None, 316, 100, 100, "BCI"),
    ("HandMovementDirection", 10, 4, 400, None, 160, 74, 400, "BCI"),
    ("ImaginedFeetHands", 64, 2, 640, 106, 2835, 1935, 160, "BCI"),
    ("ImaginedOpenCloseFist", 64, 2, 640, 105, 2835, 1890, 160, "BCI"),
    ("InnerSpeech", 128, 4, 3584, 9, 250, 200, 1024, "BCI"),
    ("LongIntervalTask", 63, 2, 4750, 139, 1660, 1120, 500, "Med"),
    ("ImaginedDominantHandRest", 15, 2, 375, 10, 600, 600, 125, "BCI"),
    ("MatchingPennies", 10, 2, 10000, 7, 700, 700, 5000, "Psy"),
    ("MindReading", 204, 5, 200, None, 727, 653, 200, "BCI"),
    ("MotorImagery", 64, 2, 3000, None, 278, 100, 1000, "BCI"),
    ("OpenCloseFist", 64, 2, 640, 105, 2835, 1890, 160, "BCI"),
    ("DementiaPhotic", 19, 3, 9000, 73, 37, 36, 500, "Med"),
    ("PronouncedSpeech", 128, 4, 3584, 9, 250, 200, 1024, "BCI"),
    ("SelfRegulationSCP1", 6, 2, 896, None, 268, 293, 256, "BCI"),
    ("SelfRegulationSCP2", 7, 2, 1152, None, 200, 180, 256, "BCI"),
    ("ParkinsonsShortInterval", 63, 2, 2750, 139, 1660, 1120, 500, "Med"),
    ("ImaginedSitStand", 17, 4, 1250, 32, 3200, 3200, 250, "BCI"),
    ("Sleep", 1, 5, 178, 82, 2394, 1205, 100, "Psy"),
    ("SongFamiliarity", 32, 2, 3000, 29, 700, 750, 1000, "Psy"),
    ("VisualSpeech", 128, 4, 3584, 9, 250, 200, 1024, "BCI"),
]

#: Legacy dataset identifiers mapped to current Neuroverse names.
LEGACY_DATASET_NAMES: dict[str, str] = {
    "LowCost": "ImaginedDominantHandRest",
    "SitStand": "ImaginedSitStand",
    "SleepDeprivation": "SleepDeprivationRest",
    "FuzzySemantics": "SemanticTargets",
    "ShortIntervalTask": "ParkinsonsShortInterval",
    "PsychosisRestFirst": "PsychosisRestCohort1",
    "PsychosisRestSecond": "PsychosisRestCohort2",
    "AlcoholBandit": "AlcoholUseBandit",
    "CovidSurvivors": "PostCovidRest",
    "PhotoStimulation": "DementiaPhotic",
    "StrokeMotorImagery": "StrokeHandCues",
}

#: Original published benchmark subset, retained for reproducing the paper.
neuroverse_paper = [row[0] for row in _TABLE]

_TABLE += [
    ("ImaginedHandsStroke", 29, 2, 2000, 46, 1400, 440, 500, "BCI"),
    ("RestingEyeState", 16, 2, 5120, 19, 140, 50, 512, "BCI"),
    ("GameTargets", 8, 2, 225, 22, 20400, 6000, 250, "BCI"),
    ("CodedFlickerTargets", 28, 4, 1100, 12, 2160, 720, 500, "BCI"),
    ("ImaginedHandTraining", 22, 2, 2560, 18, 5568, 1588, 512, "BCI"),
    ("ALSAttention", 8, 2, 256, 8, 14400, 19200, 256, "BCI"),
    ("ArmMovements", 61, 7, 1536, 15, 4620, 1680, 512, "BCI"),
    ("CodedSymbols", 8, 20, 16128, 30, 2200, 800, 512, "BCI"),
    ("FlickerAttention", 8, 4, 512, 12, 576, 352, 256, "BCI"),
    ("FlickerSymbols", 64, 40, 1500, 35, 6240, 2160, 250, "BCI"),
    ("FlickerTargets", 8, 12, 1114, 10, 1440, 360, 256, "BCI"),
    ("ImaginedGripForce", 14, 3, 640, 10, 240, 60, 128, "BCI"),
    ("ImaginedHandSides", 3, 2, 1125, 9, 3680, 2840, 250, "BCI"),
    ("ImaginedHandsFeet", 13, 3, 1250, 4, 1365, 435, 250, "BCI"),
    ("SpellerFlashes", 8, 2, 205, 10, 12600, 12600, 256, "BCI"),
    ("WirelessFlicker", 14, 5, 640, 11, 1000, 375, 128, "BCI"),
    ("ImaginedRightHandFeet", 16, 2, 1536, 8, 240, 80, 512, "BCI"),
    ("ImaginedArmMovements", 61, 7, 1536, 15, 4620, 1680, 512, "BCI"),
    ("ChildhoodSeizures", 17, 2, 2000, 22, 34045, 2140, 200, "Med"),
    ("ClinicalSleepStages", 6, 5, 6000, 82, 64889, 8803, 200, "Med"),
    ("PostCovidRest", 19, 2, 400, 172, 25319, 11216, 200, "Med"),
    ("ImaginedCommands", 64, 5, 600, 15, 5250, 750, 200, "BCI"),
    ("ImaginedHandFeetTongue", 22, 4, 800, 9, 3456, 1728, 200, "BCI"),
    ("ImaginedLeftRightHand", 60, 2, 800, 10, 1260, 320, 200, "BCI"),
    ("MatchWords", 156, 2, 1500, None, 360, 360, 1000, "Psy"),
    ("MentalArithmetic", 19, 2, 1000, 36, 1515, 192, 200, "BCI"),
    ("NBackAudioCondition", 16, 12, 600, 23, 11520, 5040, 200, "Psy"),
    ("VideoEmotions", 25, 8, 2000, 123, 15629, 3588, 200, "Psy"),
    ("VisualSubjects", 16, 2, 512, 64, 42189, 18826, 512, "BCI"),
    ("WordRelatedness", 30, 2, 1024, 40, 3600, 1200, 1024, "Psy"),
]

_TABLE += [
    ("ParkinsonsPedalling", 63, 2, 2000, 39, 2123, 842, 500, "Med"),
    ("ParkinsonsRest", 63, 2, 2000, 55, 1216, 420, 500, "Med"),
]

_TABLE += [
    ("ObsessiveCompulsiveSymptoms", 52, 2, 2000, 35, 7754, 2660, 500, "Med"),
]

_TABLE += [("WalkingTargets", 42, 2, 100, 15, 3600, 900, 100, "BCI")]


_TABLE += [
    ('SymbolAttention', 8, 2, 256, 19, 521259, 175180, 256, "BCI"),
    ('ArmCoordination', 64, 2, 1500, 8, 1498, 505, 500, "BCI"),
]

_TABLE += [
    ("ImaginedHandGestures", 17, 4, 3000, 11, 382, 143, 500, "BCI"),
    ("ImaginedArmTasks", 17, 10, 3960, 12, 3240, 1080, 1000, "BCI"),
]

_TABLE += [
    ("ImaginedRightHandFeetRest", 24, 3, 750, 1, 150, 40, 250, "BCI"),
    ("ImaginedLeftRightHandRest", 24, 3, 750, 1, 480, 240, 250, "BCI"),
    ("ImaginedHandFootActions", 11, 8, 500, 60, 2727, 930, 125, "BCI"),
]

_TABLE += [("ImaginedHandsRobot", 32, 2, 1000, 12, 2880, 2880, 250, "BCI")]

_TABLE += [('ImaginedGrasps', 60, 3, 1000, 15, 4500, 2250, 250, 'BCI')]

_TABLE += [('ImaginedHandsEmbodiment', 32, 2, 4997, 26, 798, 240, 500, 'BCI')]

_TABLE += [('ImaginedHandsHaptics', 32, 2, 2495, 20, 3083, 1034, 500, 'BCI')]

_TABLE += [('ImaginedAnkleRest', 28, 2, 1000, 6, 264, 132, 250, 'BCI')]

_TABLE += [('ImaginedHandsFeedback', 16, 2, 1250, 55, 6560, 2240, 250, 'BCI')]

_TABLE += [('ImaginedHandsOnline', 28, 2, 1000, 10, 2123, 1519, 250, 'BCI'), ('ImaginedHandsCrossSession', 28, 2, 1000, 14, 2400, 960, 250, 'BCI'), ('ImaginedHandPupils', 32, 2, 3072, 30, 1150, 400, 512, 'BCI'), ('ImaginedHandsPhysiology', 64, 2, 1536, 52, 7880, 2640, 512, 'BCI'), ('ImaginedHandMusicTempo', 19, 2, 20000, 18, 1698, 643, 1000, 'BCI')]

_TABLE += [('AlzheimersAuditory', 19, 3, 1000, 33, 2020, 1000, 250, 'Med')]

_TABLE += [('ParkinsonsRestIowa', 60, 2, 2000, 149, 4598, 1306, 500, 'Med')]

_TABLE += [('ParkinsonsRestUCSD', 32, 2, 2048, 31, 1126, 380, 512, 'Med')]

_TABLE += [('ImaginedFingers', 60, 5, 3072, 20, 4481, 1500, 512, 'BCI')]

_TABLE += [
    ("MigraineRest", 128, 2, 2048, 33, 1920, 750, 512, "Med"),
    ("ParkinsonsWalking", 53, 2, 1000, 133, 6493, 2100, 250, "Med"),
    ("PsychosisRestCohort1", 61, 2, 4000, 82, 4657, 1601, 1000, "Med"),
    ("PsychosisRestCohort2", 61, 2, 4000, 61, 3472, 1239, 1000, "Med"),
    ("TBIAuditoryOddball", 61, 3, 500, 87, 4848, 1748, 500, "Med"),
]

_TABLE += [
    ("ArithmeticDifficulty", 19, 7, 1500, 18, 819, 315, 250, "Psy"),
    ("CognitiveLoadTasks", 8, 4, 1000, 40, 3600, 1200, 250, "Psy"),
    ("MultitaskWorkload", 61, 3, 500, 15, 9834, 3576, 250, "Psy"),
    ("NBackDifficulty", 19, 4, 375, 18, 5200, 2000, 250, "Psy"),
    ("NaturalisticEmotion", 128, 4, 1000, 9, 780, 405, 250, "Psy"),
    ("SleepDeprivationRest", 61, 2, 2000, 68, 3060, 1020, 500, "Psy"),
    ("SternbergMemory", 69, 3, 500, 23, 1534, 558, 250, "Psy"),
]

_TABLE += [
    ("AffectiveMusic", 19, 4, 4000, 31, 2588, 904, 1000, "Psy"),
    ("AuditoryDeviance", 30, 2, 1024, 40, 11934, 4000, 1024, "Psy"),
    ("BanditGambling", 63, 2, 500, 23, 8146, 2870, 500, "Psy"),
    ("FaceStimuli", 30, 4, 1024, 40, 9600, 3200, 1024, "Psy"),
    ("FlankerConflict", 29, 6, 500, 60, 12148, 4050, 500, "Psy"),
    ("SemanticTargets", 30, 2, 200, 30, 8780, 3191, 200, "Psy"),
    ("InternalAttention", 32, 2, 500, 20, 6071, 2093, 250, "Psy"),
    ("MoralConflict", 32, 4, 512, 31, 2488, 866, 512, "Psy"),
    ("NarrativeReward", 30, 4, 1000, 40, 4319, 1440, 1000, "Psy"),
    ("ProbabilisticFeedback", 59, 4, 500, 25, 2877, 1120, 500, "Psy"),
    ("PythonCodeReading", 32, 4, 334, 61, 7177, 2560, 256, "Psy"),
    ("SentenceViolations", 29, 5, 500, 64, 8640, 2880, 500, "Psy"),
    ("SpatialAttention", 30, 2, 1024, 40, 9607, 3200, 1024, "Psy"),
    ("VerbalWorkingMemory", 19, 6, 1000, 155, 13910, 4676, 500, "Psy"),
    ("VisualSymmetry", 64, 2, 512, 24, 2879, 960, 512, "Psy"),
]

_TABLE += [
    ("AcuteTBIVisualMemory", 63, 2, 2000, 86, 1920, 660, 500, "Med"),
    ("AdultSeizures", 29, 2, 2048, 14, 1572, 591, 512, "Med"),
    ("AlcoholUseBandit", 59, 2, 2000, 53, 1170, 420, 500, "Med"),
    ("ParkinsonsReinforcement", 63, 2, 2000, 56, 1260, 420, 500, "Med"),
    ("PostCovidVigilance", 127, 2, 4000, 97, 1800, 625, 1000, "Med"),
    ("SchizophreniaConflict", 60, 2, 4000, 76, 1680, 600, 1000, "Med"),
    ("SchizophreniaMotion", 61, 2, 3600, 40, 870, 330, 1200, "Med"),
    ("SchizophreniaUltimatum", 128, 2, 3072, 43, 768, 264, 2048, "Med"),
    ("StrokeHandCues", 58, 2, 4000, 18, 520, 200, 1000, "Med"),
    ("ZosterNeuralgiaSleep", 19, 2, 1024, 58, 1290, 450, 256, "Med"),
    ("FamilialAlzheimersRest", 58, 2, 4000, 43, 960, 330, 1000, "Med"),
    ("LearningDifficulties", 32, 2, 1024, 75, 1680, 570, 256, "Med"),
]

_TABLE += [
    ("IllusoryMovement", 16, 2, 1500, 20, 3168, 1080, 500, "Psy"),
    ("StylisedFaceEmotion", 28, 3, 450, 26, 5700, 2100, 500, "Psy"),
]

_TABLE += [
    ("HaaglandenSleepStages", 4, 5, 2560, 151, 2260, 760, 256, "Med"),
]

_TABLE += [
    ("TaskStress", 32, 4, 640, 40, 1800, 600, 128, "Psy"),
]

_TABLE += [
    ("ImaginedArmGraspElbow", 32, 3, 2960, 12, 2160, 720, 1000, "BCI"),
    ("ImaginedLimbActions", 18, 4, 2500, 7, 600, 240, 500, "BCI"),
]

_TABLE += [
    ("AdultADHDAttention", 64, 2, 768, 56, 3780, 1260, 512, "Med"),
    ("DepressionRest", 63, 2, 1000, 121, 2700, 930, 500, "Med"),
]

_TABLE.sort(key=lambda row: row[0])

#: Prepared locally; not registered for aeon's automatic archive downloads.
local_only = [row[0] for row in _TABLE if row[0] not in neuroverse_paper]

#: Datasets that are not fully open access, so are not on Zenodo and cannot be
#: loaded through aeon. Results for them are still reported.
restricted = ["FibroLiverpool", "FibroUEA"]

#: All 133 prepared classification problems used by this repository.
neuroverse = [row[0] for row in _TABLE]

#: The 28 problems anyone can download, the same list as aeon's ``eeg2026``.
neuroverse_open = [name for name in neuroverse_paper if name not in restricted]

#: Problem-type assignment ``(family, bci_type)`` for the 115 selected open-access
#: scalp EEG classification problems. Strict scalp-EEG motor imagery (``MI``) has
#: 30 problems, ``Clinical`` has 30 problems, ``Cognitive`` has 30 problems,
#: the 24 extended BCI tasks sit in ``ME`` (6), ``ERP`` (8), ``VEP`` (6), and
#: ``Speech`` (4), and ``Sleep`` holds HaaglandenSleepStages (1). MEG
#: (FaceDetection, HandMovementDirection, MatchWords, MindReading), ECoG
#: (MotorImagery), restricted-access files (FibroLiverpool, FibroUEA), and the
#: eleven excluded scalp EEG problems (Blink, ButtonPress, ClinicalSleepStages,
#: EpilepticSeizures, EyesOpenShut, FeedbackButton, ImaginedLeftRightHandRest,
#: ImaginedRightHandFeetRest, LongIntervalTask, NBackAudioCondition, Sleep)
#: remain in the 133-item archive registry.
STUDY_TAXONOMY: dict[str, tuple[str, str]] = {
    "ALSAttention": ("BCI", "ERP"),
    "AcuteTBIVisualMemory": ("Clinical", ""),
    "AdultADHDAttention": ("Clinical", ""),
    "AdultSeizures": ("Clinical", ""),
    "AffectiveMusic": ("Cognitive", ""),
    "AlcoholUseBandit": ("Clinical", ""),
    "Alzheimers": ("Clinical", ""),
    "AlzheimersAuditory": ("Clinical", ""),
    "ArithmeticDifficulty": ("Cognitive", ""),
    "ArmCoordination": ("BCI", "ME"),
    "ArmMovements": ("BCI", "ME"),
    "AuditoryDeviance": ("Cognitive", ""),
    "BanditGambling": ("Cognitive", ""),
    "ChildhoodSeizures": ("Clinical", ""),
    "CodedFlickerTargets": ("BCI", "VEP"),
    "CodedSymbols": ("BCI", "VEP"),
    "CognitiveLoadTasks": ("Cognitive", ""),
    "DementiaPhotic": ("Clinical", ""),
    "DepressionRest": ("Clinical", ""),
    "FaceStimuli": ("Cognitive", ""),
    "FamilialAlzheimersRest": ("Clinical", ""),
    "FeetHands": ("BCI", "ME"),
    "FingerMovements": ("BCI", "ME"),
    "FlankerConflict": ("Cognitive", ""),
    "FlickerAttention": ("BCI", "VEP"),
    "FlickerSymbols": ("BCI", "VEP"),
    "FlickerTargets": ("BCI", "VEP"),
    "SemanticTargets": ("Cognitive", ""),
    "GameTargets": ("BCI", "ERP"),
    "HaaglandenSleepStages": ("Sleep", ""),
    "IllusoryMovement": ("Cognitive", ""),
    "ImaginedAnkleRest": ("BCI", "MI"),
    "ImaginedArmGraspElbow": ("BCI", "MI"),
    "ImaginedArmMovements": ("BCI", "MI"),
    "ImaginedArmTasks": ("BCI", "MI"),
    "ImaginedCommands": ("BCI", "Speech"),
    "ImaginedDominantHandRest": ("BCI", "MI"),
    "ImaginedFeetHands": ("BCI", "MI"),
    "ImaginedFingers": ("BCI", "MI"),
    "ImaginedGrasps": ("BCI", "MI"),
    "ImaginedGripForce": ("BCI", "MI"),
    "ImaginedHandFeetTongue": ("BCI", "MI"),
    "ImaginedHandFootActions": ("BCI", "MI"),
    "ImaginedHandGestures": ("BCI", "MI"),
    "ImaginedHandMusicTempo": ("BCI", "MI"),
    "ImaginedHandPupils": ("BCI", "MI"),
    "ImaginedHandSides": ("BCI", "MI"),
    "ImaginedHandTraining": ("BCI", "MI"),
    "ImaginedHandsCrossSession": ("BCI", "MI"),
    "ImaginedHandsEmbodiment": ("BCI", "MI"),
    "ImaginedHandsFeedback": ("BCI", "MI"),
    "ImaginedHandsFeet": ("BCI", "MI"),
    "ImaginedHandsHaptics": ("BCI", "MI"),
    "ImaginedHandsOnline": ("BCI", "MI"),
    "ImaginedHandsPhysiology": ("BCI", "MI"),
    "ImaginedHandsRobot": ("BCI", "MI"),
    "ImaginedHandsStroke": ("BCI", "MI"),
    "ImaginedLeftRightHand": ("BCI", "MI"),
    "ImaginedLimbActions": ("BCI", "MI"),
    "ImaginedOpenCloseFist": ("BCI", "MI"),
    "ImaginedRightHandFeet": ("BCI", "MI"),
    "ImaginedSitStand": ("BCI", "MI"),
    "InnerSpeech": ("BCI", "Speech"),
    "InternalAttention": ("Cognitive", ""),
    "LearningDifficulties": ("Clinical", ""),
    "MatchingPennies": ("BCI", "ME"),
    "MentalArithmetic": ("Cognitive", ""),
    "MigraineRest": ("Clinical", ""),
    "MoralConflict": ("Cognitive", ""),
    "MultitaskWorkload": ("Cognitive", ""),
    "NBackDifficulty": ("Cognitive", ""),
    "NarrativeReward": ("Cognitive", ""),
    "NaturalisticEmotion": ("Cognitive", ""),
    "ObsessiveCompulsiveSymptoms": ("Clinical", ""),
    "OpenCloseFist": ("BCI", "ME"),
    "ParkinsonsPedalling": ("Clinical", ""),
    "ParkinsonsReinforcement": ("Clinical", ""),
    "ParkinsonsRest": ("Clinical", ""),
    "ParkinsonsRestIowa": ("Clinical", ""),
    "ParkinsonsRestUCSD": ("Clinical", ""),
    "ParkinsonsWalking": ("Clinical", ""),
    "PostCovidRest": ("Clinical", ""),
    "PostCovidVigilance": ("Clinical", ""),
    "ProbabilisticFeedback": ("Cognitive", ""),
    "PronouncedSpeech": ("BCI", "Speech"),
    "PsychosisRestCohort1": ("Clinical", ""),
    "PsychosisRestCohort2": ("Clinical", ""),
    "PythonCodeReading": ("Cognitive", ""),
    "RestingEyeState": ("Cognitive", ""),
    "SchizophreniaConflict": ("Clinical", ""),
    "SchizophreniaMotion": ("Clinical", ""),
    "SchizophreniaUltimatum": ("Clinical", ""),
    "SelfRegulationSCP1": ("BCI", "ERP"),
    "SelfRegulationSCP2": ("BCI", "ERP"),
    "SentenceViolations": ("Cognitive", ""),
    "ParkinsonsShortInterval": ("Clinical", ""),
    "SleepDeprivationRest": ("Cognitive", ""),
    "SongFamiliarity": ("Cognitive", ""),
    "SpatialAttention": ("Cognitive", ""),
    "SpellerFlashes": ("BCI", "ERP"),
    "SternbergMemory": ("Cognitive", ""),
    "StrokeHandCues": ("Clinical", ""),
    "StylisedFaceEmotion": ("Cognitive", ""),
    "SymbolAttention": ("BCI", "ERP"),
    "TBIAuditoryOddball": ("Clinical", ""),
    "TaskStress": ("Cognitive", ""),
    "VerbalWorkingMemory": ("Cognitive", ""),
    "VideoEmotions": ("Cognitive", ""),
    "VisualSpeech": ("BCI", "Speech"),
    "VisualSubjects": ("BCI", "ERP"),
    "VisualSymmetry": ("Cognitive", ""),
    "WalkingTargets": ("BCI", "ERP"),
    "WirelessFlicker": ("BCI", "VEP"),
    "WordRelatedness": ("Cognitive", ""),
    "ZosterNeuralgiaSleep": ("Clinical", ""),
}

#: All 115 selected open-access scalp EEG problems (90 Core + 24 Extended BCI + 1 Sleep).
neuroverse_114 = sorted(STUDY_TAXONOMY)
neuroverse_extended = neuroverse_114
neuroverse_104 = neuroverse_114  # backwards-compatible alias
neuroverse_89 = neuroverse_114  # backwards-compatible alias
neuroverse_82 = neuroverse_114  # backwards-compatible alias
neuroverse_77 = neuroverse_114  # backwards-compatible alias
neuroverse_76 = neuroverse_114  # backwards-compatible alias

#: Primary 90-problem symmetric benchmark: 30 MI, 30 Clinical, 30 Cognitive.
neuroverse_90 = sorted(
    name
    for name, (fam, bci) in STUDY_TAXONOMY.items()
    if fam in ("Clinical", "Cognitive") or bci == "MI"
)
neuroverse_core = neuroverse_90
neuroverse_study = neuroverse_90

#: Registered archive problems excluded from the 114-problem scalp EEG archive.
excluded_archive = [name for name in neuroverse if name not in STUDY_TAXONOMY]

#: Upstream recording source ``(label, url)`` for every registered dataset.
DATASET_SOURCES: dict[str, tuple[str, str]] = {
    # Core 90: BCI Motor Imagery (30)
    "ImaginedAnkleRest": ("Zenodo 14672334 (Polo-Hortiguela 2025)", "https://doi.org/10.5281/zenodo.14672334"),
    "ImaginedArmGraspElbow": ("Zenodo 18967205 / Dryad 6qs86 (Tavakolan 2017)", "https://zenodo.org/records/18967205"),
    "ImaginedArmMovements": ("Zenodo 834976 (Ofner 2017)", "https://doi.org/10.5281/zenodo.834976"),
    "ImaginedArmTasks": ("Figshare 5579461 v1 (Zhang 2017)", "https://doi.org/10.6084/m9.figshare.5579461.v1"),
    "ImaginedDominantHandRest": ("OpenNeuro ds003810 (Peterson 2022)", "https://openneuro.org/datasets/ds003810"),
    "ImaginedFeetHands": ("PhysioNet eegmmidb v1.0.0", "https://physionet.org/content/eegmmidb/1.0.0/"),
    "ImaginedFingers": ("OpenNeuro ds008446 v1.0.1 (Damm 2026)", "https://openneuro.org/datasets/ds008446/versions/1.0.1"),
    "ImaginedGrasps": ("OSF pq7vb (BCI Comp 2020 Track 4)", "https://osf.io/pq7vb/"),
    "ImaginedGripForce": ("Figshare 25773342 v1 (Martinez-Peon 2024)", "https://doi.org/10.6084/m9.figshare.25773342.v1"),
    "ImaginedHandFeetTongue": ("BNCI 001-2014 (BCI Comp IV 2a)", "https://bnci-horizon-2020.eu/database/data-sets"),
    "ImaginedHandFootActions": ("Mendeley x8psbz3f6x v2 (MILimbEEG)", "https://doi.org/10.17632/x8psbz3f6x.2"),
    "ImaginedHandGestures": ("Zenodo 12804784 (MOVING 2024)", "https://doi.org/10.5281/zenodo.12804784"),
    "ImaginedHandMusicTempo": ("OpenNeuro ds002720 v1.0.1 (Daly 2020)", "https://openneuro.org/datasets/ds002720/versions/1.0.1"),
    "ImaginedHandPupils": ("Harvard Dataverse DVN/28932 (Rozado 2015)", "https://doi.org/10.7910/DVN/28932"),
    "ImaginedHandSides": ("BNCI 004-2014 (BCI Comp IV 2b)", "https://bnci-horizon-2020.eu/database/data-sets"),
    "ImaginedHandTraining": ("Zenodo 10694880 (Kumar 2024)", "https://doi.org/10.5281/zenodo.10694880"),
    "ImaginedHandsCrossSession": ("Harvard Dataverse DVN/251NOW (Pan 2023)", "https://doi.org/10.7910/DVN/251NOW"),
    "ImaginedHandsEmbodiment": ("Zenodo 8086086 (Vagaja 2023)", "https://doi.org/10.5281/zenodo.8086086"),
    "ImaginedHandsFeedback": ("DataverseNL Z7ZVOD (Leeuwis 2021)", "https://doi.org/10.34894/Z7ZVOD"),
    "ImaginedHandsFeet": ("Zenodo 16534752 (Zhou 2016)", "https://doi.org/10.5281/zenodo.16534752"),
    "ImaginedHandsHaptics": ("Zenodo 7664069 (Batista 2022 NeuRow)", "https://doi.org/10.5281/zenodo.7664069"),
    "ImaginedHandsOnline": ("Harvard Dataverse DVN/GH74ZG (Pan 2025)", "https://doi.org/10.7910/DVN/GH74ZG"),
    "ImaginedHandsPhysiology": ("GigaDB 100295 (Cho 2017)", "https://doi.org/10.5524/100295"),
    "ImaginedHandsRobot": ("Zenodo 5882500 (Farabbi 2020)", "https://doi.org/10.5281/zenodo.5882500"),
    "ImaginedHandsStroke": ("Figshare 21679035 v5 (Liu 2024)", "https://doi.org/10.6084/m9.figshare.21679035.v5"),
    "ImaginedLeftRightHand": ("Harvard Dataverse DVN/27306 (Weibo 2014)", "https://doi.org/10.7910/DVN/27306"),
    "ImaginedLimbActions": ("OpenNeuro ds004022 v1.0.0 (Lee 2022)", "https://openneuro.org/datasets/ds004022/versions/1.0.0"),
    "ImaginedOpenCloseFist": ("PhysioNet eegmmidb v1.0.0", "https://physionet.org/content/eegmmidb/1.0.0/"),
    "ImaginedRightHandFeet": ("Zenodo 806023 (Barachant 2012 AlexMI)", "https://doi.org/10.5281/zenodo.806023"),
    "ImaginedSitStand": ("OpenNeuro ds005342 (Triana-Guzman 2024)", "https://openneuro.org/datasets/ds005342"),
    # Core 90: Clinical and Physiological (30)
    "AcuteTBIVisualMemory": ("OpenNeuro ds003523 v1.1.0 (Cavanagh)", "https://openneuro.org/datasets/ds003523/versions/1.1.0"),
    "AdultADHDAttention": ("Zenodo 21472774 ATTLAPSE (Horakova 2026)", "https://doi.org/10.5281/zenodo.21472774"),
    "AdultSeizures": ("PhysioNet siena-scalp-eeg v1.0.0 (Detti 2020)", "https://physionet.org/content/siena-scalp-eeg/1.0.0/"),
    "AlcoholUseBandit": ("OpenNeuro ds004595 v1.0.0 (Campbell & Cavanagh)", "https://openneuro.org/datasets/ds004595/versions/1.0.0"),
    "Alzheimers": ("OpenNeuro ds004504 (Miltiadous 2023)", "https://openneuro.org/datasets/ds004504"),
    "AlzheimersAuditory": ("OpenNeuro ds005048 v1.0.1 (Lahijanian 2024)", "https://openneuro.org/datasets/ds005048/versions/1.0.1"),
    "ChildhoodSeizures": ("PhysioNet chbmit v1.0.0 (CHB-MIT)", "https://physionet.org/content/chbmit/1.0.0/"),
    "DementiaPhotic": ("OpenNeuro ds006036 v1.0.2 (Ntetska 2025)", "https://openneuro.org/datasets/ds006036/versions/1.0.2"),
    "DepressionRest": ("OpenNeuro ds003478 v1.1.0 (Cavanagh 2019)", "https://openneuro.org/datasets/ds003478/versions/1.1.0"),
    "FamilialAlzheimersRest": ("OpenNeuro ds007427 v1.0.2 (Antioquia PSEN1)", "https://openneuro.org/datasets/ds007427/versions/1.0.2"),
    "HaaglandenSleepStages": ("PhysioNet hmc-sleep-staging v1.1 (Alvarez-Estevez 2021)", "https://physionet.org/content/hmc-sleep-staging/1.1/"),
    "LearningDifficulties": ("OpenNeuro ds006260 v1.0.1 (Corona-Gonzalez)", "https://openneuro.org/datasets/ds006260/versions/1.0.1"),
    "MigraineRest": ("CMU KiltHub 12636731 (Chamanzar 2020)", "https://doi.org/10.1184/R1/12636731"),
    "ObsessiveCompulsiveSymptoms": ("PRED+CT d008 (Gruendler 2009)", "https://predict.cs.unm.edu/downloads.php"),
    "ParkinsonsPedalling": ("PRED+CT d011 (Singh 2020)", "https://predict.cs.unm.edu/downloads.php"),
    "ParkinsonsReinforcement": ("OpenNeuro ds003506 v1.1.0 (Brown 2020)", "https://openneuro.org/datasets/ds003506/versions/1.1.0"),
    "ParkinsonsRest": ("PRED+CT d002 / OpenNeuro ds003490 (Cavanagh 2018)", "https://openneuro.org/datasets/ds003490/versions/1.1.0"),
    "ParkinsonsRestIowa": ("OpenNeuro ds004584 v1.0.0 (Singh Iowa)", "https://openneuro.org/datasets/ds004584/versions/1.0.0"),
    "ParkinsonsRestUCSD": ("OpenNeuro ds002778 v1.0.5 (Rockhill UCSD)", "https://openneuro.org/datasets/ds002778/versions/1.0.5"),
    "ParkinsonsWalking": ("OpenNeuro ds007526 v1.0.2 (Katzir PD-EEG)", "https://openneuro.org/datasets/ds007526/versions/1.0.2"),
    "PostCovidRest": ("OpenNeuro ds007823 / ds008082", "https://openneuro.org/datasets/ds008082"),
    "PostCovidVigilance": ("OpenNeuro ds007605 v1.0.0 (Neumann EPOC)", "https://openneuro.org/datasets/ds007605/versions/1.0.0"),
    "PsychosisRestCohort1": ("OpenNeuro ds003944 v1.0.1 (Phalen FEP 1)", "https://openneuro.org/datasets/ds003944/versions/1.0.1"),
    "PsychosisRestCohort2": ("OpenNeuro ds003947 v1.0.1 (Phalen FEP 2)", "https://openneuro.org/datasets/ds003947/versions/1.0.1"),
    "SchizophreniaConflict": ("PRED+CT d004 (Albrecht 2019)", "https://predict.cs.unm.edu/downloads.php"),
    "SchizophreniaMotion": ("OpenNeuro ds004367 v1.0.2 (Rouy Meta-RDK)", "https://openneuro.org/datasets/ds004367/versions/1.0.2"),
    "SchizophreniaUltimatum": ("OpenNeuro ds004000 v1.0.0 (Padee Fribourg)", "https://openneuro.org/datasets/ds004000/versions/1.0.0"),
    "ParkinsonsShortInterval": ("OpenNeuro ds004579 (Singh 2023, 3 s)", "https://openneuro.org/datasets/ds004579"),
    "StrokeHandCues": ("Zenodo 19599466 (Pardo-Garcia 2026)", "https://doi.org/10.5281/zenodo.19599466"),
    "TBIAuditoryOddball": ("OpenNeuro ds003522 v1.1.0 (Cavanagh & Quinn)", "https://openneuro.org/datasets/ds003522/versions/1.1.0"),
    "ZosterNeuralgiaSleep": ("OpenNeuro ds007181 v1.0.1 (Li ZAN PSG)", "https://openneuro.org/datasets/ds007181/versions/1.0.1"),
    # Core 90: Cognitive and Affective (30)
    "AffectiveMusic": ("OpenNeuro ds002721 v1.0.3 (Daly 2020)", "https://openneuro.org/datasets/ds002721/versions/1.0.3"),
    "ArithmeticDifficulty": ("OpenNeuro ds007262 v1.1.0 (Barras & Booth)", "https://openneuro.org/datasets/ds007262/versions/1.1.0"),
    "AuditoryDeviance": ("ERP CORE MMN / OpenNeuro ds003064 v1.0.0", "https://doi.org/10.18115/D5JW4R"),
    "BanditGambling": ("OpenNeuro ds003458 v1.1.0 (Cavanagh)", "https://openneuro.org/datasets/ds003458/versions/1.1.0"),
    "CognitiveLoadTasks": ("Mendeley pxysmjn3j2 v3 (Nirabi CLATEEG)", "https://doi.org/10.17632/pxysmjn3j2.3"),
    "FaceStimuli": ("ERP CORE N170 / OpenNeuro ds003061 v1.0.0", "https://doi.org/10.18115/D5JW4R"),
    "FlankerConflict": ("OpenNeuro ds005866 v1.0.1 (Holcomb & Emmorey)", "https://openneuro.org/datasets/ds005866/versions/1.0.1"),
    "SemanticTargets": ("OpenNeuro ds005383 v1.0.0 (TMNRED)", "https://openneuro.org/datasets/ds005383/versions/1.0.0"),
    "IllusoryMovement": ("OpenNeuro ds003343 v2.0.1 (Schneider 2021)", "https://openneuro.org/datasets/ds003343/versions/2.0.1"),
    "InternalAttention": ("OpenNeuro ds002691 v1.1.0 (Delorme)", "https://openneuro.org/datasets/ds002691/versions/1.1.0"),
    "MentalArithmetic": ("PhysioNet eegmat v1.0.0 (Zyma 2019)", "https://physionet.org/content/eegmat/1.0.0/"),
    "MoralConflict": ("OpenNeuro ds004860 v1.0.0", "https://openneuro.org/datasets/ds004860/versions/1.0.0"),
    "MultitaskWorkload": ("Zenodo 5055046 (Hinss Neuroergonomics 2021)", "https://doi.org/10.5281/zenodo.5055046"),
    "NBackDifficulty": ("OpenNeuro ds007169 v1.0.5 (Barras & Booth)", "https://openneuro.org/datasets/ds007169/versions/1.0.5"),
    "NarrativeReward": ("OpenNeuro ds007968 v1.0.0 (MacEwan Univ.)", "https://openneuro.org/datasets/ds007968/versions/1.0.0"),
    "NaturalisticEmotion": ("OpenNeuro ds003751 v1.0.6 (Mishra DENS)", "https://openneuro.org/datasets/ds003751/versions/1.0.6"),
    "ProbabilisticFeedback": ("OpenNeuro ds003753 v1.1.0 (Brown 2022)", "https://openneuro.org/datasets/ds003753/versions/1.1.0"),
    "PythonCodeReading": ("OpenNeuro ds004771 v1.0.0 (Kuo & Prat)", "https://openneuro.org/datasets/ds004771/versions/1.0.0"),
    "RestingEyeState": ("Zenodo 2605110 (Rodrigues 2017 Alpha Waves)", "https://doi.org/10.5281/zenodo.2605110"),
    "SentenceViolations": ("OpenNeuro ds008711 v1.0.0 (Holcomb SDSU)", "https://openneuro.org/datasets/ds008711/versions/1.0.0"),
    "SleepDeprivationRest": ("OpenNeuro ds004902 v1.0.8 (Xiang 2024)", "https://openneuro.org/datasets/ds004902/versions/1.0.8"),
    "SongFamiliarity": ("OpenNeuro ds005876 (Girard 2025)", "https://openneuro.org/datasets/ds005876"),
    "SpatialAttention": ("ERP CORE N2pc / OpenNeuro ds003065 v1.0.0", "https://doi.org/10.18115/D5JW4R"),
    "SternbergMemory": ("OpenNeuro ds004117 v1.0.1 (Onton & Makeig)", "https://openneuro.org/datasets/ds004117/versions/1.0.1"),
    "StylisedFaceEmotion": ("OpenNeuro ds004324 v1.0.0 (Barradas Chacon 2023)", "https://openneuro.org/datasets/ds004324/versions/1.0.0"),
    "TaskStress": ("Figshare 14562090 v1 (Ghosh 2022 SAM40)", "https://doi.org/10.6084/m9.figshare.14562090.v1"),
    "VerbalWorkingMemory": ("OpenNeuro ds003655 v1.0.2 (Pavlov & Kotchoubey)", "https://openneuro.org/datasets/ds003655/versions/1.0.2"),
    "VideoEmotions": ("Synapse syn50614194 (FACED)", "https://www.synapse.org/Synapse:syn50614194"),
    "VisualSymmetry": ("OpenNeuro ds004347 v1.0.0 (Makin SPN1)", "https://openneuro.org/datasets/ds004347/versions/1.0.0"),
    "WordRelatedness": ("ERP CORE N400 / OpenNeuro ds003068 v1.0.0", "https://doi.org/10.18115/D5JW4R"),
    # Extended BCI 24 (ME, ERP, VEP, Speech)
    "ALSAttention": ("BNCI 008-2014 (Riccio 2013)", "https://bnci-horizon-2020.eu/database/data-sets"),
    "ArmCoordination": ("Zenodo 10229480 (Kueper 2024)", "https://doi.org/10.5281/zenodo.10229480"),
    "ArmMovements": ("Zenodo 834976 (Ofner 2017)", "https://doi.org/10.5281/zenodo.834976"),
    "CodedFlickerTargets": ("Zenodo 8255618 (Castillos 2023)", "https://doi.org/10.5281/zenodo.8255618"),
    "CodedSymbols": ("Radboud 9txv-z787 v3 (Thielen 2021)", "https://doi.org/10.34973/9txv-z787"),
    "FeetHands": ("PhysioNet eegmmidb v1.0.0", "https://physionet.org/content/eegmmidb/1.0.0/"),
    "FingerMovements": ("BCI Comp II Dataset IV (Blankertz 2002)", "https://www.bbci.de/competition/ii/berlin_desc.html"),
    "FlickerAttention": ("Zenodo 2392979 (Kalunga 2016)", "https://doi.org/10.5281/zenodo.2392979"),
    "FlickerSymbols": ("Zenodo 14865172 / Tsinghua SSVEP (Wang 2016)", "https://doi.org/10.5281/zenodo.14865172"),
    "FlickerTargets": ("PLOS ONE 12JFPM SSVEP (Nakanishi 2015)", "https://doi.org/10.1371/journal.pone.0140703"),
    "GameTargets": ("Zenodo 17225966 (BrainForm 2025)", "https://doi.org/10.5281/zenodo.17225966"),
    "ImaginedCommands": ("OSF pq7vb (BCI Comp 2020 Track 3)", "https://osf.io/pq7vb/"),
    "InnerSpeech": ("OpenNeuro ds003626 v2.1.0 (Nieto 2022)", "https://openneuro.org/datasets/ds003626/versions/2.1.0"),
    "MatchingPennies": ("GIN sappelhoff/eeg-matchingpennies (2018)", "https://gin.g-node.org/sappelhoff/eeg_matchingpennies"),
    "OpenCloseFist": ("PhysioNet eegmmidb v1.0.0", "https://physionet.org/content/eegmmidb/1.0.0/"),
    "PronouncedSpeech": ("OpenNeuro ds003626 v2.1.0 (Nieto 2022)", "https://openneuro.org/datasets/ds003626/versions/2.1.0"),
    "SelfRegulationSCP1": ("BCI Comp II Dataset Ia (Birbaumer 1999)", "https://www.bbci.de/competition/ii/tuebingen_desc_i.html"),
    "SelfRegulationSCP2": ("BCI Comp II Dataset Ib (Birbaumer 1999)", "https://www.bbci.de/competition/ii/tuebingen_desc_ii.html"),
    "SpellerFlashes": ("BNCI 003-2015 (Guger 2009)", "https://bnci-horizon-2020.eu/database/data-sets"),
    "SymbolAttention": ("OpenNeuro ds003190 v1.0.1 (Chailloux 2020)", "https://openneuro.org/datasets/ds003190/versions/1.0.1"),
    "VisualSpeech": ("OpenNeuro ds003626 v2.1.0 (Nieto 2022)", "https://openneuro.org/datasets/ds003626/versions/2.1.0"),
    "VisualSubjects": ("Zenodo 3266223 (Korczowski 2019 BI2014a)", "https://doi.org/10.5281/zenodo.3266223"),
    "WalkingTargets": ("OSF pq7vb (BCI Comp 2020 Track 5)", "https://osf.io/pq7vb/"),
    "WirelessFlicker": ("Figshare 3413851 v3 (MAMEM III)", "https://doi.org/10.6084/m9.figshare.3413851.v3"),
    # Excluded archive entries retained for reproduction (18)
    "Blink": ("GitHub Kelvin9811/EEG-Blink-dataset", "https://github.com/Kelvin9811/EEG-Blink-dataset"),
    "ButtonPress": ("Zenodo 15522930 (Rushbrooke 2026)", "https://zenodo.org/records/15522930"),
    "ClinicalSleepStages": ("ISRUC-Sleep Subgroup I (Khalighi 2016)", "https://sleeptight.isr.uc.pt/"),
    "EpilepticSeizures": ("UCI 388 / Bonn EEG (Andrzejak 2001)", "https://archive.ics.uci.edu/dataset/388/epileptic+seizure+recognition"),
    "EyesOpenShut": ("UCI 264 EEG Eye State (Roesler 2013)", "https://doi.org/10.24432/C57G7J"),
    "FaceDetection": ("Kaggle Decoding the Human Brain (MEG)", "https://www.kaggle.com/c/decoding-the-human-brain/data"),
    "FeedbackButton": ("Zenodo 18957700 (Rushbrooke 2026)", "https://zenodo.org/records/18957700"),
    "FibroLiverpool": ("Univ. of Liverpool FMS cohort (restricted)", ""),
    "FibroUEA": ("UEA FMS/VR cohort (restricted)", ""),
    "HandMovementDirection": ("BCI Comp IV Dataset 3 (MEG)", "https://www.bbci.de/competition/iv/desc_3.pdf"),
    "ImaginedLeftRightHandRest": ("Zenodo 18087806 (NeuroTUM 2025 P2)", "https://doi.org/10.5281/zenodo.18087806"),
    "ImaginedRightHandFeetRest": ("Zenodo 18087806 (NeuroTUM 2025 P1)", "https://doi.org/10.5281/zenodo.18087806"),
    "LongIntervalTask": ("OpenNeuro ds004579 (Singh 2023, 7 s)", "https://openneuro.org/datasets/ds004579"),
    "MatchWords": ("OpenNeuro ds004276 v1.0.0 (MEG)", "https://openneuro.org/datasets/ds004276/versions/1.0.0"),
    "MindReading": ("ICANN/PASCAL2 Mind Reading 2011 (MEG)", "https://research.cs.aalto.fi/pml/info/Klami11meg2.shtml"),
    "MotorImagery": ("BCI Comp III Dataset I (ECoG)", "https://www.bbci.de/competition/iii/desc_I.html"),
    "NBackAudioCondition": ("Tremmel direct deposit (public DOI pending)", "https://github.com/TonyBagnall/Neuroverse/blob/main/docs/nback-location.md"),
    "Sleep": ("PhysioNet sleep-edfx / TF-C SleepEEG", "https://physionet.org/content/sleep-edfx/"),
}

#: Acquisition protocol ``(recording_type, eyes_condition)`` verified from original
#: sidecars, BIDS descriptors, and acquisition publications (never dataset names).
#: ``recording_type`` is one of :data:`RECORDING_TYPES`; ``eyes_condition`` is one of
#: :data:`EYES_CONDITIONS` when ``recording_type == "resting"`` and ``None`` otherwise.
DATASET_RECORDING_METADATA: dict[str, tuple[str, str | None]] = {
    # Resting-state scalp EEG in selected benchmark (13 total: 11 Clinical, 2 Cognitive)
    "Alzheimers": ("resting", "closed"),
    "DepressionRest": ("resting", "mixed"),
    "FamilialAlzheimersRest": ("resting", "closed"),
    "LearningDifficulties": ("resting", "open"),
    "MigraineRest": ("resting", "open"),
    "ParkinsonsRest": ("resting", "mixed"),
    "ParkinsonsRestIowa": ("resting", "open"),
    "ParkinsonsRestUCSD": ("resting", "open"),
    "PostCovidRest": ("resting", "closed"),
    "PsychosisRestCohort1": ("resting", "open"),
    "PsychosisRestCohort2": ("resting", "open"),
    "RestingEyeState": ("resting", "mixed"),
    "SleepDeprivationRest": ("resting", "open"),
    # Sleep / overnight polysomnography in selected benchmark (1 Core Clinical + 1 Extended Sleep)
    "HaaglandenSleepStages": ("sleep", None),
    "ZosterNeuralgiaSleep": ("sleep", None),
    # Continuous clinical seizure monitoring & routine clinical photic activation (3 Clinical)
    "AdultSeizures": ("other", None),
    "ChildhoodSeizures": ("other", None),
    "DementiaPhotic": ("other", None),
    # Selected Clinical active / stimulus paradigms (15 Clinical)
    "AcuteTBIVisualMemory": ("task", None),
    "AdultADHDAttention": ("task", None),
    "AlcoholUseBandit": ("task", None),
    "AlzheimersAuditory": ("task", None),
    "ObsessiveCompulsiveSymptoms": ("task", None),
    "ParkinsonsPedalling": ("task", None),
    "ParkinsonsReinforcement": ("task", None),
    "ParkinsonsShortInterval": ("task", None),
    "ParkinsonsWalking": ("task", None),
    "PostCovidVigilance": ("task", None),
    "SchizophreniaConflict": ("task", None),
    "SchizophreniaMotion": ("task", None),
    "SchizophreniaUltimatum": ("task", None),
    "StrokeHandCues": ("task", None),
    "TBIAuditoryOddball": ("task", None),
    # Selected Cognitive & Affective active / stimulus paradigms (28 Cognitive)
    "AffectiveMusic": ("task", None),
    "ArithmeticDifficulty": ("task", None),
    "AuditoryDeviance": ("task", None),
    "BanditGambling": ("task", None),
    "CognitiveLoadTasks": ("task", None),
    "FaceStimuli": ("task", None),
    "FlankerConflict": ("task", None),
    "IllusoryMovement": ("task", None),
    "InternalAttention": ("task", None),
    "MentalArithmetic": ("task", None),
    "MoralConflict": ("task", None),
    "MultitaskWorkload": ("task", None),
    "NBackDifficulty": ("task", None),
    "NarrativeReward": ("task", None),
    "NaturalisticEmotion": ("task", None),
    "ProbabilisticFeedback": ("task", None),
    "PythonCodeReading": ("task", None),
    "SemanticTargets": ("task", None),
    "SentenceViolations": ("task", None),
    "SongFamiliarity": ("task", None),
    "SpatialAttention": ("task", None),
    "SternbergMemory": ("task", None),
    "StylisedFaceEmotion": ("task", None),
    "TaskStress": ("task", None),
    "VerbalWorkingMemory": ("task", None),
    "VideoEmotions": ("task", None),
    "VisualSymmetry": ("task", None),
    "WordRelatedness": ("task", None),
    # Selected BCI Motor Imagery paradigms (30 MI)
    "ImaginedAnkleRest": ("task", None),
    "ImaginedArmGraspElbow": ("task", None),
    "ImaginedArmMovements": ("task", None),
    "ImaginedArmTasks": ("task", None),
    "ImaginedDominantHandRest": ("task", None),
    "ImaginedFeetHands": ("task", None),
    "ImaginedFingers": ("task", None),
    "ImaginedGrasps": ("task", None),
    "ImaginedGripForce": ("task", None),
    "ImaginedHandFeetTongue": ("task", None),
    "ImaginedHandFootActions": ("task", None),
    "ImaginedHandGestures": ("task", None),
    "ImaginedHandMusicTempo": ("task", None),
    "ImaginedHandPupils": ("task", None),
    "ImaginedHandSides": ("task", None),
    "ImaginedHandTraining": ("task", None),
    "ImaginedHandsCrossSession": ("task", None),
    "ImaginedHandsEmbodiment": ("task", None),
    "ImaginedHandsFeedback": ("task", None),
    "ImaginedHandsFeet": ("task", None),
    "ImaginedHandsHaptics": ("task", None),
    "ImaginedHandsOnline": ("task", None),
    "ImaginedHandsPhysiology": ("task", None),
    "ImaginedHandsRobot": ("task", None),
    "ImaginedHandsStroke": ("task", None),
    "ImaginedLeftRightHand": ("task", None),
    "ImaginedLimbActions": ("task", None),
    "ImaginedOpenCloseFist": ("task", None),
    "ImaginedRightHandFeet": ("task", None),
    "ImaginedSitStand": ("task", None),
    # Extended BCI paradigms (24: ME, ERP, VEP, Speech)
    "ALSAttention": ("task", None),
    "ArmCoordination": ("task", None),
    "ArmMovements": ("task", None),
    "CodedFlickerTargets": ("task", None),
    "CodedSymbols": ("task", None),
    "FeetHands": ("task", None),
    "FingerMovements": ("task", None),
    "FlickerAttention": ("task", None),
    "FlickerSymbols": ("task", None),
    "FlickerTargets": ("task", None),
    "GameTargets": ("task", None),
    "ImaginedCommands": ("task", None),
    "InnerSpeech": ("task", None),
    "MatchingPennies": ("task", None),
    "OpenCloseFist": ("task", None),
    "PronouncedSpeech": ("task", None),
    "SelfRegulationSCP1": ("task", None),
    "SelfRegulationSCP2": ("task", None),
    "SpellerFlashes": ("task", None),
    "SymbolAttention": ("task", None),
    "VisualSpeech": ("task", None),
    "VisualSubjects": ("task", None),
    "WalkingTargets": ("task", None),
    "WirelessFlicker": ("task", None),
    # Excluded archive entries retained for reproduction (18)
    "Blink": ("task", None),
    "ButtonPress": ("task", None),
    "ClinicalSleepStages": ("sleep", None),
    "EpilepticSeizures": ("other", None),
    "EyesOpenShut": ("resting", "mixed"),
    "FaceDetection": ("task", None),
    "FeedbackButton": ("task", None),
    "FibroLiverpool": ("resting", "open"),
    "FibroUEA": ("resting", "unknown"),
    "HandMovementDirection": ("task", None),
    "ImaginedLeftRightHandRest": ("task", None),
    "ImaginedRightHandFeetRest": ("task", None),
    "LongIntervalTask": ("task", None),
    "MatchWords": ("task", None),
    "MindReading": ("task", None),
    "MotorImagery": ("task", None),
    "NBackAudioCondition": ("task", None),
    "Sleep": ("sleep", None),
}

#: Known shared or overlapping participant cohorts across archive problems.
#: Each mapped value is a stable cohort identifier; datasets not listed here
#: have no documented participant overlap with another registered problem.
SHARED_COHORTS: dict[str, str] = {
    # University of Iowa PD/control cohort (Singh et al.): interval timing (ds004579) vs eyes-open rest (ds004584)
    "ParkinsonsShortInterval": "iowa_parkinsons",
    "ParkinsonsRestIowa": "iowa_parkinsons",
    "LongIntervalTask": "iowa_parkinsons",
    # AHEPA University Hospital Thessaloniki AD/FTD/control cohort: eyes-closed rest (ds004504) vs 10 Hz photic stimulation (ds006036)
    "Alzheimers": "ahepa_dementia",
    "DementiaPhotic": "ahepa_dementia",
    # UNM Center for Brain Recovery and Repair baseline ses-01 mTBI/control cohort: visual working memory (ds003523) vs auditory oddball (ds003522)
    "AcuteTBIVisualMemory": "unm_tbi_cbrr",
    "TBIAuditoryOddball": "unm_tbi_cbrr",
    # UNM Cavanagh PD/control cohort: mixed eyes-closed/open rest (ds003490) vs probabilistic reinforcement learning (ds003506)
    "ParkinsonsRest": "unm_parkinsons",
    "ParkinsonsReinforcement": "unm_parkinsons",
    # University of Hull Barras & Booth 20-participant mobile EEG cohort: mental arithmetic (ds007262) vs visual n-back (ds007169)
    "ArithmeticDifficulty": "hull_cognitive_workload",
    "NBackDifficulty": "hull_cognitive_workload",
    # UC Davis / SDSU ERP CORE 40-participant cohort (Kappenman et al. 2021): four distinct ERP paradigms
    "WordRelatedness": "erp_core",
    "FaceStimuli": "erp_core",
    "AuditoryDeviance": "erp_core",
    "SpatialAttention": "erp_core",
    # PhysioNet eegmmidb / OpenNeuro ds004362 105-participant motor movement/imagery runs (2 Core MI + 2 Extended ME)
    "ImaginedFeetHands": "eegmmidb",
    "ImaginedOpenCloseFist": "eegmmidb",
    "FeetHands": "eegmmidb",
    "OpenCloseFist": "eegmmidb",
    # Ofner et al. 2017 (Zenodo 834976 / BNCI 001-2017) 15-participant upper-limb study (1 Core MI + 1 Extended ME)
    "ImaginedArmMovements": "ofner2017_upper_limb",
    "ArmMovements": "ofner2017_upper_limb",
    # Nieto et al. 2022 (OpenNeuro ds003626) 9-participant speech/visual-imagery conditions (Extended Speech)
    "InnerSpeech": "nieto2022_inner_speech",
    "PronouncedSpeech": "nieto2022_inner_speech",
    "VisualSpeech": "nieto2022_inner_speech",
}

#: Human-readable provenance notes for each entry in :data:`SHARED_COHORTS`.
SHARED_COHORT_DESCRIPTIONS: dict[str, str] = {
    "iowa_parkinsons": (
        "Same underlying University of Iowa PD/control cohort (Singh et al.): "
        "distinct 3 s interval-timing task (ds004579, 139 subjects; archived "
        "LongIntervalTask is the 7 s condition) and eyes-open resting-state "
        "recordings (ds004584, 149 subjects)."
    ),
    "ahepa_dementia": (
        "Overlapping AHEPA University Hospital dementia cohort (Miltiadous et al. "
        "2023; Ntetska et al. 2025): distinct eyes-closed resting-state (ds004504, "
        "88 subjects) and eyes-open 10 Hz photic-stimulation recordings (ds006036, "
        "73 of the 88 subjects; published in eeg2026 as PhotoStimulation)."
    ),
    "unm_tbi_cbrr": (
        "Overlapping UNM Center for Brain Recovery and Repair baseline ses-01 "
        "participants (65 shared URSI/Original_IDs across 86 visual working-memory "
        "participants in ds003523 and 87 auditory-oddball participants in ds003522): "
        "distinct experimental tasks."
    ),
    "unm_parkinsons": (
        "Overlapping UNM PD/control cohort (55 shared Original_IDs): distinct "
        "mixed eyes-closed/open resting recordings (PRED+CT d002 / ds003490) and "
        "probabilistic reinforcement-learning task recordings (ds003506)."
    ),
    "hull_cognitive_workload": (
        "Same University of Hull 20-participant mobile EEG cohort (Barras & Booth; "
        "17 shared QC-passed participants): distinct graded mental-arithmetic "
        "(ds007262) and visual n-back (ds007169) task recordings."
    ),
    "erp_core": (
        "Same 40-participant ERP CORE cohort (Kappenman et al. 2021, 001..030 TRAIN / "
        "031..040 TEST): four distinct experimental paradigms (N400 WordRelatedness, "
        "N170 FaceStimuli, MMN AuditoryDeviance, N2pc SpatialAttention)."
    ),
    "eegmmidb": (
        "Same PhysioNet eegmmidb / ds004362 collection (106 participants in "
        "ImaginedFeetHands; 105 in ImaginedOpenCloseFist, FeetHands, and OpenCloseFist): "
        "distinct imagined and executed experimental runs."
    ),
    "ofner2017_upper_limb": (
        "Same 15-participant upper-limb cohort (Ofner et al. 2017, Zenodo 834976): "
        "distinct motor-imagery (ImaginedArmMovements) and motor-execution "
        "(ArmMovements) session recordings."
    ),
    "nieto2022_inner_speech": (
        "Same 9-participant OpenNeuro ds003626 study (Nieto et al. 2022): distinct "
        "inner-speech, overt-speech, and visual-imagery experimental conditions."
    ),
}


def load_eeg_classification(name: str, location: str | Path = ""):
    """Load the fixed EEG classification splits, rebuilding missing files when possible.

    Parameters
    ----------
    name : str
        Problem name, e.g. "ArithmeticDifficulty".
    location : str or Path, default=""
        Archive root containing a subdirectory per problem, or a directory holding
        the .ts files directly. An empty location uses NEUROVERSE_DATA_PATH, or
        D:/Data/EEG on Windows when present, or ~/.cache/neuroverse.

    Returns
    -------
    trainx, trainy, testx, testy
        The two fixed partitions, in aeon's .ts representation. Equal-length
        signals have shape (cases, channels, time points).

    Raises
    ------
    FileNotFoundError
        A split is missing and the problem has no source converter.
    """
    from neuroverse.loading import available_problems, load_problem

    if not name or name in {".", ".."} or any(char in name for char in "/\\:"):
        raise ValueError(f"Invalid problem name: {name!r}")
    default_archive = Path("D:/Data/EEG")
    if not (os.name == "nt" and default_archive.is_dir()):
        default_archive = Path.home() / ".cache" / "neuroverse"
    root = Path(location or os.environ.get("NEUROVERSE_DATA_PATH") or default_archive).expanduser()
    canonical = LEGACY_DATASET_NAMES.get(name, name)

    # Accept the aeon archive layout and a directory already holding the splits.
    candidates = [
        (folder, stem)
        for stem in dict.fromkeys((canonical, name))
        for folder in (root / stem, root)
    ]
    target = None
    for folder, stem in candidates:
        train = folder / f"{stem}_TRAIN.ts"
        test = folder / f"{stem}_TEST.ts"
        if train.is_file() and test.is_file():
            break
        if target is None and (train.is_file() or test.is_file()):
            target = (folder, stem)
    else:
        folder, stem = target or (root if root.name == canonical else root / canonical, canonical)
        train = folder / f"{stem}_TRAIN.ts"
        test = folder / f"{stem}_TEST.ts"
        if canonical not in available_problems():
            missing = ", ".join(str(path) for path in (train, test) if not path.is_file())
            raise FileNotFoundError(f"Missing {missing}. There is no source converter for {canonical!r}.")

        problem = load_problem(canonical, cache_dir=root / ".sources")
        root.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=root) as staging:
            rebuilt = problem.save(staging)
            folder.mkdir(parents=True, exist_ok=True)
            for path in rebuilt.iterdir():
                destination = folder / (stem + path.name[len(canonical) :])
                if not destination.exists():
                    try:
                        path.rename(destination)
                    except FileExistsError:
                        if not destination.is_file():
                            raise

    if folder.name == stem:
        return _load_aeon_splits(stem, folder.parent)

    # aeon expects <extract_path>/<name>/<name>_TRAIN.ts and the matching TEST file.
    # Adapt a flat directory without moving or rewriting its existing files.
    with TemporaryDirectory() as temporary:
        aeon_root = Path(temporary)
        aeon_folder = aeon_root / stem
        aeon_folder.mkdir()
        for path in (train, test):
            destination = aeon_folder / path.name
            try:
                os.link(path, destination)
            except OSError:
                copyfile(path, destination)
        return _load_aeon_splits(stem, aeon_root)


def _load_aeon_splits(name: str, root: Path):
    from aeon.datasets import load_classification

    trainx, trainy = load_classification(
        name, split="train", extract_path=root, load_equal_length=False, load_no_missing=False
    )
    testx, testy = load_classification(
        name, split="test", extract_path=root, load_equal_length=False, load_no_missing=False
    )
    return trainx, trainy, testx, testy


def metadata() -> pd.DataFrame:
    """Return the archive metadata, one row per dataset.

    Returns
    -------
    pd.DataFrame
        Indexed by dataset name, with the columns of Table 1, availability
        flags, the study taxonomy (``family``, ``bci_type``,
        ``problem_type``, ``study_core_90``, ``study_selected``), acquisition
        protocol (``recording_type``, ``eyes_condition``), shared-cohort
        membership (``shared_cohort``), and upstream recording provenance
        (``source_label``, ``source_url``).
    """
    frame = pd.DataFrame(_TABLE, columns=_COLUMNS).set_index("dataset")
    frame["subjects"] = frame["subjects"].astype("Int64")
    frequency = frame["frequency"].astype("Float64")
    frame["frequency"] = frequency.astype("Int64") if (frequency.dropna() % 1 == 0).all() else frequency
    frame["open"] = frame.index.isin(neuroverse_open)
    frame["published_benchmark"] = frame.index.isin(neuroverse_paper)
    frame["availability"] = [
        "local" if n in local_only else "restricted" if n in restricted else "aeon/Zenodo"
        for n in frame.index
    ]
    frame["study_core_90"] = frame.index.isin(neuroverse_90)
    frame["study_selected"] = frame.index.isin(STUDY_TAXONOMY)
    frame["study_76"] = frame["study_selected"]
    frame["family"] = [STUDY_TAXONOMY.get(n, ("", ""))[0] for n in frame.index]
    frame["bci_type"] = [STUDY_TAXONOMY.get(n, ("", ""))[1] for n in frame.index]
    frame["problem_type"] = [
        bci if bci else (fam if fam else "Excluded")
        for fam, bci in (STUDY_TAXONOMY.get(n, ("", "")) for n in frame.index)
    ]
    frame["recording_type"] = [
        DATASET_RECORDING_METADATA.get(n, ("other", None))[0] for n in frame.index
    ]
    frame["eyes_condition"] = [
        DATASET_RECORDING_METADATA.get(n, ("other", None))[1] for n in frame.index
    ]
    frame["shared_cohort"] = [SHARED_COHORTS.get(n) for n in frame.index]
    frame["source_label"] = [DATASET_SOURCES.get(n, ("", ""))[0] for n in frame.index]
    frame["source_url"] = [DATASET_SOURCES.get(n, ("", ""))[1] for n in frame.index]
    return frame


def by_domain(domain: str, open_only: bool = False) -> list[str]:
    """Return the datasets from one application area.

    Parameters
    ----------
    domain : str
        One of the keys of :data:`DOMAINS`: ``"Med"``, ``"BCI"`` or ``"Psy"``.
    open_only : bool, default=False
        Select only datasets registered for automatic aeon/Zenodo downloads.

    Returns
    -------
    list of str
        Dataset names, in archive order.
    """
    if domain not in DOMAINS:
        raise ValueError(f"domain must be one of {', '.join(DOMAINS)}, not {domain!r}")
    return [
        row[0]
        for row in _TABLE
        if row[-1] == domain and (not open_only or row[0] in neuroverse_open)
    ]


def by_type(problem_type: str = "Core90") -> list[str]:
    """Return scalp EEG benchmark datasets by problem type or benchmark tier.

    Parameters
    ----------
    problem_type : str, default="Core90"
        One of ``"Core90"`` (primary 90-problem ``30 MI + 30 Clinical + 30 Cognitive``
        benchmark; aliases ``"Core"`` and ``"core90"``), ``"All114"`` or ``"All"``
        (all 114 scalp EEG problems), a top-level family (``"BCI"``,
        ``"Clinical"``, ``"Cognitive"``), or a BCI sub-type (``"MI"``, ``"ME"``,
        ``"ERP"``, ``"VEP"``, ``"Speech"``).

    Returns
    -------
    list of str
        Dataset names in alphabetical order.
    """
    if problem_type in {"Core90", "Core", "core90", "90"}:
        return list(neuroverse_90)
    if problem_type in {"All114", "All", "all114", "114"}:
        return list(neuroverse_114)
    if problem_type in PROBLEM_FAMILIES:
        return [
            name for name in neuroverse_114 if STUDY_TAXONOMY[name][0] == problem_type
        ]
    if problem_type in BCI_TYPES:
        return [
            name for name in neuroverse_114 if STUDY_TAXONOMY[name][1] == problem_type
        ]
    valid = ", ".join(PROBLEM_TYPE_TABS)
    raise ValueError(f"problem_type must be one of {valid}, not {problem_type!r}")


def _format_duration_s(length: int, frequency: float) -> str:
    dur = float(length) / float(frequency)
    return f"{dur:.1f}" if abs(dur - round(dur, 1)) < 1e-3 else f"{dur:.2f}"


def _markdown_source_cell(source_label: str, source_url: str, relative_docs: bool = True) -> str:
    if not source_label:
        return "&mdash;"
    if not source_url:
        return source_label
    url = source_url
    if relative_docs and url.endswith("/docs/nback-location.md"):
        url = "nback-location.md"
    return f"[{source_label}]({url})"


def _tex_escape(text: str) -> str:
    return (
        text.replace("\\", "\\textbackslash{}")
        .replace("&", "\\&")
        .replace("%", "\\%")
        .replace("#", "\\#")
        .replace("_", "\\_")
    )


def _format_recording_protocol(rec_type: str, eyes_cond: object) -> str:
    if rec_type == "resting" and pd.notna(eyes_cond) and str(eyes_cond):
        return f"resting ({eyes_cond})"
    return str(rec_type)


def metadata_markdown() -> str:
    """Return the archive metadata as a Markdown table, for the documentation."""
    header = [
        "Dataset", "Domain", "Study type", "Recording", "Channels", "Length", "Classes",
        "Subjects", "Train", "Test", "Hz", "Availability", "Source",
    ]
    rows = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for name, row in metadata().iterrows():
        study_type = "&mdash;" if row["problem_type"] == "Excluded" else row["problem_type"]
        rec_str = _format_recording_protocol(str(row["recording_type"]), row["eyes_condition"])
        cells = [
            name,
            row["domain"],
            study_type,
            rec_str,
            str(row["channels"]),
            str(row["length"]),
            str(row["classes"]),
            "&mdash;" if pd.isna(row["subjects"]) else str(row["subjects"]),
            str(row["train_size"]),
            str(row["test_size"]),
            "&mdash;" if pd.isna(row["frequency"]) else f'{row["frequency"]:g}',
            row["availability"],
            _markdown_source_cell(str(row["source_label"]), str(row["source_url"]), relative_docs=True),
        ]
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def core_90_markdown() -> str:
    """Return the Core 90 (30/30/30) summary and full dataset reference page as Markdown."""
    frame = metadata()
    sections = [
        ("MI", "BCI: motor imagery", "1. BCI: Motor Imagery (`30` problems)"),
        ("Clinical", "Clinical and physiological", f"2. Clinical and Physiological (`{len(by_type('Clinical'))}` problems)"),
        ("Cognitive", "Cognitive and affective", "3. Cognitive and Affective (`30` problems)"),
    ]

    lines = [
        "# Core 90 (`30 / 30 / 30`) Benchmark Datasets and Upstream Sources",
        "",
        "Primary symmetric open-access scalp EEG benchmark (`neuroverse_90` / `neuroverse_study` in [`neuroverse/datasets.py`](../neuroverse/datasets.py), listed in [`eeg.txt`](../eeg.txt)), comprising **30 Motor Imagery**, **30 Clinical and Physiological**, and **30 Cognitive and Affective** classification problems (`90` total).",
        "",
        f"For the full {len(neuroverse)}-problem archive table (including the 25 extended scalp EEG tasks in [`eeg_114.txt`](../eeg_114.txt): 24 BCI plus `HaaglandenSleepStages` in Sleep) see [Datasets](datasets.md) and [Dataset provenance](dataset-provenance.md). For interactive per-problem baseline, median, and ceiling scores see the [Problem Explorer](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html).",
        "",
        "## Task-Family Summary",
        "",
        "| Task family | Problems | Channels | Duration (s) | Classes | Subjects | Train cases |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    for key, label, _ in sections:
        sub = frame.loc[by_type(key)]
        durs = sub["length"].astype(float) / sub["frequency"].astype(float)
        lines.append(
            f"| {label} | {len(sub)} "
            f"| {int(sub['channels'].min())}&ndash;{int(sub['channels'].max())} "
            f"| {durs.min():.1f}&ndash;{durs.max():.1f} "
            f"| {int(sub['classes'].min())}&ndash;{int(sub['classes'].max())} "
            f"| {int(sub['subjects'].min())}&ndash;{int(sub['subjects'].max())} "
            f"| {int(sub['train_size'].min()):,}&ndash;{int(sub['train_size'].max()):,} |"
        )

    core_df = frame.loc[neuroverse_90]
    core_durs = core_df["length"].astype(float) / core_df["frequency"].astype(float)
    lines.extend(
        [
            f"| **Total** | **{len(core_df)}** "
            f"| **{int(core_df['channels'].min())}&ndash;{int(core_df['channels'].max())}** "
            f"| **{core_durs.min():.1f}&ndash;{core_durs.max():.1f}** "
            f"| **{int(core_df['classes'].min())}&ndash;{int(core_df['classes'].max())}** "
            f"| **{int(core_df['subjects'].min())}&ndash;{int(core_df['subjects'].max())}** "
            f"| **{int(core_df['train_size'].min()):,}&ndash;{int(core_df['train_size'].max()):,}** |",
            "",
        ]
    )

    for key, _, heading in sections:
        sub = frame.loc[by_type(key)]
        lines.extend(
            [
                f"## {heading}",
                "",
                "| # | Neuroverse Dataset | Recording | Ch | Length | Hz | Dur. (s) | Classes | Subjects | Train | Test | Upstream Source |",
                "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
            ]
        )
        for idx, (name, row) in enumerate(sub.iterrows(), start=1):
            dur_str = _format_duration_s(int(row["length"]), float(row["frequency"]))
            rec_str = _format_recording_protocol(str(row["recording_type"]), row["eyes_condition"])
            src_md = _markdown_source_cell(str(row["source_label"]), str(row["source_url"]), relative_docs=True)
            lines.append(
                f"| {idx} | `{name}` | {rec_str} | {int(row['channels'])} | {int(row['length']):,} "
                f"| {row['frequency']:g} | {dur_str} | {int(row['classes'])} "
                f"| {int(row['subjects'])} | {int(row['train_size']):,} | {int(row['test_size']):,} | {src_md} |"
            )
        lines.append("")

    lines.extend(
        [
            "## Known Shared Participant Cohorts",
            "",
            "Problems below share or overlap in participant cohorts while using distinct EEG acquisition protocols or experimental tasks (see [`SHARED_COHORTS`](../neuroverse/datasets.py) and [Dataset provenance](dataset-provenance.md#known-shared-participant-cohorts)):",
            "",
            "| Cohort key | Core problems | Extended / archived problems | Relationship |",
            "|---|---|---|---|",
        ]
    )
    for cohort_key, desc in SHARED_COHORT_DESCRIPTIONS.items():
        members = [n for n, ck in SHARED_COHORTS.items() if ck == cohort_key]
        core_members = [f"`{n}`" for n in members if n in neuroverse_90]
        other_members = [f"`{n}`" for n in members if n not in neuroverse_90]
        if not core_members:
            continue
        lines.append(
            f"| `{cohort_key}` | {', '.join(core_members)} "
            f"| {', '.join(other_members) if other_members else '&mdash;'} | {desc} |"
        )
    lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def core_90_latex() -> str:
    """Return LaTeX tables (task-family summary and 90-problem longtable) for the Core 90 benchmark."""
    frame = metadata()
    sections = [
        ("MI", "BCI: motor imagery", "MI"),
        ("Clinical", "Clinical and physiological", "Clinical"),
        ("Cognitive", "Cognitive and affective", "Cognitive"),
    ]
    ext_sections = [
        ("ME", "BCI: motor execution and intention"),
        ("ERP", "BCI: event-related potentials"),
        ("VEP", "BCI: visual evoked potentials"),
        ("Speech", "BCI: speech"),
        ("Sleep", "Physiological: sleep staging"),
    ]

    def summary_row_tex(names: list[str], label: str, include_subjects: bool = True) -> str:
        sub = frame.loc[names]
        durs = sub["length"].astype(float) / sub["frequency"].astype(float)
        ch_rng = f"{int(sub['channels'].min())}--{int(sub['channels'].max())}"
        dur_rng = f"{durs.min():.1f}--{durs.max():.1f}"
        cls_rng = f"{int(sub['classes'].min())}--{int(sub['classes'].max())}"
        trn_rng = f"{int(sub['train_size'].min()):,}--{int(sub['train_size'].max()):,}"
        if include_subjects:
            subj_vals = sub["subjects"].dropna()
            subj_rng = f"{int(subj_vals.min())}--{int(subj_vals.max())}"
            return f"{label} & {len(sub)} & {ch_rng} & {dur_rng} & {cls_rng} & {subj_rng} & {trn_rng} \\\\"
        return f"{label} & {len(sub)} & {ch_rng} & {dur_rng} & {cls_rng} & {trn_rng} \\\\"

    lines = [
        "% Neuroverse Core 90 (30/30/30) Benchmark Tables",
        "% Required packages in preamble: \\usepackage{booktabs,longtable,hyperref}",
        "",
        "% -------------------------------------------------------------------------",
        "% Table 1: Task-family summary for the primary 30/30/30 Core 90 benchmark",
        "% -------------------------------------------------------------------------",
        "\\begin{table}[!htbp]",
        "\\caption{The EEG problems by task family in the primary 30/30/30 Core benchmark: number of problems and the range of channels, case duration (seconds), classes, subjects and training cases. Behaviour and activity, and individual differences, have no problems in the primary benchmark.}",
        "\\label{tab:problems}",
        "\\centering",
        "\\small",
        "\\begin{tabular}{lrrrrrr}",
        "\\toprule",
        "Task family & Problems & Channels & Duration (s) & Classes & Subjects & Train cases \\\\",
        "\\midrule",
        *(summary_row_tex(by_type(key), label, include_subjects=True) for key, label, _ in sections),
        "\\midrule",
        summary_row_tex(neuroverse_90, "Total", include_subjects=True),
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
        "% -------------------------------------------------------------------------",
        "% Optional Table 1b: Two-tier summary (Core 90 + Extended 25 = 115)",
        "% -------------------------------------------------------------------------",
        "\\begin{table}[!htbp]",
        "\\caption{The open-access scalp EEG problems across the primary 90-problem Core benchmark and the 25 extended scalp EEG problems (24 BCI plus Sleep): number of problems and the range of channels, case duration (seconds), classes and training cases.}",
        "\\label{tab:problems_extended}",
        "\\centering",
        "\\small",
        "\\begin{tabular}{lrrrrr}",
        "\\toprule",
        "Task family & Problems & Channels & Duration (s) & Classes & Train cases \\\\",
        "\\midrule",
        *(summary_row_tex(by_type(key), label, include_subjects=False) for key, label, _ in sections),
        "\\midrule",
        summary_row_tex(neuroverse_90, "Core benchmark subtotal", include_subjects=False),
        "\\midrule",
        *(summary_row_tex(by_type(key), label, include_subjects=False) for key, label in ext_sections),
        "\\midrule",
        summary_row_tex(neuroverse_114, "Extended archive total", include_subjects=False),
        "\\bottomrule",
        "\\end{tabular}",
        "\\end{table}",
        "",
        "% -------------------------------------------------------------------------",
        "% Table 2: Full 90-problem Core benchmark table with upstream source links",
        "% -------------------------------------------------------------------------",
        "{\\scriptsize",
        "\\setlength{\\tabcolsep}{3pt}",
        "\\begin{longtable}{llrrrrrrrp{4.4cm}}",
        "\\caption{The selected scalp EEG classification problems of the target 30/30/30 Core benchmark, grouped by task family, showing the Neuroverse dataset name, dimensions, participant count, train/test split sizes and upstream recording source.} \\label{tab:core90} \\\\",
        "\\toprule",
        "Dataset & Family & Ch & Length & Hz & Dur.\\ (s) & Cls & Subj & Train / Test & Upstream source \\\\",
        "\\midrule",
        "\\endfirsthead",
        "\\toprule",
        "Dataset & Family & Ch & Length & Hz & Dur.\\ (s) & Cls & Subj & Train / Test & Upstream source \\\\",
        "\\midrule",
        "\\endhead",
        "\\midrule",
        "\\multicolumn{10}{r}{\\emph{Continued on next page}} \\\\",
        "\\bottomrule",
        "\\endfoot",
        "\\bottomrule",
        "\\endlastfoot",
    ]

    for group_idx, (key, _, short_fam) in enumerate(sections):
        if group_idx > 0:
            lines.append("\\midrule")
        sub = frame.loc[by_type(key)]
        for name, row in sub.iterrows():
            dur_str = _format_duration_s(int(row["length"]), float(row["frequency"]))
            label_tex = _tex_escape(str(row["source_label"]))
            url = str(row["source_url"])
            src_tex = f"\\href{{{url}}}{{{label_tex}}}" if url else label_tex
            lines.append(
                f"{_tex_escape(str(name))} & {short_fam} & {int(row['channels'])} "
                f"& {int(row['length']):,} & {row['frequency']:g} & {dur_str} "
                f"& {int(row['classes'])} & {int(row['subjects'])} "
                f"& {int(row['train_size']):,} / {int(row['test_size']):,} & {src_tex} \\\\"
            )

    lines.extend(
        [
            "\\end{longtable}",
            "}",
            "",
        ]
    )
    return "\n".join(lines)


# Backwards-compatible aliases for scripts written before the Neuroverse rename.
eegbench = neuroverse
eegbench_76 = neuroverse_study
eegbench_open = neuroverse_open
eegbench_paper = neuroverse_paper
