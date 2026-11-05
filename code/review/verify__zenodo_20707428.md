VERIFY: RESOLVED
P1-1 RESOLVED config f39c2bb7ec formats ["nirs"] + include_regex data/all_raw; bids/sub-01/nirs/sub-01_task-exp1_nirs.snirf dataTimeSeries 44591x98, all measurementList dataType 1 (CW amplitude, 49 pairs x 2 wl, not dOD x80); README line 23 names the preprocessed AEPO_001filt02 SNIRF/.mat as derived, not converted
P1-2 RESOLVED task_regex/run_regex in config; 202 SNIRF = task-exp1 71 / exp2 63 / exp3 68 (matches review counts), split files as run-N (e.g. sub-02_task-exp3_run-1/2); README line 51 events_note defines exp1/2/3
Gate: STATE gated_ok (2026-11-05T02:53:35Z), gate_report verdict GATE_OK, 53 subjects, 922 files, snapshot f39c2bb7ec. participants.tsv now age/sex/group (P2-3 also addressed).
