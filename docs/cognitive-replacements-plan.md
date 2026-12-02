# Cognitive Replacements Preparation Plan (`IllusoryMovement` & `StylisedFaceEmotion`)

## Scope and Rationale

Replaces two legacy problems from `by_type("Cognitive")` in the symmetric **90-problem (`30 MI + 30 Clinical + 30 Cognitive`)** primary benchmark (`eeg.txt`) and the **114-problem** extended open scalp-EEG study (`eeg_114.txt`):

1. **`EyesOpenShut`** (UCI `264`, single-subject 117-second continuous recording sliced into 1-second windows, lacking multi-subject trial structure and subject-disjoint splits).
2. **`FeedbackButton`** (legacy archive problem with unresolved original acquisition provenance and missing participant ID mappings).

Both `EyesOpenShut` and `FeedbackButton` remain in `neuroverse.datasets._TABLE`, `neuroverse`, `neuroverse_paper`, and `neuroverse_open` (`excluded_archive`) so Rushbrooke et al. (2026) DMLR results remain 100% reproducible.

They are replaced in `STUDY_TAXONOMY` (`("Cognitive", "")`), `neuroverse_90` (`eeg.txt`), and `neuroverse_114` (`eeg_114.txt`) by two fully independent, open-access (`CC0-1.0`), multi-subject, multi-trial `500 Hz` cognitive/affective scalp-EEG datasets (`>= 450` samples/trial, compatible with all fixed-window CNNs and TSML/EEG pipelines) with verified participant IDs across all `TRAIN` and `TEST` cases:

| Problem | OpenNeuro Accession & Pin | Cohort & Lab | Channels & Native Rate | Window | Classes & Target | Split |
|---|---|---|---|---|---|---|
| **`IllusoryMovement`** | `ds003343` v2.0.1 (`699d281347c1b8c49352e3a08c64fcd1b2736c51`) | `N = 20` healthy adults (`sub-13..sub-34`), Schneider et al., CHUV / University of Lausanne, Switzerland | `16` g.tec 10-10 sensorimotor scalp EEG channels (`Fz..CP4`) @ `500 Hz` (`float64` uV) | `1,500` samples (`3.0 s`) | `2`: `illusory_movement` (`1`, wrist tendon vibration `82`) vs `sham_vibration` (`2`, bone sham vibration `62`) | Subject-disjoint `75/25` (`15 TRAIN` / `5 TEST`) |
| **`StylisedFaceEmotion`** | `ds004324` v1.0.0 (`84f272c4ef5d0db8e8ff6aaf72b7423420828d27`) | `N = 26` healthy adults (`sub-01..sub-26`), Barradas Chacon, Brunner & Wriessnegger, TU Graz, Austria | `28` Brain Products LiveAmp extended 10-20 scalp EEG channels (`Fp1..Fp2`) @ `500 Hz` (`float64` uV) | `450` samples (`0.90 s`) | `3`: `original_face` (`1`, `img/*`) vs `scrambled_face` (`2`, `sf/*`) vs `stylised_toon_face` (`3`, `toon/*`) emotional AffectNet RSVP faces | Subject-disjoint `75/25` (`19 TRAIN` / `7 TEST`) |

## Forensic Conversion Rules

### 1. `IllusoryMovement` (`ds003343` v2.0.1)
- **Upstream BDF Header Forensics**: All `59` raw `.bdf` files in `ds003343` v2.0.1 (`3` runs x `20` subjects, `sub-19` has `2` runs) were written by an upstream g.tec/MATLAB exporter with `ns = 20` signals (`16` EEG + `TRIG1, TRIG2, TRIG3, STATUS`, requiring `256 * 21 = 5,376` ASCII header bytes) after placing the `24`-bit binary data records at byte offset `header_bytes = 4608` (`256 * 18`). Consequently:
  1. `len(raw) - 4608 == n_records * 20 * 500 * 3` holds to the exact byte on every file.
  2. Bytes `[4608..5376]` overwrite only the first `768` payload bytes (`256` samples = `0.512 s` of Record `0`, Channel `0` `Fz`), whereas the first stimulation trial in every run begins at `~20-25 s` (`> 10,000` samples).
  3. Reading the `20`-signal ASCII header from `[0..5376]` and slicing binary records from `raw[4608:]` aligns **100% sample-for-sample** with the embedded hardware trigger channel `STATUS` (`ch 19`) at 1-based MATLAB sample index `start_sample = int(onset) - 1` (`STATUS[start_sample] == 82` for `illusion_start` and `62` for `sham_start`).
- **Safety Invariants Enforced on Every Trial**:
  - Assert `start_sample >= 500` (`>= 1.0 s`, strictly clear of the `256`-sample Record-0 header overwrite).
  - Assert hardware `STATUS` channel (`ch 19`) equals `int(event_value)` (`82` or `62`) at `start_sample` (or within `+/- 1` sample if a pulse edge straddles a sample tick, logging exact offset).
  - Extract `[start_sample, start_sample + 1500)` (`3.0 s` at native `500 Hz`, covering the complete `1 s` ramp-up + `1 s` plateau + `1 s` ramp-down vibration stimulus with zero inter-trial overlap since minimum inter-trial onset spacing is `4.022 s`).
  - Retain the `16` scalp EEG channels (`Fz, FC3, FC1, FCz, FC2, FC4, C3, C1, Cz, C2, C4, CP3, CP1, CPz, CP2, CP4`) in `float64` microvolts (`TRIG1..3` and `STATUS` excluded).

### 2. `StylisedFaceEmotion` (`ds004324` v1.0.0, `ToonFaces`)
- **Paper & Paradigm**: Barradas Chacon, Brunner & Wriessnegger (2023), *Stylized faces enhance ERP features used for the detection of emotional responses*, *Frontiers in Human Neuroscience* 17:1160800 (`DOI 10.3389/fnhum.2023.1160800`). Participants viewed `100` emotional human faces sampled from AffectNet under three balanced experimental transformations (`IMG` unaltered emotional faces, `SF` 3x3 grid-scrambled controls, `TOON` neural style-transfer cartoonified faces with exaggerated emotional features) in an RSVP memory/affect paradigm.
- **Channels, Units & Per-Trial Demeaning**: Retain the `28` Brain Products LiveAmp extended 10-20 scalp EEG channels (`Fp1..Fp2`, indices `0..27`) at native `500 Hz` in `float64` microvolts (`decode_edf` verified to `< 1e-11 uV` against MNE); exclude `EOGR, EOGU, EOGD, EOGL, ECG, GSR, x_dir, y_dir, z_dir, MkIdx`. Because the Brain Products LiveAmp recording is DC-coupled without hardware high-pass filtering (carrying standing electrode half-cell DC offsets up to `33,174 uV`), each extracted `(28, 450)` trial is per-channel demeaned in `float64` (`X - X.mean(axis=-1, keepdims=True)`), removing the static DC offset cleanly (`0` cases exceeding `1,000 uV`, `max |x| = 434.80 uV` TRAIN / `404.03 uV` TEST) with zero filter ringing, phase distortion, cross-trial temporal leakage, resampling, or rereferencing.
- **Block & Epochs**: Retain all clean stimulus-locked trials from active SAM affective-rating **Block 1** (`between 'block1' and 'block2'` in `_events.tsv`: `300` unique non-repeated presentations per participant = `100 IMG + 100 SF + 100 TOON`; `block2` and `block3` repeat the identical `300` stimuli without SAM ratings). Extract **`450` samples (`0.90 s` = `[0, 900 ms)` post-stimulus at `500 Hz`)**, capturing both the `160-200 ms` N170 and `300-600 ms` emotional Late Cortical Potential while guaranteeing **strictly zero inter-trial overlap** (`minimum SOA = 0.928 s` across all `26` subjects).

### 3. Storage, Participant ID Sidecars, and Verification
- Stage raw downloads in bounded batches under `C:/Data/EEGSources/CognitiveReplacements/<dataset>`, check `D:/Data/EEG` free space (`< 5 GB` free -> overflow cleanly to `C:/Data/EEG/<Name>`), emit `<Name>_id_TRAIN.txt` and `<Name>_id_TEST.txt` directly from `cases_train.tsv` and `cases_test.tsv` (`participant_id`, LF line endings) and lock them inside `<Name>_manifest.json`, run `verify_final`, and purge staged raw binaries and intermediate `.npz` caches.
