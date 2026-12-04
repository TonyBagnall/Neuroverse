"""Tests for the archive lists and metadata."""

import pytest

from neuroverse.datasets import (
    DOMAINS,
    by_domain,
    local_only,
    metadata,
    neuroverse,
    neuroverse_open,
    neuroverse_paper,
    restricted,
)
from neuroverse.estimators import ESTIMATORS, FAMILIES, PAPER_ESTIMATORS


def test_archive_lists():
    """All 133 problems, with published and local subsets explicitly identified."""
    n_total = 133
    n_paper = 30
    n_local = n_total - n_paper
    n_open = 28
    assert len(neuroverse) == len(set(neuroverse)) == n_total
    assert neuroverse == sorted(neuroverse)
    assert len(neuroverse_paper) == n_paper and len(local_only) == n_local
    assert set(neuroverse_paper).isdisjoint(local_only)
    assert len(neuroverse_open) == n_open
    assert set(neuroverse) - set(neuroverse_open) == set(restricted) | set(local_only)
    assert {
        'AcuteTBIVisualMemory',
        'AdultADHDAttention',
        'AdultSeizures',
        'AffectiveMusic',
        'AlcoholUseBandit',
        'AuditoryDeviance',
        'BanditGambling',
        'DepressionRest',
        'FaceStimuli',
        'FamilialAlzheimersRest',
        'FlankerConflict',
        'SemanticTargets',
        'HaaglandenSleepStages',
        'IllusoryMovement',
        'InternalAttention',
        'LearningDifficulties',
        'MoralConflict',
        'NarrativeReward',
        'ParkinsonsReinforcement',
        'PostCovidVigilance',
        'ProbabilisticFeedback',
        'PythonCodeReading',
        'SchizophreniaConflict',
        'SchizophreniaMotion',
        'SchizophreniaUltimatum',
        'SentenceViolations',
        'SpatialAttention',
        'StrokeHandCues',
        'StylisedFaceEmotion',
        'TaskStress',
        'VerbalWorkingMemory',
        'VisualSymmetry',
        'ZosterNeuralgiaSleep',
        'ArithmeticDifficulty',
        'CognitiveLoadTasks',
        'MultitaskWorkload',
        'NBackDifficulty',
        'NaturalisticEmotion',
        'SleepDeprivationRest',
        'SternbergMemory',
        'ImaginedArmGraspElbow',
        'ImaginedFingers',
        'ImaginedLimbActions',
        'DementiaPhotic',
        'PostCovidRest',
        'MigraineRest',
        'ParkinsonsWalking',
        'PsychosisRestCohort1',
        'PsychosisRestCohort2',
        'TBIAuditoryOddball',
        'ImaginedHandFeetTongue',
        'ClinicalSleepStages',
        'VideoEmotions',
        'ImaginedLeftRightHand',
        'ImaginedRightHandFeet',
    } <= set(neuroverse)
    assert not {'BCIIV2a', 'ISRUCSleep', 'FACED', 'Weibo2014', 'AlexMI', 'CovidSurvivors', 'AlcoholBandit', 'ShortIntervalTask', 'PhotoStimulation', 'StrokeMotorImagery'} & set(neuroverse)


def test_domains_partition_the_archive():
    """Every dataset is in exactly one domain."""
    split = [name for domain in DOMAINS for name in by_domain(domain)]
    assert sorted(split) == sorted(neuroverse)
    assert "FibroUEA" in by_domain("Med")
    assert "FibroUEA" not in by_domain("Med", open_only=True)
    with pytest.raises(ValueError):
        by_domain("Sleep")


def test_metadata():
    """The table describes the current local versions, including corrections."""
    frame = metadata()
    cols = ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]
    expected_group_b = {
        "AffectiveMusic": [31, 19, 4, 4000, 2588, 904, 1000],
        "AuditoryDeviance": [40, 30, 2, 1024, 11934, 4000, 1024],
        "BanditGambling": [23, 63, 2, 500, 8146, 2870, 500],
        "FaceStimuli": [40, 30, 4, 1024, 9600, 3200, 1024],
        "FlankerConflict": [60, 29, 6, 500, 12148, 4050, 500],
        "SemanticTargets": [30, 30, 2, 200, 8780, 3191, 200],
        "IllusoryMovement": [20, 16, 2, 1500, 3168, 1080, 500],
        "InternalAttention": [20, 32, 2, 500, 6071, 2093, 250],
        "MoralConflict": [31, 32, 4, 512, 2488, 866, 512],
        "NarrativeReward": [40, 30, 4, 1000, 4319, 1440, 1000],
        "ProbabilisticFeedback": [25, 59, 4, 500, 2877, 1120, 500],
        "PythonCodeReading": [61, 32, 4, 334, 7177, 2560, 256],
        "SentenceViolations": [64, 29, 5, 500, 8640, 2880, 500],
        "SpatialAttention": [40, 30, 2, 1024, 9607, 3200, 1024],
        "StylisedFaceEmotion": [26, 28, 3, 450, 5700, 2100, 500],
        "TaskStress": [40, 32, 4, 640, 1800, 600, 128],
        "VerbalWorkingMemory": [155, 19, 6, 1000, 13910, 4676, 500],
        "VisualSymmetry": [24, 64, 2, 512, 2879, 960, 512],
    }
    for name, expected in expected_group_b.items():
        assert frame.loc[name, cols].tolist() == expected
    expected_clinical_to_30 = {
        "AcuteTBIVisualMemory": [86, 63, 2, 2000, 1920, 660, 500],
        "AdultADHDAttention": [56, 64, 2, 768, 3780, 1260, 512],
        "AdultSeizures": [14, 29, 2, 2048, 1572, 591, 512],
        "AlcoholUseBandit": [53, 59, 2, 2000, 1170, 420, 500],
        "DepressionRest": [121, 63, 2, 1000, 2700, 930, 500],
        "FamilialAlzheimersRest": [43, 58, 2, 4000, 960, 330, 1000],
        "HaaglandenSleepStages": [151, 4, 5, 2560, 2260, 760, 256],
        "LearningDifficulties": [75, 32, 2, 1024, 1680, 570, 256],
        "ParkinsonsReinforcement": [56, 63, 2, 2000, 1260, 420, 500],
        "PostCovidVigilance": [97, 127, 2, 4000, 1800, 625, 1000],
        "SchizophreniaConflict": [76, 60, 2, 4000, 1680, 600, 1000],
        "SchizophreniaMotion": [40, 61, 2, 3600, 870, 330, 1200],
        "SchizophreniaUltimatum": [43, 128, 2, 3072, 768, 264, 2048],
        "StrokeHandCues": [18, 58, 2, 4000, 520, 200, 1000],
        "ZosterNeuralgiaSleep": [58, 19, 2, 1024, 1290, 450, 256],
    }
    for name, expected in expected_clinical_to_30.items():
        assert frame.loc[name, cols].tolist() == expected
    assert frame.loc["ArithmeticDifficulty", cols].tolist() == [18, 19, 7, 1500, 819, 315, 250]
    assert frame.loc["CognitiveLoadTasks", cols].tolist() == [40, 8, 4, 1000, 3600, 1200, 250]
    assert frame.loc["MultitaskWorkload", cols].tolist() == [15, 61, 3, 500, 9834, 3576, 250]
    assert frame.loc["NBackDifficulty", cols].tolist() == [18, 19, 4, 375, 5200, 2000, 250]
    assert frame.loc["NaturalisticEmotion", cols].tolist() == [9, 128, 4, 1000, 780, 405, 250]
    assert frame.loc["SleepDeprivationRest", cols].tolist() == [68, 61, 2, 2000, 3060, 1020, 500]
    assert frame.loc["SternbergMemory", cols].tolist() == [23, 69, 3, 500, 1534, 558, 250]
    assert frame.loc["MigraineRest", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [33, 128, 2, 2048, 1920, 750, 512]
    assert frame.loc["ParkinsonsWalking", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [133, 53, 2, 1000, 6493, 2100, 250]
    assert frame.loc["PsychosisRestCohort1", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [82, 61, 2, 4000, 4657, 1601, 1000]
    assert frame.loc["PsychosisRestCohort2", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [61, 61, 2, 4000, 3472, 1239, 1000]
    assert frame.loc["TBIAuditoryOddball", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [87, 61, 3, 500, 4848, 1748, 500]
    assert frame.loc["ImaginedFingers", ["subjects", "channels", "classes", "length", "train_size", "test_size", "frequency"]].tolist() == [20, 60, 5, 3072, 4481, 1500, 512]
    assert frame.loc["ImaginedArmGraspElbow", cols].tolist() == [12, 32, 3, 2960, 2160, 720, 1000]
    assert frame.loc["ImaginedLimbActions", cols].tolist() == [7, 18, 4, 2500, 600, 240, 500]
    assert frame.loc["PostCovidRest", cols].tolist() == [172, 19, 2, 400, 25319, 11216, 200]
    assert frame.loc["ImaginedRightHandFeetRest", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [1,24,150,40,250]
    assert frame.loc["ImaginedLeftRightHandRest", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [1,24,480,240,250]
    assert frame.loc["ImaginedHandFootActions", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [60,11,2727,930,125]
    assert frame.loc["ImaginedHandGestures", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [11,17,382,143,500]
    assert frame.loc["ImaginedArmTasks", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [12,17,3240,1080,1000]
    assert frame.loc['SymbolAttention', ["subjects","channels","train_size","test_size","frequency"]].tolist() == [19,8,521259,175180,256]
    assert frame.loc['ArmCoordination', ["subjects","channels","train_size","test_size","frequency"]].tolist() == [8,64,1498,505,500]
    assert frame.loc["WalkingTargets", ["subjects","channels","train_size","test_size","frequency"]].tolist() == [15,42,3600,900,100]
    assert frame.loc['ObsessiveCompulsiveSymptoms', ['subjects','channels','train_size','test_size','frequency']].tolist() == [35,52,7754,2660,500]
    assert frame.loc['ParkinsonsPedalling', ['subjects','channels','train_size','test_size','frequency']].tolist() == [39,63,2123,842,500]
    assert frame.loc['ParkinsonsRest', ['subjects','channels','train_size','test_size','frequency']].tolist() == [55,63,1216,420,500]
    assert frame.loc['ImaginedHandsStroke', 'channels'] == 29
    assert frame.loc['ImaginedHandsStroke', 'classes'] == 2
    assert frame.loc['ImaginedHandsStroke', 'subjects'] == 46
    assert frame.loc['ImaginedHandsStroke', 'train_size'] == 1400
    assert frame.loc['ImaginedHandsStroke', 'test_size'] == 440
    assert frame.loc['ImaginedHandsStroke', 'frequency'] == 500
    assert frame.loc['RestingEyeState', 'channels'] == 16
    assert frame.loc['RestingEyeState', 'classes'] == 2
    assert frame.loc['RestingEyeState', 'subjects'] == 19
    assert frame.loc['RestingEyeState', 'train_size'] == 140
    assert frame.loc['RestingEyeState', 'test_size'] == 50
    assert frame.loc['GameTargets', 'channels'] == 8
    assert frame.loc['GameTargets', 'classes'] == 2
    assert frame.loc['GameTargets', 'subjects'] == 22
    assert frame.loc['GameTargets', 'train_size'] == 20400
    assert frame.loc['GameTargets', 'test_size'] == 6000
    assert frame.loc['CodedFlickerTargets', 'channels'] == 28
    assert frame.loc['CodedFlickerTargets', 'classes'] == 4
    assert frame.loc['CodedFlickerTargets', 'subjects'] == 12
    assert frame.loc['CodedFlickerTargets', 'train_size'] == 2160
    assert frame.loc['CodedFlickerTargets', 'test_size'] == 720
    assert frame.loc['ImaginedHandTraining', 'channels'] == 22
    assert frame.loc['ImaginedHandTraining', 'classes'] == 2
    assert frame.loc['ImaginedHandTraining', 'subjects'] == 18
    assert frame.loc['ImaginedHandTraining', 'train_size'] == 5568
    assert frame.loc['ImaginedHandTraining', 'test_size'] == 1588
    assert list(frame.index) == neuroverse
    assert frame.loc["Alzheimers", "length"] == 15000
    assert frame.loc['FingerMovements', 'length'] == 50
    assert frame.loc['FingerMovements', 'frequency'] == 100
    assert frame.loc["ImaginedSitStand", "classes"] == 4
    assert frame.loc["ImaginedDominantHandRest", "channels"] == 15
    assert frame["open"].sum() == 28
    assert frame.loc['VideoEmotions', 'classes'] == 8
    assert frame.loc['VideoEmotions', 'channels'] == 25
    assert frame.loc['MatchWords', 'channels'] == 156
    assert frame.loc['FlickerSymbols', 'channels'] == 64
    assert frame.loc['FlickerSymbols', 'classes'] == 40
    assert frame.loc['FlickerSymbols', 'train_size'] == 6240
    assert frame.loc['FlickerSymbols', 'test_size'] == 2160
    assert frame.loc['FlickerTargets', 'classes'] == 12
    assert frame.loc['ImaginedGripForce', 'channels'] == 14
    assert frame.loc['ImaginedGripForce', 'classes'] == 3
    assert frame.loc['ImaginedGripForce', 'subjects'] == 10
    assert frame.loc['ImaginedGripForce', 'train_size'] == 240
    assert frame.loc['ImaginedGripForce', 'test_size'] == 60
    assert frame.loc['ImaginedHandSides', 'channels'] == 3
    assert frame.loc['ImaginedHandsFeet', 'channels'] == 13
    assert frame.loc['ImaginedHandsFeet', 'train_size'] == 1365
    assert frame.loc['SpellerFlashes', 'train_size'] == 12600
    assert frame.loc['ALSAttention', 'test_size'] == 19200
    assert frame.loc['WirelessFlicker', 'classes'] == 5
    assert frame.loc['WirelessFlicker', 'channels'] == 14
    assert frame.loc['WirelessFlicker', 'length'] == 640
    assert frame.loc['ClinicalSleepStages', 'train_size'] == 64889
    assert frame.loc['ImaginedLeftRightHand', 'channels'] == 60
    assert frame.loc['ImaginedLeftRightHand', 'availability'] == 'local'
    assert frame.loc['NBackAudioCondition', 'classes'] == 12
    assert frame.loc['NBackAudioCondition', 'subjects'] == 23
    assert frame.loc['NBackAudioCondition', 'train_size'] == 11520
    assert frame.loc['NBackAudioCondition', 'test_size'] == 5040
    assert frame.loc['NBackAudioCondition', 'availability'] == 'local'
    assert frame.loc['NBackAudioCondition', 'frequency'] == 200
    assert frame.loc['VisualSubjects', 'classes'] == 2
    assert frame.loc['VisualSubjects', 'channels'] == 16
    assert frame.loc['VisualSubjects', 'subjects'] == 64
    assert frame.loc['VisualSubjects', 'length'] == 512
    assert frame.loc['VisualSubjects', 'train_size'] == 42189
    assert frame.loc['VisualSubjects', 'test_size'] == 18826
    assert frame.loc['VisualSubjects', 'availability'] == 'local'
    assert frame.loc['FlickerAttention', 'classes'] == 4
    assert frame.loc['FlickerAttention', 'subjects'] == 12
    assert frame.loc['FlickerAttention', 'train_size'] == 576
    assert frame.loc['FlickerAttention', 'test_size'] == 352
    assert frame.loc['WordRelatedness', 'channels'] == 30
    assert frame.loc['WordRelatedness', 'subjects'] == 40
    assert frame.loc['WordRelatedness', 'train_size'] == 3600
    assert frame.loc['WordRelatedness', 'test_size'] == 1200
    assert frame.loc['WordRelatedness', 'frequency'] == 1024
    assert frame.loc['CodedSymbols', 'classes'] == 20
    assert frame.loc['CodedSymbols', 'channels'] == 8
    assert frame.loc['CodedSymbols', 'subjects'] == 30
    assert frame.loc['CodedSymbols', 'length'] == 16128
    assert frame.loc['CodedSymbols', 'train_size'] == 2200
    assert frame.loc['CodedSymbols', 'test_size'] == 800
    assert frame.loc['CodedSymbols', 'frequency'] == 512
    for name in ['ArmMovements', 'ImaginedArmMovements']:
        assert frame.loc[name, 'classes'] == 7
        assert frame.loc[name, 'channels'] == 61
        assert frame.loc[name, 'length'] == 1536
        assert frame.loc[name, 'subjects'] == 15
        assert frame.loc[name, 'train_size'] == 4620
        assert frame.loc[name, 'test_size'] == 1680
        assert frame.loc[name, 'frequency'] == 512


def test_estimators():
    """Every estimator has a known family, and the paper's eight are listed."""
    assert {family for family, _, _ in ESTIMATORS.values()} <= set(FAMILIES)
    assert set(PAPER_ESTIMATORS) <= set(ESTIMATORS)


def test_fractional_sampling_frequency_is_preserved(monkeypatch):
    """Native rates such as 62.5 Hz must not be rounded to integer Hz."""
    import neuroverse.datasets as datasets
    monkeypatch.setattr(datasets, '_TABLE', datasets._TABLE + [('FractionalRateExample', 2, 2, 32, 2, 4, 2, 62.5, 'Psy')])
    assert datasets.metadata().loc['FractionalRateExample', 'frequency'] == 62.5
    markdown = datasets.metadata_markdown()
    assert '| 62.5 |' in markdown
    assert '| 500.0 |' not in markdown


def test_study_taxonomy_partitions_selected_problems():
    """Core 90 (30/30/30) is the primary study split and 114 partitions all scalp EEG."""
    from neuroverse.datasets import (
        BCI_TYPES,
        CORE_PROBLEM_TYPES,
        PROBLEM_FAMILIES,
        by_type,
        excluded_archive,
        neuroverse_76,
        neuroverse_77,
        neuroverse_82,
        neuroverse_89,
        neuroverse_90,
        neuroverse_104,
        neuroverse_114,
        neuroverse_core,
        neuroverse_extended,
        neuroverse_study,
    )

    n_per_core_arm = 30
    n_core = len(CORE_PROBLEM_TYPES) * n_per_core_arm  # Symmetric 30 / 30 / 30 = 90
    n_extended = 115  # 90 Core + 24 Extended BCI + 1 Extended Sleep
    expected_me = [
        "ArmCoordination",
        "ArmMovements",
        "FeetHands",
        "FingerMovements",
        "MatchingPennies",
        "OpenCloseFist",
    ]

    assert "LongIntervalTask" in neuroverse
    assert "LongIntervalTask" in excluded_archive
    assert "LongIntervalTask" not in neuroverse_study
    assert len(neuroverse_study) == n_core
    assert neuroverse_study == neuroverse_90 == neuroverse_core
    assert by_type() == by_type("Core90") == by_type("Core") == neuroverse_study
    for arm in CORE_PROBLEM_TYPES:
        assert len(by_type(arm)) == n_per_core_arm
    assert sorted(name for arm in CORE_PROBLEM_TYPES for name in by_type(arm)) == neuroverse_90

    assert len(neuroverse_114) == n_extended
    assert (
        neuroverse_114
        == neuroverse_extended
        == neuroverse_104
        == neuroverse_89
        == neuroverse_82
        == neuroverse_77
        == neuroverse_76
    )
    assert by_type("All114") == by_type("All") == neuroverse_114
    assert set(neuroverse_90) < set(neuroverse_114)
    assert {
        "AffectiveMusic",
        "AuditoryDeviance",
        "BanditGambling",
        "FaceStimuli",
        "FlankerConflict",
        "SemanticTargets",
        "IllusoryMovement",
        "InternalAttention",
        "MoralConflict",
        "NarrativeReward",
        "ProbabilisticFeedback",
        "PythonCodeReading",
        "SentenceViolations",
        "SpatialAttention",
        "StylisedFaceEmotion",
        "TaskStress",
        "VerbalWorkingMemory",
        "VisualSymmetry",
        "ArithmeticDifficulty",
        "CognitiveLoadTasks",
        "MultitaskWorkload",
        "NBackDifficulty",
        "NaturalisticEmotion",
        "SleepDeprivationRest",
        "SternbergMemory",
    } <= set(by_type("Cognitive"))
    replaced_cognitive = {"EyesOpenShut", "FeedbackButton"}
    assert replaced_cognitive <= set(neuroverse_paper)
    assert replaced_cognitive <= set(excluded_archive)
    assert replaced_cognitive.isdisjoint(neuroverse_114)
    assert "NBackAudioCondition" in excluded_archive
    assert "NBackAudioCondition" not in neuroverse_114
    assert {
        "AcuteTBIVisualMemory",
        "AdultADHDAttention",
        "AdultSeizures",
        "AlcoholUseBandit",
        "DepressionRest",
        "FamilialAlzheimersRest",
        "LearningDifficulties",
        "MigraineRest",
        "ParkinsonsReinforcement",
        "ParkinsonsWalking",
        "ParkinsonsShortInterval",
        "PostCovidRest",
        "PostCovidVigilance",
        "PsychosisRestCohort1",
        "PsychosisRestCohort2",
        "SchizophreniaConflict",
        "SchizophreniaMotion",
        "SchizophreniaUltimatum",
        "StrokeHandCues",
        "TBIAuditoryOddball",
        "ZosterNeuralgiaSleep",
    } <= set(by_type("Clinical"))
    assert by_type("Sleep") == ["HaaglandenSleepStages"]
    assert "HaaglandenSleepStages" not in neuroverse_90
    assert "HaaglandenSleepStages" in neuroverse_114
    assert "ClinicalSleepStages" in excluded_archive
    assert "ClinicalSleepStages" not in neuroverse_114
    assert set(restricted).isdisjoint(neuroverse_114)
    assert set(restricted) <= set(excluded_archive)
    assert {"ImaginedArmGraspElbow", "ImaginedFingers", "ImaginedLimbActions"} <= set(by_type("MI"))
    replaced_single_subject_mi = {"ImaginedLeftRightHandRest", "ImaginedRightHandFeetRest"}
    assert replaced_single_subject_mi <= set(excluded_archive)
    assert replaced_single_subject_mi.isdisjoint(neuroverse_114)
    assert by_type("ME") == expected_me
    assert set(by_type("MI")).isdisjoint(by_type("ME"))
    assert set(neuroverse_114).isdisjoint(excluded_archive)
    assert sorted(neuroverse_114 + excluded_archive) == neuroverse

    family_parts = [by_type(fam) for fam in PROBLEM_FAMILIES]
    for idx, left in enumerate(family_parts):
        for right in family_parts[idx + 1 :]:
            assert set(left).isdisjoint(right)
    assert sorted(name for part in family_parts for name in part) == neuroverse_114

    bci_parts = [by_type(sub) for sub in BCI_TYPES]
    for idx, left in enumerate(bci_parts):
        for right in bci_parts[idx + 1 :]:
            assert set(left).isdisjoint(right)
    assert sorted(name for part in bci_parts for name in part) == by_type("BCI")

    frame = metadata()
    assert set(frame.index[frame["problem_type"] == "Excluded"]) == set(excluded_archive)
    assert set(frame.index[frame["study_core_90"]]) == set(neuroverse_90)
    with pytest.raises(ValueError, match="problem_type"):
        by_type("UnknownType")


def test_dataset_sources_and_core_90_exports():
    """Every archive dataset has source metadata, and Core 90 Markdown/LaTeX exports cover all 90 problems."""
    from neuroverse.datasets import (
        DATASET_SOURCES,
        core_90_latex,
        core_90_markdown,
        neuroverse_90,
        neuroverse_114,
    )

    assert set(DATASET_SOURCES) == set(neuroverse)
    frame = metadata()
    core_rows = frame.loc[neuroverse_90]
    assert core_rows["subjects"].notna().all()
    assert (core_rows["subjects"] >= 4).all()
    assert (core_rows["source_label"].str.len() > 0).all()
    assert (core_rows["source_url"].str.startswith("https://")).all()
    ext_rows = frame.loc[neuroverse_114]
    assert (ext_rows["source_label"].str.len() > 0).all()
    assert (ext_rows["source_url"].str.startswith("https://")).all()

    md_out = core_90_markdown()
    tex_out = core_90_latex()
    assert "\u2014" not in md_out
    assert "\u2014" not in tex_out
    assert "\\label{tab:problems}" in tex_out
    assert "\\label{tab:core90}" in tex_out
    for ds_name in neuroverse_90:
        assert f"`{ds_name}`" in md_out
        assert f"\n{ds_name} & " in tex_out


def test_bakeoff_estimators_metadata_contract():
    """The 118 configurations partition into 85 distinct canonical classifiers (16 headline) and 33 variants."""
    from neuroverse.estimators import (
        BAKEOFF_ESTIMATORS,
        CANONICAL_ESTIMATORS,
        HEADLINE_ESTIMATORS,
        PARADIGMS,
        TSML_FAMILIES,
        VARIANT_ESTIMATORS,
        estimator_info,
        estimator_table,
        resolve_estimator_name,
    )

    n_headline = 16
    n_canonical = 85
    n_variants = 33
    n_bakeoff = n_canonical + n_variants

    active_table = estimator_table(active_only=True)
    assert len(BAKEOFF_ESTIMATORS) == n_bakeoff
    assert sorted(active_table.index, key=str.lower) == BAKEOFF_ESTIMATORS
    assert set(active_table["paradigm"]) <= set(PARADIGMS)
    assert set(active_table["tsml_family"]) <= set(TSML_FAMILIES)

    assert len(HEADLINE_ESTIMATORS) == n_headline
    assert set(HEADLINE_ESTIMATORS) <= set(CANONICAL_ESTIMATORS)
    assert {
        "HC2",
        "Arsenal",
        "STC",
        "MRHydra",
        "CoSpectraLR-NB",
        "XdawnTSLR-NB",
        "TSLR-NB",
        "DE-LR",
        "EEGNeX-NB",
        "TMSANet-NB",
        "TCFormer-NB",
        "GCNsNet-NB",
        "LaBraM-FT",
        "CBraMod-FT",
        "REVE-FT",
        "LUNA-FT",
    } == set(HEADLINE_ESTIMATORS)
    assert resolve_estimator_name("HC2-noTDE-500-pc") == "HC2"
    assert resolve_estimator_name("DrCIF-500") == "DrCIF"
    assert resolve_estimator_name("STC-aeon") == "STC"
    assert resolve_estimator_name("IT") == "InceptionTime"

    assert len(CANONICAL_ESTIMATORS) == n_canonical
    assert len(VARIANT_ESTIMATORS) == n_variants
    assert set(CANONICAL_ESTIMATORS).isdisjoint(VARIANT_ESTIMATORS)
    canonical_bases = [estimator_info(name)["base_method"] for name in CANONICAL_ESTIMATORS]
    assert len(canonical_bases) == len(set(canonical_bases)) == n_canonical
    assert set(active_table["base_method"]) == set(canonical_bases)
    assert set(active_table.index[active_table["is_headline"]]) == set(HEADLINE_ESTIMATORS)

    for base_fm in ("CBraMod", "LaBraM"):
        assert estimator_info(f"{base_fm}-FT")["is_canonical"]
        assert not estimator_info(f"{base_fm}-FT")["is_ablation"]
        assert not estimator_info(base_fm)["is_canonical"]
        assert estimator_info(f"{base_fm}-random")["is_ablation"]
        assert not estimator_info(f"{base_fm}-random")["is_canonical"]
        assert (
            estimator_info(f"{base_fm}-FT")["base_method"]
            == estimator_info(base_fm)["base_method"]
            == estimator_info(f"{base_fm}-random")["base_method"]
        )
    for new_fm in ("REVE", "LUNA"):
        assert estimator_info(f"{new_fm}-FT")["is_canonical"]
        assert estimator_info(f"{new_fm}-FT")["is_headline"]
        assert not estimator_info(f"{new_fm}-FT")["is_ablation"]
        assert estimator_info(f"{new_fm}-FT-random")["is_ablation"]
        assert not estimator_info(f"{new_fm}-FT-random")["is_canonical"]
    for extra_fm in ("EEGPT", "BIOT"):
        assert estimator_info(f"{extra_fm}-FT")["is_canonical"]
        assert not estimator_info(f"{extra_fm}-FT")["is_headline"]
        assert not estimator_info(f"{extra_fm}-FT")["is_ablation"]
        assert estimator_info(f"{extra_fm}-FT-random")["is_ablation"]
        assert not estimator_info(f"{extra_fm}-FT-random")["is_canonical"]


def test_recording_type_and_eyes_condition_metadata():
    """Every dataset has a valid protocol-derived recording_type and resting-only eyes_condition."""
    from neuroverse.datasets import (
        DATASET_RECORDING_METADATA,
        EYES_CONDITIONS,
        RECORDING_TYPES,
        by_type,
        neuroverse_90,
    )

    assert set(DATASET_RECORDING_METADATA) == set(neuroverse)
    frame = metadata()
    assert set(frame["recording_type"]) <= set(RECORDING_TYPES)

    resting_mask = frame["recording_type"] == "resting"
    assert frame.loc[~resting_mask, "eyes_condition"].isna().all()
    assert set(frame.loc[resting_mask, "eyes_condition"]) <= set(EYES_CONDITIONS)

    # All 30 selected Motor Imagery datasets are active cued paradigms
    assert (frame.loc[by_type("MI"), "recording_type"] == "task").all()

    # Non-obvious protocol assignments verified from acquisition sidecars rather than names
    expected_protocols = {
        "Alzheimers": ("resting", "closed"),
        "FamilialAlzheimersRest": ("resting", "closed"),
        "PostCovidRest": ("resting", "closed"),
        "LearningDifficulties": ("resting", "open"),
        "MigraineRest": ("resting", "open"),
        "ParkinsonsRestIowa": ("resting", "open"),
        "ParkinsonsRestUCSD": ("resting", "open"),
        "PsychosisRestCohort1": ("resting", "open"),
        "PsychosisRestCohort2": ("resting", "open"),
        "SleepDeprivationRest": ("resting", "open"),
        "ParkinsonsRest": ("resting", "mixed"),
        "DepressionRest": ("resting", "mixed"),
        "RestingEyeState": ("resting", "mixed"),
        "HaaglandenSleepStages": ("sleep", None),
        "ZosterNeuralgiaSleep": ("sleep", None),
        "AdultSeizures": ("other", None),
        "ChildhoodSeizures": ("other", None),
        "DementiaPhotic": ("other", None),
        "AdultADHDAttention": ("task", None),
        "ObsessiveCompulsiveSymptoms": ("task", None),
        "ParkinsonsShortInterval": ("task", None),
        "StrokeHandCues": ("task", None),
        "ImaginedArmGraspElbow": ("task", None),
        "ImaginedLimbActions": ("task", None),
    }
    for ds_name, (exp_rec, exp_eyes) in expected_protocols.items():
        assert frame.at[ds_name, "recording_type"] == exp_rec
        actual_eyes = frame.at[ds_name, "eyes_condition"]
        if exp_eyes is None:
            assert actual_eyes is None
        else:
            assert actual_eyes == exp_eyes

    core_frame = frame.loc[neuroverse_90]
    assert int((core_frame["recording_type"] == "resting").sum()) == 13
    assert int((core_frame["recording_type"] == "sleep").sum()) == 1
    assert int((core_frame["recording_type"] == "other").sum()) == 3
    assert int((core_frame["recording_type"] == "task").sum()) == 73


def test_shared_cohort_metadata():
    """Known shared participant cohorts are explicitly recorded in dataset metadata."""
    from neuroverse.datasets import SHARED_COHORTS, SHARED_COHORT_DESCRIPTIONS

    frame = metadata()
    assert set(SHARED_COHORTS) <= set(neuroverse)
    assert set(SHARED_COHORTS.values()) == set(SHARED_COHORT_DESCRIPTIONS)

    expected_pairs = [
        ("ParkinsonsShortInterval", "ParkinsonsRestIowa", "iowa_parkinsons"),
        ("Alzheimers", "DementiaPhotic", "ahepa_dementia"),
        ("AcuteTBIVisualMemory", "TBIAuditoryOddball", "unm_tbi_cbrr"),
        ("ParkinsonsRest", "ParkinsonsReinforcement", "unm_parkinsons"),
        ("ArithmeticDifficulty", "NBackDifficulty", "hull_cognitive_workload"),
    ]
    for first, second, cohort_key in expected_pairs:
        assert frame.at[first, "shared_cohort"] == cohort_key
        assert frame.at[second, "shared_cohort"] == cohort_key

    for erp_name in ("WordRelatedness", "FaceStimuli", "AuditoryDeviance", "SpatialAttention"):
        assert frame.at[erp_name, "shared_cohort"] == "erp_core"

    # Independent familial AD kindred is distinct from Greek sporadic AHEPA dementia cohort
    assert frame.at["FamilialAlzheimersRest", "shared_cohort"] is None
    assert frame.at["AdultADHDAttention", "shared_cohort"] is None
    assert frame.at["DepressionRest", "shared_cohort"] is None
    assert frame.at["ImaginedArmGraspElbow", "shared_cohort"] is None
    assert frame.at["ImaginedLimbActions", "shared_cohort"] is None
