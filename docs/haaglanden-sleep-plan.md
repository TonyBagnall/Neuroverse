# HaaglandenSleepStages Preparation Plan (PhysioNet `hmc-sleep-staging` v1.1)

## Scope and Rationale

Replaces `ClinicalSleepStages` (`ISRUC-Sleep`, `64,889 TRAIN + 8,803 TEST = 73,692` cases of `6 x 6000` samples, `30.49 GB`, unverified redistribution terms) in `by_type("Clinical")` within the symmetric **90-problem (`30 MI + 30 Clinical + 30 Cognitive`)** primary benchmark (`eeg.txt`) and the **114-problem** extended open scalp-EEG study (`eeg_114.txt`).

`ClinicalSleepStages` remains in `neuroverse.datasets._TABLE`, `neuroverse`, and `local_only` (`excluded_archive`), with its existing local folder (`D:/Data/EEG/ClinicalSleepStages`) left untouched.

It is replaced in `STUDY_TAXONOMY` (`("Clinical", "")`), `neuroverse_90` (`eeg.txt`), and `neuroverse_114` (`eeg_114.txt`) by **`HaaglandenSleepStages`**:

| Property | Specification |
|---|---|
| **Dataset name** | `HaaglandenSleepStages` |
| **Upstream source** | PhysioNet *Haaglanden Medisch Centrum Sleep Staging Database* (`hmc-sleep-staging` v1.1), DOI `10.13026/t79q-fr32` |
| **Primary publication** | Alvarez-Estevez & Rijsman (2021), *Inter-database validation of a deep learning approach for automatic sleep scoring*, *PLOS ONE* 16(8):e0256111, DOI `10.1371/journal.pone.0256111` |
| **Data licence** | **`CC-BY-4.0`** (verified from upstream `LICENSE.txt`, SHA-256 `9a78e7f22742dde9f66ae235ec793ba2212019dc4d0ced75c4da09ced0b35fb2`) |
| **Clinical cohort** | `151` unique adult clinical sleep-centre patients (`SN001`..`SN154`, 3 IDs unused upstream; `85` male, `66` female, mean age `53.9 +/- 15.4` years) referred for suspected sleep disorders at Haaglanden Medisch Centrum (The Hague, Netherlands) |
| **Scalp EEG channels** | `4` uniform bipolar mastoid-referenced scalp EEG channels (`F4-M1`, `C4-M1`, `O2-M1`, `C3-M2`; native EDF labels `EEG F4-M1`..`EEG C3-M2`) at native **`256 Hz`** in calibrated `float64` microvolts (`EMG chin`, `EOG E1-M2`, `EOG E2-M2`, and `ECG` excluded) |
| **Prediction target** | **5-class AASM sleep staging**: `1: Wake` (`Sleep stage W`), `2: N1` (`Sleep stage N1`), `3: N2` (`Sleep stage N2`), `4: N3` (`Sleep stage N3`), `5: REM` (`Sleep stage R`) |
| **Epoch geometry** | Central **`10.0 s` (`2,560` samples @ `256 Hz`, `[onset + 10.0 s, onset + 20.0 s)`)** strictly inside each expert-scored `30.0 s` AASM epoch, avoiding stage-transition boundaries and guaranteeing `>= 20.0 s` separation between consecutive selected windows, with zero added filtering, demeaning, resampling, or rereferencing |
| **Per-patient cap** | Deterministic **20 clean epochs per patient** via largest-remainder proportional allocation across that patient's clean scored sleep stages and evenly spaced mid-quantile selection across the night (`~2,260 TRAIN / ~760 TEST = ~3,020` total cases, `~0.36 GB` `.ts`, **85x smaller** in total floats than `ClinicalSleepStages`) |
| **Subject split** | Deterministic `75/25` whole-patient split in sorted patient ID order (`113 TRAIN` / `38 TEST`), zero shared patients across splits, matching natural AASM sleep-stage priors in both splits |

## Forensic Invariants Enforced During Streaming Conversion

1. **Upstream SHA-256 Lock**: Every downloaded file (`LICENSE.txt`, `RECORDS`, `HMCdatabase_quickcheck.xml`, and all `151` `recordings/SN*.edf` + `151` `recordings/SN*_sleepscoring.txt` files) is verified byte-for-byte against PhysioNet's official `SHA256SUMS.txt` before decoding.
2. **Uniform Montage & Scale Check**: Assert every EDF has `rec_dur == 1.0`, `srate == 256.0 Hz`, native EEG labels `['EEG F4-M1', 'EEG C4-M1', 'EEG O2-M1', 'EEG C3-M2']`, and physical units `'uV'` (`decode_edf` verified to `2.27e-13 uV` against MNE on `SN001.edf`, with hardware AC-coupled PSG amplitude `median_channel_sd_uV ~ 15.2 uV` and `0` cases above `1,000 uV`).
3. **Participant ID Sidecars & Storage**: Export to `C:/Data/EEG/HaaglandenSleepStages` (preserving `D:` headroom), emit `HaaglandenSleepStages_id_TRAIN.txt` and `HaaglandenSleepStages_id_TEST.txt` matching `cases_{train,test}.tsv` `participant_id` row-for-row with LF (`\n`) line endings, lock all artifacts in `HaaglandenSleepStages_manifest.json`, run `verify_final`, and purge raw EDF staging files and `.npz` intermediates.
