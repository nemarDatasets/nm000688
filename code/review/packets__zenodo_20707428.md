# Review packet: zenodo_20707428

- cid: zenodo:20707428 | family: snirf | census format: nirs; snirf | device: unknown | licence: CC-BY-NC-4.0 | census hours 211.07 | census participants 53
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/zenodo_20707428/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/f39c2bb7ec/scripts/fnirs_bids (commit f39c2bb7ec)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/f39c2bb7ec/scripts/fnirs_bids/configs/zenodo_20707428.json

## Gate report
```json
{
 "id": "zenodo_20707428",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 4720,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 4242,
   "warning:JSON_KEY_RECOMMENDED": 478
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 202,
  "ok": 202,
  "data_exact": 202,
  "n_times_ok": 202,
  "time_equal": 202,
  "mne_ok": 202
 },
 "events": {
  "expected": 8160,
  "tsv": 8160,
  "src_stim_rows": 8160,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 922,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 922,
 "bytes": 6678000892,
 "subjects": 53,
 "hours": 211.067,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirs; formats seen {'nirs': 202, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 202; ok 202; fail 0; subjects 53 (census measured 53); hours 211.067; subject rules {'auto:folder': 202}
- errors: 0
- first and last recordings (of 202):
  - {"bids": "sub-01/nirs/sub-01_task-exp1_nirs.snirf", "n_times_src": 44591, "n_times_out": 44591, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 86, "events_tsv": 86, "events_from": "reader_stim", "fs": 11.0, "duration_s": 4053.73, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-01/nirs/sub-01_task-exp2_nirs.snirf", "n_times_src": 62096, "n_times_out": 62096, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 38, "events_tsv": 38, "events_from": "reader_stim", "fs": 11.0, "duration_s": 5645.09, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-01/nirs/sub-01_task-exp3_nirs.snirf", "n_times_src": 64172, "n_times_out": 64172, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 27, "events_tsv": 27, "events_from": "reader_stim", "fs": 11.0, "duration_s": 5833.82, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-09/nirs/sub-09_task-exp2_nirs.snirf", "n_times_src": 45900, "n_times_out": 45900, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 47, "events_tsv": 47, "events_from": "reader_stim", "fs": 11.0, "duration_s": 4172.73, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
  - {"bids": "sub-09/nirs/sub-09_task-exp3_nirs.snirf", "n_times_src": 80929, "n_times_out": 80929, "n_ch_src": 98, "data_exact": true, "time_equal": true, "events_src": 29, "events_tsv": 29, "events_from": "reader_stim", "fs": 11.0, "duration_s": 7357.18, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted"], "types": {"NIRSCWAMPLITUDE": 98}}
- aggregates over recordings: {'data_exact': 202, 'time_equal': 202, 'mne_ok': 202, 'optodes_differ_from_first_run': 0, 'pos_dim_2': 202, 'events_from_reader_stim': 202}

## Tree (top level + first subject; tree total 922 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- sub-19
- sub-20

## dataset_description.json
```
{
  "Name": "mENACT v1.0.0 — Open neurophysiological and behavioral data (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-NC-4.0",
  "Authors": [
    "Li, Ming",
    "Liu, Sihan",
    "Wu, Yuhong",
    "Huang, Minzhi",
    "Zhang, Dan"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.5281/zenodo.20707429",
    "https://zenodo.org/doi/10.5281/zenodo.20707428"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "f39c2bb7ec",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.5281/zenodo.20707429",
      "URL": "https://zenodo.org/doi/10.5281/zenodo.20707428"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id	age	sex	group
sub-01	22	male	amateur
sub-02	36	male	general
sub-03	25	male	professional
sub-04	24	female	amateur
sub-05	23	female	amateur
sub-06	34	male	professional
sub-07	38	female	professional
sub-08	21	male	amateur
sub-09	30	male	general
sub-10	28	female	professional
sub-11	39	male	amateur
sub-12	23	female	amateur
sub-13	30	male	professional
sub-14	22	female	amateur
sub-15	32	female	professional
sub-16	44	male	professional
sub-17	36	male	professional
sub-18	23	female	professional
sub-19	24	male	professional
sub-20	52	female	general
sub-21	28	male	professional
sub-22	21	male	general
sub-23	23	female	amateur
sub-24	24	female	professional
sub-25	24	female	amateur
sub-26	27	male	amateur
sub-27	19	female	amateur
sub-28	26	male	professional
sub-29	27	male	professional
sub-30	31	female	professional
sub-31	25	female	professional
sub-32	27	female	general
sub-33	35	male	professional
sub-34	27	male	amateur
sub-35	24	male	general
sub-36	24	female	general
sub-37	21	male	amateur
sub-38	25	female	general
sub-39	28	female	general
sub-40	22	female	amateur
sub-41	24	female	professional
sub-42	27	female	professional
sub-43	23	male	amateur
sub-44	22	male	general
sub-45	29	female	general
sub-46	25	female	general
sub-47	25	female	general
sub-48	24	female	general
sub-49	23	male	general
sub-50	29	male	general
sub-51	26	male	general
sub-52	23	male	general
sub-53	22	male	general

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "age": {
    "Description": "Age as given in the source (participants.tsv, or the recording file header)",
    "Units": "year"
  },
  "sex": {
    "Description": "Sex as given in the source"
  },
  "group": {
    "Description": "Group as given in the source"
  }
}

```
## README
```
# mENACT v1.0.0 — Open neurophysiological and behavioral data (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

mENACT (Multimodal Expression-centered Neurophysiological Affective Computing Tasks) v1.0.0: open neurophysiological and behavioral data for N=53 native Mandarin Chinese-speaking participants. Three within-subject tasks — Passive Perception (video viewing), Spontaneous Production (personal [...]

## Source

- Repository: zenodo (zenodo:20707428)
- Dataset DOI: https://doi.org/10.5281/zenodo.20707429
- URL: https://zenodo.org/doi/10.5281/zenodo.20707428
- Creators (repository metadata): Li, Ming; Liu, Sihan; Wu, Yuhong; Huang, Minzhi; Zhang, Dan
- Publication year: 2026
- Licence stated by the source: CC-BY-NC-4.0 (https://creativecommons.org/licenses/by-nc/4.0/legalcode)

## Contents of this copy

- Recordings converted: 202 of 202 selected (nirs files in the release); subjects: 53; total duration: 211.067 h.
- fNIRS recording files found by the census, by format: {'nirs': 202}. Only the nirs files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'csv': 538, 'png': 443, 'snirf': 202, 'mat': 159, '': 2}. They stay available from the source repository.
- The release also holds preprocessed fNIRS (data/fnirs_signals/AEPO_001filt02: continuousDOD_exp*.snirf and trialsDC_exp*.mat, Homer3 AEPO artifact correction and 0.01-0.2 Hz band-pass, pruned channels), behavioural rating/math CSV files, trait questionnaires and quality images; these derived or non-fNIRS files are not converted. Participant video is distributed separately under restricted access and is not part of this release.
- Tasks (BIDS task labels): exp1, exp2, exp3.
- Wavelengths (census, nm): 730; 850.
- Signal type: raw CW light intensity (Homer .nirs d), 730/850 nm
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 19796}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 53 converted subjects. Columns age, sex, group come from the source participants.tsv or the recording file headers (53 subjects).
- age, sex and group come from data/all_raw/subject_info.csv of the release (group: professional, amateur or general/non-actor; source README). Depression, income and experience columns are not copied.

## Conversion

- Homer .nirs files (MATLAB) were written to SNIRF 1.1: raw intensity `d` -> dataTimeSeries (dataType 1), `t` -> time, SD.MeasList -> measurementList, SD.Lambda -> wavelengths, SD.SrcPos/DetPos -> probe positions when non-zero, `s` onsets -> stim groups (CondNames when present). Durations are not stored in Homer `s`, so events.tsv duration is n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 202 of 202 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: Homer .nirs MATLAB v5; aux channels in the source (.nirs aux) are not converted.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (c) 2D layout only.

## Events

- 8160 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Task labels follow the source file names: task-exp1 = Experiment 1, Passive Perception (video clip viewing); task-exp2 = Experiment 2, Spontaneous Production (personal narrative); task-exp3 = Experiment 3, Deliberate Performance (scripted enactment) (source README). Files split in parts (exp1_1, exp1_2, ...) are runs. trial_type is the numeric stimulus column of the .nirs s matrix; the release README does not define the codes.
- Condition labels found by the census: 1; 10; 11; 12; 13; 14; 15; 16; 17; 18; 19; 2.

## Known gaps

- no associated paper identified.
- no associated paper identified.


```
## sample sub-01/nirs/sub-01_task-exp1_nirs.json
```
{
  "TaskName": "exp1",
  "SamplingFrequency": 11.0,
  "NIRSChannelCount": 98,
  "NIRSSourceOptodeCount": 19,
  "NIRSDetectorOptodeCount": 16,
  "RecordingDuration": 4053.73,
  "RecordingType": "continuous"
}

```
## sample sub-01/nirs/sub-01_task-exp1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 730	NIRSCWAMPLITUDE	S1	D1	730.0	n/a	good
S1_D2 730	NIRSCWAMPLITUDE	S1	D2	730.0	n/a	good
S2_D1 730	NIRSCWAMPLITUDE	S2	D1	730.0	n/a	good
S2_D2 730	NIRSCWAMPLITUDE	S2	D2	730.0	n/a	good
S2_D3 730	NIRSCWAMPLITUDE	S2	D3	730.0	n/a	good
S3_D2 730	NIRSCWAMPLITUDE	S3	D2	730.0	n/a	good
S3_D3 730	NIRSCWAMPLITUDE	S3	D3	730.0	n/a	good
S3_D4 730	NIRSCWAMPLITUDE	S3	D4	730.0	n/a	good
S4_D5 730	NIRSCWAMPLITUDE	S4	D5	730.0	n/a	good
S5_D4 730	NIRSCWAMPLITUDE	S5	D4	730.0	n/a	good
S5_D6 730	NIRSCWAMPLITUDE	S5	D6	730.0	n/a	good
S6_D3 730	NIRSCWAMPLITUDE	S6	D3	730.0	n/a	good
S6_D4 730	NIRSCWAMPLITUDE	S6	D4	730.0	n/a	good
S6_D7 730	NIRSCWAMPLITUDE	S6	D7	730.0	n/a	good
S7_D5 730	NIRSCWAMPLITUDE	S7	D5	730.0	n/a	good
S7_D8 730	NIRSCWAMPLITUDE	S7	D8	730.0	n/a	good
S8_D4 730	NIRSCWAMPLITUDE	S8	D4	730.0	n/a	good
S8_D6 730	NIRSCWAMPLITUDE	S8	D6	730.0	n/a	good
S8_D7 730	NIRSCWAMPLITUDE	S8	D7	730.0	n/a	good
S8_D9 730	NIRSCWAMPLITUDE	S8	D9	730.0	n/a	good
S9_D5 730	NIRSCWAMPLITUDE	S9	D5	730.0	n/a	good
S9_D8 730	NIRSCWAMPLITUDE	S9	D8	730.0	n/a	good
S9_D10 730	NIRSCWAMPLITUDE	S9	D10	730.0	n/a	good
S10_D6 730	NIRSCWAMPLITUDE	S10	D6	730.0	n/a	good
S10_D9 730	NIRSCWAMPLITUDE	S10	D9	730.0	n/a	good
S10_D11 730	NIRSCWAMPLITUDE	S10	D11	730.0	n/a	good
S11_D7 730	NIRSCWAMPLITUDE	S11	D7	730.0	n/a	good
S11_D9 730	NIRSCWAMPLITUDE	S11	D9	730.0	n/a	good
S11_D12 730	NIRSCWAMPLITUDE	S11	D12	730.0	n/a	good
S12_D8 730	NIRSCWAMPLITUDE	S12	D8	730.0	n/a	good
S12_D10 730	
```
## sample sub-01/nirs/sub-01_task-exp1_events.tsv
```
onset	duration	trial_type	value
306.8181818	n/a	condition_48	1.0
681.4545455	n/a	condition_10	1.0
681.7272727	n/a	condition_51	1.0
728.7272727	n/a	condition_52	1.0
776.0	n/a	condition_6	1.0
776.0909091	n/a	condition_51	1.0
866.3636364	n/a	condition_52	1.0
913.0909091	n/a	condition_7	1.0
913.2727273	n/a	condition_51	1.0
969.7272727	n/a	condition_52	1.0
1010.636364	n/a	condition_1	1.0
1010.818182	n/a	condition_51	1.0
1089.818182	n/a	condition_52	1.0
1181.454545	n/a	condition_14	1.0
1181.636364	n/a	condition_51	1.0
1221.636364	n/a	condition_52	1.0
1257.727273	n/a	condition_16	1.0
1258.0	n/a	condition_51	1.0
1302.727273	n/a	condition_52	1.0
1342.0	n/a	condition_15	1.0
1342.181818	n/a	condition_51	1.0
1379.454545	n/a	condition_52	1.0
1410.636364	n/a	condition_13	1.0
1410.818182	n/a	condition_51	1.0
1446.090909	n/a	condition_52	1.0
1523.454545	n/a	condition_18	1.0
1523.818182	n/a	condition_51	1.0
1592.545455	n/a	condition_52	1.0
1624.727273	n/a	condition_28	1.0
1624.909091	n/a	condition_51	1.0
1703.818182	n/a	condition_52	1.0
1740.272727	n/a	condition_20	1.0
1740.545455	n/a	condition_51	1.0
1870.0	n/a	condition_52	1.0
1906.181818	n/a	condition_23	1.0
1906.454545	n/a	condition_51	1.0
1940.545455	n/a	condition_52	1.0
2028.545455	n/a	condition_27	1.0
2028.909091	n/a	condition_51	1.0
2082.0	n/a	condition_52	1.0
2119.090909	n/a	condition_19	1.0
2119.272727	n/a	condition_51	1.0
2192.636364	n/a	condition_52	1.0
2230.363636	n/a	condition_24	1.0
2230.545455	n/a	condition_51	1.0
2267.818182	
```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	5.0	10.0	n/a	n/a	n/a	n/a
S2	source	8.0	7.0	n/a	n/a	n/a	n/a
S3	source	11.0	10.0	n/a	n/a	n/a	n/a
S4	source	14.0	30.0	n/a	n/a	n/a	n/a
S5	source	14.0	13.0	n/a	n/a	n/a	n/a
S6	source	14.0	7.0	n/a	n/a	n/a	n/a
S7	source	17.0	33.0	n/a	n/a	n/a	n/a
S8	source	17.0	10.0	n/a	n/a	n/a	n/a
S9	source	20.0	30.0	n/a	n/a	n/a	n/a
S10	source	20.0	13.0	n/a	n/a	n/a	n/a
S11	source	20.0	7.0	n/a	n/a	n/a	n/a
S12	source	23.0	33.0	n/a	n/a	n/a	n/a
S13	source	23.0	10.0	n/a	n/a	n/a	n/a
S14	source	26.0	30.0	n/a	n/a	n/a	n/a
S15	source	26.0	13.0	n/a	n/a	n/a	n/a
S16	source	26.0	7.0	n/a	n/a	n/a	n/a
S17	source	29.0	10.0	n/a	n/a	n/a	n/a
S18	source	32.0	7.0	n/a	n/a	n/a	n/a
S19	source	35.0	10.0	n/a	n/a	n/a	n/a
D1	detector	5.0	7.0	n/a	n/a	n/a	n/a
D2	detector	8.0	10.0	n/a	n/a	n/a	n/a
D3	detector	11.0	7.0	n/a	n/a	n/a	n/a
D4	detector	14.0	10.0	n/a	n/a	n/a	n/a
D5	detector	17.0	30.0	n/a	n/a	n/a	n/a
D6	detector	17.0	13.0	n/a	n/a	n/a	n/a
D7	detector	17.0	7.0	n/a	n/a	n/a	n/a
D8	detector	20.0	33.0	n/a	n/a	n/a	n/a
D9	detector	20.0	10.0	n/a	n/a	n/a	n/a
D10	detector	23.0	30.0	n/a	n/a	n/a	n/a
D11	detector	23.0	13.0	n/a	n/a	n/a	n/a
D12	detector	23.0	7.0	n/a	n/a	n/a	n/a
D13	detector	26.0	10.0	n/a	n/a	n/a	n/a
D14	detector	29.0	7.0	n/a	n/a	n/a	n/a
D15	detector	32.0	10.0	n/a	n/a	n/a	n/a
D16	detector	35.0	7.0	n/a	n/a	n/a	n/a

```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "Only a flat 2-D probe layout (x, y; z absent or 0) is stored in the source file; z is n/a. These are layout coordinates, not anatomical positions, so no unit is given."
}

```
