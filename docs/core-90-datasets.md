# Core 90 (`30 / 30 / 30`) Benchmark Datasets and Upstream Sources

Primary symmetric open-access scalp EEG benchmark (`neuroverse_90` / `neuroverse_study` in [`neuroverse/datasets.py`](../neuroverse/datasets.py), listed in [`eeg.txt`](../eeg.txt)), comprising **30 Motor Imagery**, **30 Clinical and Physiological**, and **30 Cognitive and Affective** classification problems (`90` total).

For the full 133-problem archive table (including the 25 extended scalp EEG tasks in [`eeg_114.txt`](../eeg_114.txt): 24 BCI plus `HaaglandenSleepStages` in Sleep) see [Datasets](datasets.md) and [Dataset provenance](dataset-provenance.md). For interactive per-problem baseline, median, and ceiling scores see the [Problem Explorer](https://raw.githack.com/TonyBagnall/Neuroverse/main/results/neuroverse/datasets.html).

## Task-Family Summary

| Task family | Problems | Channels | Duration (s) | Classes | Subjects | Train cases |
|---|---:|---:|---:|---:|---:|---:|
| BCI: motor imagery | 30 | 3&ndash;64 | 3.0&ndash;20.0 | 2&ndash;10 | 4&ndash;106 | 240&ndash;7,880 |
| Clinical and physiological | 30 | 17&ndash;128 | 1.0&ndash;30.0 | 2&ndash;3 | 14&ndash;172 | 37&ndash;34,045 |
| Cognitive and affective | 30 | 8&ndash;128 | 0.9&ndash;10.0 | 2&ndash;8 | 9&ndash;155 | 140&ndash;15,629 |
| **Total** | **90** | **3&ndash;128** | **0.9&ndash;30.0** | **2&ndash;10** | **4&ndash;172** | **37&ndash;34,045** |

## 1. BCI: Motor Imagery (`30` problems)

| # | Neuroverse Dataset | Recording | Ch | Length | Hz | Dur. (s) | Classes | Subjects | Train | Test | Upstream Source |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `ImaginedAnkleRest` | task | 28 | 1,000 | 250 | 4.0 | 2 | 6 | 264 | 132 | [Zenodo 14672334 (Polo-Hortiguela 2025)](https://doi.org/10.5281/zenodo.14672334) |
| 2 | `ImaginedArmGraspElbow` | task | 32 | 2,960 | 1000 | 2.96 | 3 | 12 | 2,160 | 720 | [Zenodo 18967205 / Dryad 6qs86 (Tavakolan 2017)](https://zenodo.org/records/18967205) |
| 3 | `ImaginedArmMovements` | task | 61 | 1,536 | 512 | 3.0 | 7 | 15 | 4,620 | 1,680 | [Zenodo 834976 (Ofner 2017)](https://doi.org/10.5281/zenodo.834976) |
| 4 | `ImaginedArmTasks` | task | 17 | 3,960 | 1000 | 3.96 | 10 | 12 | 3,240 | 1,080 | [Figshare 5579461 v1 (Zhang 2017)](https://doi.org/10.6084/m9.figshare.5579461.v1) |
| 5 | `ImaginedDominantHandRest` | task | 15 | 375 | 125 | 3.0 | 2 | 10 | 600 | 600 | [OpenNeuro ds003810 (Peterson 2022)](https://openneuro.org/datasets/ds003810) |
| 6 | `ImaginedFeetHands` | task | 64 | 640 | 160 | 4.0 | 2 | 106 | 2,835 | 1,935 | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| 7 | `ImaginedFingers` | task | 60 | 3,072 | 512 | 6.0 | 5 | 20 | 4,481 | 1,500 | [OpenNeuro ds008446 v1.0.1 (Damm 2026)](https://openneuro.org/datasets/ds008446/versions/1.0.1) |
| 8 | `ImaginedGrasps` | task | 60 | 1,000 | 250 | 4.0 | 3 | 15 | 4,500 | 2,250 | [OSF pq7vb (BCI Comp 2020 Track 4)](https://osf.io/pq7vb/) |
| 9 | `ImaginedGripForce` | task | 14 | 640 | 128 | 5.0 | 3 | 10 | 240 | 60 | [Figshare 25773342 v1 (Martinez-Peon 2024)](https://doi.org/10.6084/m9.figshare.25773342.v1) |
| 10 | `ImaginedHandFeetTongue` | task | 22 | 800 | 200 | 4.0 | 4 | 9 | 3,456 | 1,728 | [BNCI 001-2014 (BCI Comp IV 2a)](https://bnci-horizon-2020.eu/database/data-sets) |
| 11 | `ImaginedHandFootActions` | task | 11 | 500 | 125 | 4.0 | 8 | 60 | 2,727 | 930 | [Mendeley x8psbz3f6x v2 (MILimbEEG)](https://doi.org/10.17632/x8psbz3f6x.2) |
| 12 | `ImaginedHandGestures` | task | 17 | 3,000 | 500 | 6.0 | 4 | 11 | 382 | 143 | [Zenodo 12804784 (MOVING 2024)](https://doi.org/10.5281/zenodo.12804784) |
| 13 | `ImaginedHandMusicTempo` | task | 19 | 20,000 | 1000 | 20.0 | 2 | 18 | 1,698 | 643 | [OpenNeuro ds002720 v1.0.1 (Daly 2020)](https://openneuro.org/datasets/ds002720/versions/1.0.1) |
| 14 | `ImaginedHandPupils` | task | 32 | 3,072 | 512 | 6.0 | 2 | 30 | 1,150 | 400 | [Harvard Dataverse DVN/28932 (Rozado 2015)](https://doi.org/10.7910/DVN/28932) |
| 15 | `ImaginedHandSides` | task | 3 | 1,125 | 250 | 4.5 | 2 | 9 | 3,680 | 2,840 | [BNCI 004-2014 (BCI Comp IV 2b)](https://bnci-horizon-2020.eu/database/data-sets) |
| 16 | `ImaginedHandTraining` | task | 22 | 2,560 | 512 | 5.0 | 2 | 18 | 5,568 | 1,588 | [Zenodo 10694880 (Kumar 2024)](https://doi.org/10.5281/zenodo.10694880) |
| 17 | `ImaginedHandsCrossSession` | task | 28 | 1,000 | 250 | 4.0 | 2 | 14 | 2,400 | 960 | [Harvard Dataverse DVN/251NOW (Pan 2023)](https://doi.org/10.7910/DVN/251NOW) |
| 18 | `ImaginedHandsEmbodiment` | task | 32 | 4,997 | 500 | 9.99 | 2 | 26 | 798 | 240 | [Zenodo 8086086 (Vagaja 2023)](https://doi.org/10.5281/zenodo.8086086) |
| 19 | `ImaginedHandsFeedback` | task | 16 | 1,250 | 250 | 5.0 | 2 | 55 | 6,560 | 2,240 | [DataverseNL Z7ZVOD (Leeuwis 2021)](https://doi.org/10.34894/Z7ZVOD) |
| 20 | `ImaginedHandsFeet` | task | 13 | 1,250 | 250 | 5.0 | 3 | 4 | 1,365 | 435 | [Zenodo 16534752 (Zhou 2016)](https://doi.org/10.5281/zenodo.16534752) |
| 21 | `ImaginedHandsHaptics` | task | 32 | 2,495 | 500 | 4.99 | 2 | 20 | 3,083 | 1,034 | [Zenodo 7664069 (Batista 2022 NeuRow)](https://doi.org/10.5281/zenodo.7664069) |
| 22 | `ImaginedHandsOnline` | task | 28 | 1,000 | 250 | 4.0 | 2 | 10 | 2,123 | 1,519 | [Harvard Dataverse DVN/GH74ZG (Pan 2025)](https://doi.org/10.7910/DVN/GH74ZG) |
| 23 | `ImaginedHandsPhysiology` | task | 64 | 1,536 | 512 | 3.0 | 2 | 52 | 7,880 | 2,640 | [GigaDB 100295 (Cho 2017)](https://doi.org/10.5524/100295) |
| 24 | `ImaginedHandsRobot` | task | 32 | 1,000 | 250 | 4.0 | 2 | 12 | 2,880 | 2,880 | [Zenodo 5882500 (Farabbi 2020)](https://doi.org/10.5281/zenodo.5882500) |
| 25 | `ImaginedHandsStroke` | task | 29 | 2,000 | 500 | 4.0 | 2 | 46 | 1,400 | 440 | [Figshare 21679035 v5 (Liu 2024)](https://doi.org/10.6084/m9.figshare.21679035.v5) |
| 26 | `ImaginedLeftRightHand` | task | 60 | 800 | 200 | 4.0 | 2 | 10 | 1,260 | 320 | [Harvard Dataverse DVN/27306 (Weibo 2014)](https://doi.org/10.7910/DVN/27306) |
| 27 | `ImaginedLimbActions` | task | 18 | 2,500 | 500 | 5.0 | 4 | 7 | 600 | 240 | [OpenNeuro ds004022 v1.0.0 (Lee 2022)](https://openneuro.org/datasets/ds004022/versions/1.0.0) |
| 28 | `ImaginedOpenCloseFist` | task | 64 | 640 | 160 | 4.0 | 2 | 105 | 2,835 | 1,890 | [PhysioNet eegmmidb v1.0.0](https://physionet.org/content/eegmmidb/1.0.0/) |
| 29 | `ImaginedRightHandFeet` | task | 16 | 1,536 | 512 | 3.0 | 2 | 8 | 240 | 80 | [Zenodo 806023 (Barachant 2012 AlexMI)](https://doi.org/10.5281/zenodo.806023) |
| 30 | `ImaginedSitStand` | task | 17 | 1,250 | 250 | 5.0 | 4 | 32 | 3,200 | 3,200 | [OpenNeuro ds005342 (Triana-Guzman 2024)](https://openneuro.org/datasets/ds005342) |

## 2. Clinical and Physiological (`30` problems)

| # | Neuroverse Dataset | Recording | Ch | Length | Hz | Dur. (s) | Classes | Subjects | Train | Test | Upstream Source |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `AcuteTBIVisualMemory` | task | 63 | 2,000 | 500 | 4.0 | 2 | 86 | 1,920 | 660 | [OpenNeuro ds003523 v1.1.0 (Cavanagh)](https://openneuro.org/datasets/ds003523/versions/1.1.0) |
| 2 | `AdultADHDAttention` | task | 64 | 768 | 512 | 1.5 | 2 | 56 | 3,780 | 1,260 | [Zenodo 21472774 ATTLAPSE (Horakova 2026)](https://doi.org/10.5281/zenodo.21472774) |
| 3 | `AdultSeizures` | other | 29 | 2,048 | 512 | 4.0 | 2 | 14 | 1,572 | 591 | [PhysioNet siena-scalp-eeg v1.0.0 (Detti 2020)](https://physionet.org/content/siena-scalp-eeg/1.0.0/) |
| 4 | `AlcoholUseBandit` | task | 59 | 2,000 | 500 | 4.0 | 2 | 53 | 1,170 | 420 | [OpenNeuro ds004595 v1.0.0 (Campbell & Cavanagh)](https://openneuro.org/datasets/ds004595/versions/1.0.0) |
| 5 | `Alzheimers` | resting (closed) | 19 | 15,000 | 500 | 30.0 | 3 | 88 | 45 | 43 | [OpenNeuro ds004504 (Miltiadous 2023)](https://openneuro.org/datasets/ds004504) |
| 6 | `AlzheimersAuditory` | task | 19 | 1,000 | 250 | 4.0 | 3 | 33 | 2,020 | 1,000 | [OpenNeuro ds005048 v1.0.1 (Lahijanian 2024)](https://openneuro.org/datasets/ds005048/versions/1.0.1) |
| 7 | `ChildhoodSeizures` | other | 17 | 2,000 | 200 | 10.0 | 2 | 22 | 34,045 | 2,140 | [PhysioNet chbmit v1.0.0 (CHB-MIT)](https://physionet.org/content/chbmit/1.0.0/) |
| 8 | `DementiaPhotic` | other | 19 | 9,000 | 500 | 18.0 | 3 | 73 | 37 | 36 | [OpenNeuro ds006036 v1.0.2 (Ntetska 2025)](https://openneuro.org/datasets/ds006036/versions/1.0.2) |
| 9 | `DepressionRest` | resting (mixed) | 63 | 1,000 | 500 | 2.0 | 2 | 121 | 2,700 | 930 | [OpenNeuro ds003478 v1.1.0 (Cavanagh 2019)](https://openneuro.org/datasets/ds003478/versions/1.1.0) |
| 10 | `FamilialAlzheimersRest` | resting (closed) | 58 | 4,000 | 1000 | 4.0 | 2 | 43 | 960 | 330 | [OpenNeuro ds007427 v1.0.2 (Antioquia PSEN1)](https://openneuro.org/datasets/ds007427/versions/1.0.2) |
| 11 | `LearningDifficulties` | resting (open) | 32 | 1,024 | 256 | 4.0 | 2 | 75 | 1,680 | 570 | [OpenNeuro ds006260 v1.0.1 (Corona-Gonzalez)](https://openneuro.org/datasets/ds006260/versions/1.0.1) |
| 12 | `MigraineRest` | resting (open) | 128 | 2,048 | 512 | 4.0 | 2 | 33 | 1,920 | 750 | [CMU KiltHub 12636731 (Chamanzar 2020)](https://doi.org/10.1184/R1/12636731) |
| 13 | `ObsessiveCompulsiveSymptoms` | task | 52 | 2,000 | 500 | 4.0 | 2 | 35 | 7,754 | 2,660 | [PRED+CT d008 (Gruendler 2009)](https://predict.cs.unm.edu/downloads.php) |
| 14 | `ParkinsonsPedalling` | task | 63 | 2,000 | 500 | 4.0 | 2 | 39 | 2,123 | 842 | [PRED+CT d011 (Singh 2020)](https://predict.cs.unm.edu/downloads.php) |
| 15 | `ParkinsonsReinforcement` | task | 63 | 2,000 | 500 | 4.0 | 2 | 56 | 1,260 | 420 | [OpenNeuro ds003506 v1.1.0 (Brown 2020)](https://openneuro.org/datasets/ds003506/versions/1.1.0) |
| 16 | `ParkinsonsRest` | resting (mixed) | 63 | 2,000 | 500 | 4.0 | 2 | 55 | 1,216 | 420 | [PRED+CT d002 / OpenNeuro ds003490 (Cavanagh 2018)](https://openneuro.org/datasets/ds003490/versions/1.1.0) |
| 17 | `ParkinsonsRestIowa` | resting (open) | 60 | 2,000 | 500 | 4.0 | 2 | 149 | 4,598 | 1,306 | [OpenNeuro ds004584 v1.0.0 (Singh Iowa)](https://openneuro.org/datasets/ds004584/versions/1.0.0) |
| 18 | `ParkinsonsRestUCSD` | resting (open) | 32 | 2,048 | 512 | 4.0 | 2 | 31 | 1,126 | 380 | [OpenNeuro ds002778 v1.0.5 (Rockhill UCSD)](https://openneuro.org/datasets/ds002778/versions/1.0.5) |
| 19 | `ParkinsonsShortInterval` | task | 63 | 2,750 | 500 | 5.5 | 2 | 139 | 1,660 | 1,120 | [OpenNeuro ds004579 (Singh 2023, 3 s)](https://openneuro.org/datasets/ds004579) |
| 20 | `ParkinsonsWalking` | task | 53 | 1,000 | 250 | 4.0 | 2 | 133 | 6,493 | 2,100 | [OpenNeuro ds007526 v1.0.2 (Katzir PD-EEG)](https://openneuro.org/datasets/ds007526/versions/1.0.2) |
| 21 | `PostCovidRest` | resting (closed) | 19 | 400 | 200 | 2.0 | 2 | 172 | 25,319 | 11,216 | [OpenNeuro ds007823 / ds008082](https://openneuro.org/datasets/ds008082) |
| 22 | `PostCovidVigilance` | task | 127 | 4,000 | 1000 | 4.0 | 2 | 97 | 1,800 | 625 | [OpenNeuro ds007605 v1.0.0 (Neumann EPOC)](https://openneuro.org/datasets/ds007605/versions/1.0.0) |
| 23 | `PsychosisRestCohort1` | resting (open) | 61 | 4,000 | 1000 | 4.0 | 2 | 82 | 4,657 | 1,601 | [OpenNeuro ds003944 v1.0.1 (Phalen FEP 1)](https://openneuro.org/datasets/ds003944/versions/1.0.1) |
| 24 | `PsychosisRestCohort2` | resting (open) | 61 | 4,000 | 1000 | 4.0 | 2 | 61 | 3,472 | 1,239 | [OpenNeuro ds003947 v1.0.1 (Phalen FEP 2)](https://openneuro.org/datasets/ds003947/versions/1.0.1) |
| 25 | `SchizophreniaConflict` | task | 60 | 4,000 | 1000 | 4.0 | 2 | 76 | 1,680 | 600 | [PRED+CT d004 (Albrecht 2019)](https://predict.cs.unm.edu/downloads.php) |
| 26 | `SchizophreniaMotion` | task | 61 | 3,600 | 1200 | 3.0 | 2 | 40 | 870 | 330 | [OpenNeuro ds004367 v1.0.2 (Rouy Meta-RDK)](https://openneuro.org/datasets/ds004367/versions/1.0.2) |
| 27 | `SchizophreniaUltimatum` | task | 128 | 3,072 | 2048 | 1.5 | 2 | 43 | 768 | 264 | [OpenNeuro ds004000 v1.0.0 (Padee Fribourg)](https://openneuro.org/datasets/ds004000/versions/1.0.0) |
| 28 | `StrokeHandCues` | task | 58 | 4,000 | 1000 | 4.0 | 2 | 18 | 520 | 200 | [Zenodo 19599466 (Pardo-Garcia 2026)](https://doi.org/10.5281/zenodo.19599466) |
| 29 | `TBIAuditoryOddball` | task | 61 | 500 | 500 | 1.0 | 3 | 87 | 4,848 | 1,748 | [OpenNeuro ds003522 v1.1.0 (Cavanagh & Quinn)](https://openneuro.org/datasets/ds003522/versions/1.1.0) |
| 30 | `ZosterNeuralgiaSleep` | sleep | 19 | 1,024 | 256 | 4.0 | 2 | 58 | 1,290 | 450 | [OpenNeuro ds007181 v1.0.1 (Li ZAN PSG)](https://openneuro.org/datasets/ds007181/versions/1.0.1) |

## 3. Cognitive and Affective (`30` problems)

| # | Neuroverse Dataset | Recording | Ch | Length | Hz | Dur. (s) | Classes | Subjects | Train | Test | Upstream Source |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `AffectiveMusic` | task | 19 | 4,000 | 1000 | 4.0 | 4 | 31 | 2,588 | 904 | [OpenNeuro ds002721 v1.0.3 (Daly 2020)](https://openneuro.org/datasets/ds002721/versions/1.0.3) |
| 2 | `ArithmeticDifficulty` | task | 19 | 1,500 | 250 | 6.0 | 7 | 18 | 819 | 315 | [OpenNeuro ds007262 v1.1.0 (Barras & Booth)](https://openneuro.org/datasets/ds007262/versions/1.1.0) |
| 3 | `AuditoryDeviance` | task | 30 | 1,024 | 1024 | 1.0 | 2 | 40 | 11,934 | 4,000 | [ERP CORE MMN / OpenNeuro ds003064 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| 4 | `BanditGambling` | task | 63 | 500 | 500 | 1.0 | 2 | 23 | 8,146 | 2,870 | [OpenNeuro ds003458 v1.1.0 (Cavanagh)](https://openneuro.org/datasets/ds003458/versions/1.1.0) |
| 5 | `CognitiveLoadTasks` | task | 8 | 1,000 | 250 | 4.0 | 4 | 40 | 3,600 | 1,200 | [Mendeley pxysmjn3j2 v3 (Nirabi CLATEEG)](https://doi.org/10.17632/pxysmjn3j2.3) |
| 6 | `FaceStimuli` | task | 30 | 1,024 | 1024 | 1.0 | 4 | 40 | 9,600 | 3,200 | [ERP CORE N170 / OpenNeuro ds003061 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| 7 | `FlankerConflict` | task | 29 | 500 | 500 | 1.0 | 6 | 60 | 12,148 | 4,050 | [OpenNeuro ds005866 v1.0.1 (Holcomb & Emmorey)](https://openneuro.org/datasets/ds005866/versions/1.0.1) |
| 8 | `IllusoryMovement` | task | 16 | 1,500 | 500 | 3.0 | 2 | 20 | 3,168 | 1,080 | [OpenNeuro ds003343 v2.0.1 (Schneider 2021)](https://openneuro.org/datasets/ds003343/versions/2.0.1) |
| 9 | `InternalAttention` | task | 32 | 500 | 250 | 2.0 | 2 | 20 | 6,071 | 2,093 | [OpenNeuro ds002691 v1.1.0 (Delorme)](https://openneuro.org/datasets/ds002691/versions/1.1.0) |
| 10 | `MentalArithmetic` | task | 19 | 1,000 | 200 | 5.0 | 2 | 36 | 1,515 | 192 | [PhysioNet eegmat v1.0.0 (Zyma 2019)](https://physionet.org/content/eegmat/1.0.0/) |
| 11 | `MoralConflict` | task | 32 | 512 | 512 | 1.0 | 4 | 31 | 2,488 | 866 | [OpenNeuro ds004860 v1.0.0](https://openneuro.org/datasets/ds004860/versions/1.0.0) |
| 12 | `MultitaskWorkload` | task | 61 | 500 | 250 | 2.0 | 3 | 15 | 9,834 | 3,576 | [Zenodo 5055046 (Hinss Neuroergonomics 2021)](https://doi.org/10.5281/zenodo.5055046) |
| 13 | `NBackDifficulty` | task | 19 | 375 | 250 | 1.5 | 4 | 18 | 5,200 | 2,000 | [OpenNeuro ds007169 v1.0.5 (Barras & Booth)](https://openneuro.org/datasets/ds007169/versions/1.0.5) |
| 14 | `NarrativeReward` | task | 30 | 1,000 | 1000 | 1.0 | 4 | 40 | 4,319 | 1,440 | [OpenNeuro ds007968 v1.0.0 (MacEwan Univ.)](https://openneuro.org/datasets/ds007968/versions/1.0.0) |
| 15 | `NaturalisticEmotion` | task | 128 | 1,000 | 250 | 4.0 | 4 | 9 | 780 | 405 | [OpenNeuro ds003751 v1.0.6 (Mishra DENS)](https://openneuro.org/datasets/ds003751/versions/1.0.6) |
| 16 | `ProbabilisticFeedback` | task | 59 | 500 | 500 | 1.0 | 4 | 25 | 2,877 | 1,120 | [OpenNeuro ds003753 v1.1.0 (Brown 2022)](https://openneuro.org/datasets/ds003753/versions/1.1.0) |
| 17 | `PythonCodeReading` | task | 32 | 334 | 256 | 1.30 | 4 | 61 | 7,177 | 2,560 | [OpenNeuro ds004771 v1.0.0 (Kuo & Prat)](https://openneuro.org/datasets/ds004771/versions/1.0.0) |
| 18 | `RestingEyeState` | resting (mixed) | 16 | 5,120 | 512 | 10.0 | 2 | 19 | 140 | 50 | [Zenodo 2605110 (Rodrigues 2017 Alpha Waves)](https://doi.org/10.5281/zenodo.2605110) |
| 19 | `SemanticTargets` | task | 30 | 200 | 200 | 1.0 | 2 | 30 | 8,780 | 3,191 | [OpenNeuro ds005383 v1.0.0 (TMNRED)](https://openneuro.org/datasets/ds005383/versions/1.0.0) |
| 20 | `SentenceViolations` | task | 29 | 500 | 500 | 1.0 | 5 | 64 | 8,640 | 2,880 | [OpenNeuro ds008711 v1.0.0 (Holcomb SDSU)](https://openneuro.org/datasets/ds008711/versions/1.0.0) |
| 21 | `SleepDeprivationRest` | resting (open) | 61 | 2,000 | 500 | 4.0 | 2 | 68 | 3,060 | 1,020 | [OpenNeuro ds004902 v1.0.8 (Xiang 2024)](https://openneuro.org/datasets/ds004902/versions/1.0.8) |
| 22 | `SongFamiliarity` | task | 32 | 3,000 | 1000 | 3.0 | 2 | 29 | 700 | 750 | [OpenNeuro ds005876 (Girard 2025)](https://openneuro.org/datasets/ds005876) |
| 23 | `SpatialAttention` | task | 30 | 1,024 | 1024 | 1.0 | 2 | 40 | 9,607 | 3,200 | [ERP CORE N2pc / OpenNeuro ds003065 v1.0.0](https://doi.org/10.18115/D5JW4R) |
| 24 | `SternbergMemory` | task | 69 | 500 | 250 | 2.0 | 3 | 23 | 1,534 | 558 | [OpenNeuro ds004117 v1.0.1 (Onton & Makeig)](https://openneuro.org/datasets/ds004117/versions/1.0.1) |
| 25 | `StylisedFaceEmotion` | task | 28 | 450 | 500 | 0.9 | 3 | 26 | 5,700 | 2,100 | [OpenNeuro ds004324 v1.0.0 (Barradas Chacon 2023)](https://openneuro.org/datasets/ds004324/versions/1.0.0) |
| 26 | `TaskStress` | task | 32 | 640 | 128 | 5.0 | 4 | 40 | 1,800 | 600 | [Figshare 14562090 v1 (Ghosh 2022 SAM40)](https://doi.org/10.6084/m9.figshare.14562090.v1) |
| 27 | `VerbalWorkingMemory` | task | 19 | 1,000 | 500 | 2.0 | 6 | 155 | 13,910 | 4,676 | [OpenNeuro ds003655 v1.0.2 (Pavlov & Kotchoubey)](https://openneuro.org/datasets/ds003655/versions/1.0.2) |
| 28 | `VideoEmotions` | task | 25 | 2,000 | 200 | 10.0 | 8 | 123 | 15,629 | 3,588 | [Synapse syn50614194 (FACED)](https://www.synapse.org/Synapse:syn50614194) |
| 29 | `VisualSymmetry` | task | 64 | 512 | 512 | 1.0 | 2 | 24 | 2,879 | 960 | [OpenNeuro ds004347 v1.0.0 (Makin SPN1)](https://openneuro.org/datasets/ds004347/versions/1.0.0) |
| 30 | `WordRelatedness` | task | 30 | 1,024 | 1024 | 1.0 | 2 | 40 | 3,600 | 1,200 | [ERP CORE N400 / OpenNeuro ds003068 v1.0.0](https://doi.org/10.18115/D5JW4R) |

## Known Shared Participant Cohorts

Problems below share or overlap in participant cohorts while using distinct EEG acquisition protocols or experimental tasks (see [`SHARED_COHORTS`](../neuroverse/datasets.py) and [Dataset provenance](dataset-provenance.md#known-shared-participant-cohorts)):

| Cohort key | Core problems | Extended / archived problems | Relationship |
|---|---|---|---|
| `iowa_parkinsons` | `ParkinsonsShortInterval`, `ParkinsonsRestIowa` | `LongIntervalTask` | Same underlying University of Iowa PD/control cohort (Singh et al.): distinct 3 s interval-timing task (ds004579, 139 subjects; archived LongIntervalTask is the 7 s condition) and eyes-open resting-state recordings (ds004584, 149 subjects). |
| `ahepa_dementia` | `Alzheimers`, `DementiaPhotic` | &mdash; | Overlapping AHEPA University Hospital dementia cohort (Miltiadous et al. 2023; Ntetska et al. 2025): distinct eyes-closed resting-state (ds004504, 88 subjects) and eyes-open 10 Hz photic-stimulation recordings (ds006036, 73 of the 88 subjects; published in eeg2026 as PhotoStimulation). |
| `unm_tbi_cbrr` | `AcuteTBIVisualMemory`, `TBIAuditoryOddball` | &mdash; | Overlapping UNM Center for Brain Recovery and Repair baseline ses-01 participants (65 shared URSI/Original_IDs across 86 visual working-memory participants in ds003523 and 87 auditory-oddball participants in ds003522): distinct experimental tasks. |
| `unm_parkinsons` | `ParkinsonsRest`, `ParkinsonsReinforcement` | &mdash; | Overlapping UNM PD/control cohort (55 shared Original_IDs): distinct mixed eyes-closed/open resting recordings (PRED+CT d002 / ds003490) and probabilistic reinforcement-learning task recordings (ds003506). |
| `hull_cognitive_workload` | `ArithmeticDifficulty`, `NBackDifficulty` | &mdash; | Same University of Hull 20-participant mobile EEG cohort (Barras & Booth; 17 shared QC-passed participants): distinct graded mental-arithmetic (ds007262) and visual n-back (ds007169) task recordings. |
| `erp_core` | `WordRelatedness`, `FaceStimuli`, `AuditoryDeviance`, `SpatialAttention` | &mdash; | Same 40-participant ERP CORE cohort (Kappenman et al. 2021, 001..030 TRAIN / 031..040 TEST): four distinct experimental paradigms (N400 WordRelatedness, N170 FaceStimuli, MMN AuditoryDeviance, N2pc SpatialAttention). |
| `eegmmidb` | `ImaginedFeetHands`, `ImaginedOpenCloseFist` | `FeetHands`, `OpenCloseFist` | Same PhysioNet eegmmidb / ds004362 collection (106 participants in ImaginedFeetHands; 105 in ImaginedOpenCloseFist, FeetHands, and OpenCloseFist): distinct imagined and executed experimental runs. |
| `ofner2017_upper_limb` | `ImaginedArmMovements` | `ArmMovements` | Same 15-participant upper-limb cohort (Ofner et al. 2017, Zenodo 834976): distinct motor-imagery (ImaginedArmMovements) and motor-execution (ArmMovements) session recordings. |
