# Evidence report

**A Layered Methodology for Football Game-State Reconstruction and Analysis from a Single Tactical Camera**  

| Status | Claims |
|---|--:|
| ✅ EXTERNAL_VERIFIED | 15 |
| ✅ REPRODUCED | 244 |

| Claim | Where | Paper | Evidence | Status | Source |
|---|---|--:|--:|---|---|
| `abstract.37` | Abstract | 37 | 37 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.throughput_fps` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `abstract.24_9` | Abstract | 24.9 | 24.9 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `abstract.1_1` | Abstract | 1.1 | 1.1 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 2, row Full Baseline (n/a split) |
| `abstract.89_8` | Abstract | 89.8 | 89.8 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.player.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `abstract.87_1` | Abstract | 87.1 | 87.1 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `team.team.accuracy_when_known` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `abstract.95_0` | Abstract | 95.0 | 95.0 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `team.role.accuracy_when_known` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `abstract.76_3` | Abstract | 76.3 | 76.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.ours_acc`, x1 = `h.poss.2.ours_acc`, x2 = `h.poss.3.ours_acc`, x3 = `h.poss.J03WMX.ours_acc` |
| `abstract.44_3` | Abstract | 44.3 | 44.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.base_acc`, x1 = `h.poss.2.base_acc`, x2 = `h.poss.3.base_acc`, x3 = `h.poss.J03WMX.base_acc` |
| `abstract.0_797` | Abstract | 0.797 | 0.797 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s2_2.15` | 2.2 What a single tactical camera breaks | 15 | 15 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `homography.refit_interval_frames` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_1.105` | 3.1 Problem formulation | 105 | 105 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.length_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_1.68` | 3.1 Problem formulation | 68 | 68 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.width_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.3` | 3.4 Layer 1 — visual perception | 3 | 3 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.tiers` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.640` | 3.4 Layer 1 — visual perception | 640 | 640 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.tier.small.imgsz` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.960` | 3.4 Layer 1 — visual perception | 960 | 960 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.tier.large.imgsz` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.1280` | 3.4 Layer 1 — visual perception | 1280 | 1,280 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.tier.l_hr.imgsz` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.320` | 3.4 Layer 1 — visual perception | 320 | 320 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.det.rescue_crop_px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.32` | 3.4 Layer 1 — visual perception | 32 | 32 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.landmarks` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.0_40` | 3.4 Layer 1 — visual perception | 0.40 | 0.40 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.homography.keypoint_conf` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.15` | 3.4 Layer 1 — visual perception | 15 | 15 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `homography.refit_interval_frames` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.60` | 3.4 Layer 1 — visual perception | 60 | 60 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.team.warmup_frames` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.45` | 3.4 Layer 1 — visual perception | 45 | 45 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.team.lock_votes` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.60__2` | 3.4 Layer 1 — visual perception | 60 | 60 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.team.lock_window` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.6__2` | 3.4 Layer 1 — visual perception | 6 | 6 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.team.unlock_votes` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_4.12` | 3.4 Layer 1 — visual perception | 12 | 12 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.team.unlock_window` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_5.105` | 3.5 Layer 2 — match-state representation | 105 | 105 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.length_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_5.2_3` | 3.5 Layer 2 — match-state representation | 2.3 | 2.3 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.possession.r_dz` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s3_5.1_8` | 3.5 Layer 2 — match-state representation | 1.8 | 1.8 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `const.possession.r_pz` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s4.32` | 4 Datasets | 32 | 32 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.landmarks` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.32` | Table 2 | 32 | 32 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `pitch.landmarks` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.36750` | Table 2 | 36,750 | 36,750 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.frames` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.49` | Table 2 | 49 | 49 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.sequences` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.887` | Table 2 | 887 | 887 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.hold.N1.frames` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.10__2` | Table 2 | 10 | 10 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.sequences` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.101227` | Table 2 | 101,227 | 101,227 | ✅ REPRODUCED | `xg_artifact/2026-10-19T215032Z` · `xg.dataset.shots` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_2.3961` | Table 2 | 3,961 | 3,961 | ✅ REPRODUCED | `xg_artifact/2026-10-19T215032Z` · `xg.dataset.matches` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_1.37_1` | 5.1 Runtime | 37.1 | 37.1 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.throughput_fps` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `s5_1.27_0` | 5.1 Runtime | 27.0 | 27.0 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.ms_per_frame` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `s5_1.5_53` | 5.1 Runtime | 5.53 | 5.53 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.detector.fast.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.10_95` | Table 3 | 10.95 | 10.95 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.detect.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.6_50` | Table 3 | 6.50 | 6.50 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.track.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.1_45` | Table 3 | 1.45 | 1.45 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.pitch.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.1_00` | Table 3 | 1.00 | 1.00 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.teams.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.0_60` | Table 3 | 0.60 | 0.60 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.events.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.0_10` | Table 3 | 0.10 | 0.10 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.map.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.0_00` | Table 3 | 0.00 | 0.00 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.stage.draw.ms` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.20_60` | Table 3 | 20.60 | 20.60 | ✅ REPRODUCED | `detect + track + teams + events + pitch + map + draw` with detect = `h.rt.detect`, track = `h.rt.track`, teams = `h.rt.teams`, events = `h.rt.events`, pitch = `h.rt.pitch`, map = `h.rt.map`, draw = `h.rt.draw` |
| `table_3.6_38` | Table 3 | 6.38 | 6.38 | ✅ REPRODUCED | `whole - (detect + track + teams + events + pitch + map + draw)` with detect = `h.rt.detect`, track = `h.rt.track`, teams = `h.rt.teams`, events = `h.rt.events`, pitch = `h.rt.pitch`, map = `h.rt.map`, draw = `h.rt.draw`, whole = `h.rt.whole` |
| `table_3.37_1` | Table 3 | 37.1 | 37.1 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.throughput_fps` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `table_3.26_98` | Table 3 | 26.98 | 26.98 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.ms_per_frame` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `s5_1.6_38` | 5.1 Runtime | 6.38 | 6.38 | ✅ REPRODUCED | `whole - (detect + track + teams + events + pitch + map + draw)` with detect = `h.rt.detect`, track = `h.rt.track`, teams = `h.rt.teams`, events = `h.rt.events`, pitch = `h.rt.pitch`, map = `h.rt.map`, draw = `h.rt.draw`, whole = `h.rt.whole` |
| `s5_1.39_3` | 5.1 Runtime | 39.3 | 39.3 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.throughput_fps_to_last_frame` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `s5_1.25_5` | 5.1 Runtime | 25.5 | 25.5 | ✅ REPRODUCED | `runtime/2026-12-02T033017Z` · `runtime.engine.stats.ms_per_frame_to_last_frame` · commit `` · NVIDIA GeForce RTX 3050 Laptop GPU |
| `s5_1.19_90` | 5.1 Runtime | 19.90 | 19.90 | ✅ REPRODUCED | `detect + track + teams + pitch` with detect = `h.rt.detect`, track = `h.rt.track`, teams = `h.rt.teams`, pitch = `h.rt.pitch` |
| `s5_1.24_9` | 5.1 Runtime | 24.9 | 24.9 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_1.1_1` | 5.1 Runtime | 1.1 | 1.1 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 2, row Full Baseline (n/a split) |
| `s5_3_1.65_2` | 5.3.1 Detection | 65.2 | 65.2 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.ckpt.small.val.mAP50-95` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.90_7` | 5.3.1 Detection | 90.7 | 90.7 | ✅ REPRODUCED | `code_facts/2026-10-20T200444Z` · `detector.ckpt.small.val.mAP50` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.1_41` | 5.3.1 Detection | 1.41 | 1.41 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.box.width_ratio` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.1_12` | 5.3.1 Detection | 1.12 | 1.12 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.box.height_ratio` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.45_7` | 5.3.1 Detection | 45.7 | 45.7 | ✅ REPRODUCED | `teamtrack/2026-11-13T152504Z` · `tt.track.DetA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.57_5` | 5.3.1 Detection | 57.5 | 57.5 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.DetA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.62_8__2` | 5.3.1 Detection | 62.8 | 62.8 | ✅ REPRODUCED | `soccertrack_v2_subset/2026-11-13T153942Z` · `stv2s.track.DetA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_4.57_5` | Table 4 | 57.5 | 57.5 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.DetA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_4.62_8__2` | Table 4 | 62.8 | 62.8 | ✅ REPRODUCED | `soccertrack_v2_subset/2026-11-13T153942Z` · `stv2s.track.DetA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.464689` | 5.3.1 Detection | 464,689 | 464,689 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.objects.player` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.529105` | 5.3.1 Detection | 529,105 | 529,105 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.athletes` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.89_8` | 5.3.1 Detection | 89.8 | 89.8 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.player.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.78_1` | 5.3.1 Detection | 78.1 | 78.1 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.player.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.13_6` | 5.3.1 Detection | 13.6 | 13.6 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.recall.<16px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.29_2` | 5.3.1 Detection | 29.2 | 29.2 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.recall.<32px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.2_2` | 5.3.1 Detection | 2.2 | 2.2 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.precision.<16px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_1.59_3` | 5.3.1 Detection | 59.3 | 59.3 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.precision.<32px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.464689` | Table 5 | 464,689 | 464,689 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.objects.player` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.89_8` | Table 5 | 89.8 | 89.8 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.player.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.78_1` | Table 5 | 78.1 | 78.1 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.player.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.19459` | Table 5 | 19,459 | 19,459 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.objects.goalkeeper` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.90_2` | Table 5 | 90.2 | 90.2 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.goalkeeper.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.17_5` | Table 5 | 17.5 | 17.5 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.goalkeeper.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.44957` | Table 5 | 44,957 | 44,957 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.objects.referee` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.72_2` | Table 5 | 72.2 | 72.2 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.referee.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.43_3` | Table 5 | 43.3 | 43.3 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.per_class.referee.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.34129` | Table 5 | 34,129 | 34,129 | ✅ REPRODUCED | `gsr_data/2026-10-19T202915Z` · `gsr.objects.ball` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.52_2` | Table 5 | 52.2 | 52.2 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.pooled.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.25_3` | Table 5 | 25.3 | 25.3 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `detection.ball.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.37` | Table 5 | 37 | 37 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.gt.<8px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.0_0` | Table 5 | 0.0 | 0.0 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.precision.<8px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.0_0__2` | Table 5 | 0.0 | 0.0 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.recall.<8px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.5695` | Table 5 | 5,695 | 5,695 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.gt.<16px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.2_2` | Table 5 | 2.2 | 2.2 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.precision.<16px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.13_6` | Table 5 | 13.6 | 13.6 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.recall.<16px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.23911` | Table 5 | 23,911 | 23,911 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.gt.<32px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.59_3` | Table 5 | 59.3 | 59.3 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.precision.<32px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_5.29_2` | Table 5 | 29.2 | 29.2 | ✅ REPRODUCED | `gsr_ball_by_size/2026-11-15T210131Z` · `gsrb.recall.<32px` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.36_9` | 5.3.2 Tracking | 36.9 | 36.9 | ✅ REPRODUCED | `teamtrack/2026-11-13T152504Z` · `tt.track.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.48_0` | 5.3.2 Tracking | 48.0 | 48.0 | ✅ REPRODUCED | `teamtrack/2026-11-13T152504Z` · `tt.track.IDF1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.10_2` | 5.3.2 Tracking | 10.2 | 10.2 | ✅ REPRODUCED | `teamtrack/2026-11-13T152504Z` · `tt.runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.13_7` | 5.3.2 Tracking | 13.7 | 13.7 | ✅ REPRODUCED | `soccertrack_v2/2026-11-13T030914Z` · `stv2.runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.59_3` | Table 6 | 59.3 | 59.3 | ✅ EXTERNAL_VERIFIED | 2404.13868v1 — Table 5(a), row ByteTrack (TeamTrack soccer side view (fish-eye, full pitch) split) |
| `table_6.74_2` | Table 6 | 74.2 | 74.2 | ✅ EXTERNAL_VERIFIED | 2404.13868v1 — Table 5(a), row ByteTrack (TeamTrack soccer side view (fish-eye, full pitch) split) |
| `table_6.45_9` | Table 6 | 45.9 | 45.9 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.60_0` | Table 6 | 60.0 | 60.0 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.IDF1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.25_2` | Table 6 | 25.2 | 25.2 | ✅ REPRODUCED | `soccertrack_v2_subset/2026-11-13T153942Z` · `stv2s.track.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.24_9` | Table 6 | 24.9 | 24.9 | ✅ REPRODUCED | `soccertrack_v2_subset/2026-11-13T153942Z` · `stv2s.track.IDF1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.41_7` | Table 6 | 41.7 | 41.7 | ✅ REPRODUCED | `gsr_gshota/2026-10-20T074340Z` · `gshota.image_iou.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_6.52_4` | Table 6 | 52.4 | 52.4 | ✅ REPRODUCED | `gsr_gshota/2026-10-20T074340Z` · `gshota.image_iou.person.IDF1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.45_9` | 5.3.2 Tracking | 45.9 | 45.9 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.60_0` | 5.3.2 Tracking | 60.0 | 60.0 | ✅ REPRODUCED | `teamtrack_boxconv/2026-11-13T154357Z` · `ttc.track.IDF1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.59_3` | 5.3.2 Tracking | 59.3 | 59.3 | ✅ EXTERNAL_VERIFIED | 2404.13868v1 — Table 5(a), row ByteTrack (TeamTrack soccer side view (fish-eye, full pitch) split) |
| `s5_3_2.74_2` | 5.3.2 Tracking | 74.2 | 74.2 | ✅ EXTERNAL_VERIFIED | 2404.13868v1 — Table 5(a), row ByteTrack (TeamTrack soccer side view (fish-eye, full pitch) split) |
| `s5_3_2.1442` | 5.3.2 Tracking | 1,442 | 1,442 | ✅ REPRODUCED | `a / b` with a = `h.stv2.idsw`, b = `h.stv2.clips` |
| `s5_3_2.41_7` | 5.3.2 Tracking | 41.7 | 41.7 | ✅ REPRODUCED | `gsr_gshota/2026-10-20T074340Z` · `gshota.image_iou.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_2.1_1` | 5.3.2 Tracking | 1.1 | 1.1 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 2, row Full Baseline (n/a split) |
| `s5_3_2.24_9` | 5.3.2 Tracking | 24.9 | 24.9 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.3600` | 5.3.3 Field registration | 3,600 | 3,600 | ✅ REPRODUCED | `(frames_c1 * avail_c1) + (frames_c2 * avail_c2) + (frames_c3 * avail_c3) + (frames_c4 * avail_c4) + (frames_c5 * avail_c5)` with frames_c1 = `h.reg.frames.c1`, frames_c2 = `h.reg.frames.c2`, frames_c3 = `h.reg.frames.c3`, frames_c4 = `h.reg.frames.c4`, frames_c5 = `h.reg.frames.c5`, avail_c1 = `h.reg.avail.c1`, avail_c2 = `h.reg.avail.c2`, avail_c3 = `h.reg.avail.c3`, avail_c4 = `h.reg.avail.c4`, avail_c5 = `h.reg.avail.c5` |
| `s5_3_3.3600__2` | 5.3.3 Field registration | 3,600 | 3,600 | ✅ REPRODUCED | `(frames_c1) + (frames_c2) + (frames_c3) + (frames_c4) + (frames_c5)` with frames_c1 = `h.reg.frames.c1`, frames_c2 = `h.reg.frames.c2`, frames_c3 = `h.reg.frames.c3`, frames_c4 = `h.reg.frames.c4`, frames_c5 = `h.reg.frames.c5` |
| `s5_3_3.220` | 5.3.3 Field registration | 220 | 220 | ✅ REPRODUCED | `(att_c1 - few_c1 - fail_c1) + (att_c2 - few_c2 - fail_c2) + (att_c3 - few_c3 - fail_c3) + (att_c4 - few_c4 - fail_c4) + (att_c5 - few_c5 - fail_c5)` with att_c1 = `h.reg.att.c1`, att_c2 = `h.reg.att.c2`, att_c3 = `h.reg.att.c3`, att_c4 = `h.reg.att.c4`, att_c5 = `h.reg.att.c5`, few_c1 = `h.reg.few.c1`, few_c2 = `h.reg.few.c2`, few_c3 = `h.reg.few.c3`, few_c4 = `h.reg.few.c4`, few_c5 = `h.reg.few.c5`, fail_c1 = `h.reg.fail.c1`, fail_c2 = `h.reg.fail.c2`, fail_c3 = `h.reg.fail.c3`, fail_c4 = `h.reg.fail.c4`, fail_c5 = `h.reg.fail.c5` |
| `s5_3_3.250` | 5.3.3 Field registration | 250 | 250 | ✅ REPRODUCED | `(att_c1) + (att_c2) + (att_c3) + (att_c4) + (att_c5)` with att_c1 = `h.reg.att.c1`, att_c2 = `h.reg.att.c2`, att_c3 = `h.reg.att.c3`, att_c4 = `h.reg.att.c4`, att_c5 = `h.reg.att.c5` |
| `s5_3_3.93_8` | 5.3.3 Field registration | 93.8 | 93.8 | ✅ REPRODUCED | `100 * ((fresh_c1) + (fresh_c2) + (fresh_c3) + (fresh_c4) + (fresh_c5)) / 5` with fresh_c1 = `h.reg.fresh.c1`, fresh_c2 = `h.reg.fresh.c2`, fresh_c3 = `h.reg.fresh.c3`, fresh_c4 = `h.reg.fresh.c4`, fresh_c5 = `h.reg.fresh.c5` |
| `s5_3_3.0_37` | 5.3.3 Field registration | 0.37 | 0.37 | ✅ REPRODUCED | `homography_drift/2026-11-13T154133Z` · `hdrift.propagate.homography.fit_quality.held_out_reproj_median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_50` | 5.3.3 Field registration | 0.50 | 0.50 | ✅ REPRODUCED | `homography_drift/2026-11-13T154240Z` · `hdrift.propagate.homography.fit_quality.held_out_reproj_median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_20` | 5.3.3 Field registration | 0.20 | 0.20 | ✅ REPRODUCED | `homography_drift/2026-11-13T154240Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_36` | 5.3.3 Field registration | 0.36 | 0.36 | ✅ REPRODUCED | `homography_drift/2026-11-13T154133Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_25` | Table 7 | 0.25 | 0.25 | ✅ REPRODUCED | `homography_drift/2026-10-20T050456Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_30` | Table 7 | 0.30 | 0.30 | ✅ REPRODUCED | `homography_drift/2026-11-13T153937Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_21` | Table 7 | 0.21 | 0.21 | ✅ REPRODUCED | `homography_drift/2026-11-13T154038Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_36` | Table 7 | 0.36 | 0.36 | ✅ REPRODUCED | `homography_drift/2026-11-13T154133Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_20` | Table 7 | 0.20 | 0.20 | ✅ REPRODUCED | `homography_drift/2026-11-13T154240Z` · `hdrift.propagate.homography.stability.refit_frames.median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_22` | Table 7 | 0.22 | 0.22 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.hold.N1.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_78` | Table 7 | 0.78 | 0.78 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.hold.N15.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_7.0_34` | Table 7 | 0.34 | 0.34 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.propagate.N15.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_22` | 5.3.3 Field registration | 0.22 | 0.22 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.per_frame.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.192` | 5.3.3 Field registration | 192 | 192 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.wc14.nbjw.ms_per_frame` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_78` | 5.3.3 Field registration | 0.78 | 0.78 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.hold.N15.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_3.0_34` | 5.3.3 Field registration | 0.34 | 0.34 | ✅ REPRODUCED | `field_registration/2026-10-24T205232Z` · `reg.tswc.nbjw.propagate.N15.proj_err_m.median` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_4.93_4` | 5.3.4 Team colors | 93.4 | 93.4 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `team.team.coverage` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_4.87_1` | 5.3.4 Team colors | 87.1 | 87.1 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `team.team.accuracy_when_known` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_3_4.95_0` | 5.3.4 Team colors | 95.0 | 95.0 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `team.role.accuracy_when_known` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_8.99_0` | Table 8 | 99.0 | 99.0 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.ours.role`, b = `h.gsr.ours.only` |
| `table_8.95_6` | Table 8 | 95.6 | 95.6 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.base.role`, b = `h.gsr.base.only` |
| `table_8.92_4` | Table 8 | 92.4 | 92.4 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.ours.team`, b = `h.gsr.ours.only` |
| `table_8.86_8` | Table 8 | 86.8 | 86.8 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.base.team`, b = `h.gsr.base.only` |
| `s5_3_4.99_0` | 5.3.4 Team colors | 99.0 | 99.0 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.ours.role`, b = `h.gsr.ours.only` |
| `s5_3_4.95_6` | 5.3.4 Team colors | 95.6 | 95.6 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.base.role`, b = `h.gsr.base.only` |
| `s5_3_4.92_4` | 5.3.4 Team colors | 92.4 | 92.4 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.ours.team`, b = `h.gsr.ours.only` |
| `s5_3_4.86_8` | 5.3.4 Team colors | 86.8 | 86.8 | ✅ REPRODUCED | `100 * a / b` with a = `h.gsr.base.team`, b = `h.gsr.base.only` |
| `table_9.42_65` | Table 9 | 42.65 | 42.65 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗ (test split) |
| `table_9.46_2` | Table 9 | 46.2 | 46.2 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_only.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_9.40_76` | Table 9 | 40.76 | 40.76 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✓ Team ✗ Jersey ✗ (test split) |
| `table_9.45_1` | Table 9 | 45.1 | 45.1 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_role.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_9.37_03` | Table 9 | 37.03 | 37.03 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✗ Team ✓ Jersey ✗ (test split) |
| `table_9.39_5` | Table 9 | 39.5 | 39.5 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_team.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_9.99_5` | Table 9 | 99.5 | 99.5 | ✅ REPRODUCED | `gsr_perception/2026-11-18T210354Z` · `projection.frames_with_homography_rate` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_9.0_67` | Table 9 | 0.67 | 0.67 | ✅ REPRODUCED | `gsr_perception/2026-11-18T210354Z` · `projection.athlete_error_median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_1.99_5` | 5.4.1 Athlete positions | 99.5 | 99.5 | ✅ REPRODUCED | `gsr_perception/2026-11-18T210354Z` · `projection.frames_with_homography_rate` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_1.46_2` | 5.4.1 Athlete positions | 46.2 | 46.2 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_only.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_1.42_65` | 5.4.1 Athlete positions | 42.65 | 42.65 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗ (test split) |
| `s5_4_1.45_1` | 5.4.1 Athlete positions | 45.1 | 45.1 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_role.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_1.39_5` | 5.4.1 Athlete positions | 39.5 | 39.5 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_team.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_1.40_76` | 5.4.1 Athlete positions | 40.76 | 40.76 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✓ Team ✗ Jersey ✗ (test split) |
| `s5_4_1.37_03` | 5.4.1 Athlete positions | 37.03 | 37.03 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✗ Team ✓ Jersey ✗ (test split) |
| `s5_4_1.0_67` | 5.4.1 Athlete positions | 0.67 | 0.67 | ✅ REPRODUCED | `gsr_perception/2026-11-18T210354Z` · `projection.athlete_error_median_m` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.75_5` | Table 10 | 75.5 | 75.5 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_1.possession.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.42_7` | Table 10 | 42.7 | 42.7 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_1.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.3_56` | Table 10 | 3.56 | 3.56 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_1.possession.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.1_73` | Table 10 | 1.73 | 1.73 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_1.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.92_9` | Table 10 | 92.9 | 92.9 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_1.possession.per_state.dead.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.78_2` | Table 10 | 78.2 | 78.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_2.possession.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.43_6` | Table 10 | 43.6 | 43.6 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_2.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.0_73` | Table 10 | 0.73 | 0.73 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_2.possession.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.0_23` | Table 10 | 0.23 | 0.23 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_2.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.96_5` | Table 10 | 96.5 | 96.5 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_2.possession.per_state.dead.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.74_7` | Table 10 | 74.7 | 74.7 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_3.possession.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.50_2` | Table 10 | 50.2 | 50.2 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_3.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.1_68` | Table 10 | 1.68 | 1.68 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_3.possession.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.1_92` | Table 10 | 1.92 | 1.92 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.metrica_Sample_Game_3.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.95_9` | Table 10 | 95.9 | 95.9 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.metrica_Sample_Game_3.possession.per_state.dead.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.76_8` | Table 10 | 76.8 | 76.8 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.sportec_Sportec_J03WMX.possession.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.40_9` | Table 10 | 40.9 | 40.9 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.sportec_Sportec_J03WMX.frame_accuracy` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.0_36` | Table 10 | 0.36 | 0.36 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.sportec_Sportec_J03WMX.possession.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.4_25` | Table 10 | 4.25 | 4.25 | ✅ REPRODUCED | `possession_baseline/2026-11-18T215835Z` · `posb.sportec_Sportec_J03WMX.share_error_pp` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_10.97_1` | Table 10 | 97.1 | 97.1 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `suite.sportec_Sportec_J03WMX.possession.per_state.dead.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_4_2.76_3` | 5.4.2 Possession | 76.3 | 76.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.ours_acc`, x1 = `h.poss.2.ours_acc`, x2 = `h.poss.3.ours_acc`, x3 = `h.poss.J03WMX.ours_acc` |
| `s5_4_2.44_3` | 5.4.2 Possession | 44.3 | 44.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.base_acc`, x1 = `h.poss.2.base_acc`, x2 = `h.poss.3.base_acc`, x3 = `h.poss.J03WMX.base_acc` |
| `s5_4_2.95_6` | 5.4.2 Possession | 95.6 | 95.6 | ✅ REPRODUCED | `(x0 + x1 + x2 + x3) / 4` with x0 = `h.poss.1.dead_f1`, x1 = `h.poss.2.dead_f1`, x2 = `h.poss.3.dead_f1`, x3 = `h.poss.J03WMX.dead_f1` |
| `s5_4_2.1_6` | 5.4.2 Possession | 1.6 | 1.6 | ✅ REPRODUCED | `(x0 + x1 + x2 + x3) / 4` with x0 = `h.poss.1.ours_share`, x1 = `h.poss.2.ours_share`, x2 = `h.poss.3.ours_share`, x3 = `h.poss.J03WMX.ours_share` |
| `s5_4_2.2_0` | 5.4.2 Possession | 2.0 | 2.0 | ✅ REPRODUCED | `(x0 + x1 + x2 + x3) / 4` with x0 = `h.poss.1.base_share`, x1 = `h.poss.2.base_share`, x2 = `h.poss.3.base_share`, x3 = `h.poss.J03WMX.base_share` |
| `s5_5_1.3738` | 5.5.1 Events and statistics | 3,738 | 3,738 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.passlike.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.68` | 5.5.1 Events and statistics | 68 | 68 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.shot.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.73_3` | Table 11 | 73.3 | 73.3 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.passlike.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.68_9` | Table 11 | 68.9 | 68.9 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.passlike.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.71_0` | Table 11 | 71.0 | 71.0 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.passlike.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.54_5` | Table 11 | 54.5 | 54.5 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.shot.precision` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.61_8` | Table 11 | 61.8 | 61.8 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.shot.recall` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_11.57_9` | Table 11 | 57.9 | 57.9 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.shot.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.57_9` | 5.5.1 Events and statistics | 57.9 | 57.9 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.shot.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.71_0` | 5.5.1 Events and statistics | 71.0 | 71.0 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.pass.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.71_0__2` | 5.5.1 Events and statistics | 71.0 | 71.0 | ✅ REPRODUCED | `metrica_protocol/2026-11-18T213421Z` · `mp.pass.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.77_8` | 5.5.1 Events and statistics | 77.8 | 77.8 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.pass.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.96_2` | 5.5.1 Events and statistics | 96.2 | 96.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.corner.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.92_0` | 5.5.1 Events and statistics | 92.0 | 92.0 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.throw_in.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_1.94_1` | 5.5.1 Events and statistics | 94.1 | 94.1 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.kickoff.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.3585` | Table 12 | 3,585 | 3,585 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.pass.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.77_8` | Table 12 | 77.8 | 77.8 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.pass.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.883` | Table 12 | 883 | 883 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.pass.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.65_2` | Table 12 | 65.2 | 65.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.pass.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.68` | Table 12 | 68 | 68 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.shot.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.60_7` | Table 12 | 60.7 | 60.7 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.shot.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.20` | Table 12 | 20 | 20 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.shot.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.39_1` | Table 12 | 39.1 | 39.1 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.shot.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.44` | Table 12 | 44 | 44 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.cross.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.23_3` | Table 12 | 23.3 | 23.3 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.cross.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.434` | Table 12 | 434 | 434 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.interception.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.22_3` | Table 12 | 22.3 | 22.3 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.interception.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.26` | Table 12 | 26 | 26 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.corner.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.96_2` | Table 12 | 96.2 | 96.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.corner.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.10` | Table 12 | 10 | 10 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.corner.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.95_2` | Table 12 | 95.2 | 95.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.corner.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.109` | Table 12 | 109 | 109 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.throw_in.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.92_0` | Table 12 | 92.0 | 92.0 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.throw_in.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.52` | Table 12 | 52 | 52 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.throw_in.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.76_2` | Table 12 | 76.2 | 76.2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.throw_in.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.33` | Table 12 | 33 | 33 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.goal_kick.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.71_7` | Table 12 | 71.7 | 71.7 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.goal_kick.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.14` | Table 12 | 14 | 14 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.goal_kick.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.34_5` | Table 12 | 34.5 | 34.5 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.goal_kick.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.89` | Table 12 | 89 | 89 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.free_kick.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.79_4` | Table 12 | 79.4 | 79.4 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.free_kick.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.20__2` | Table 12 | 20 | 20 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.free_kick.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.53_7` | Table 12 | 53.7 | 53.7 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.free_kick.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.17` | Table 12 | 17 | 17 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.kickoff.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.94_1` | Table 12 | 94.1 | 94.1 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.kickoff.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.5` | Table 12 | 5 | 5 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.kickoff.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.80_0` | Table 12 | 80.0 | 80.0 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.kickoff.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.11` | Table 12 | 11 | 11 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.goal.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.90_0` | Table 12 | 90.0 | 90.0 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.metrica.pooled.goal.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.2` | Table 12 | 2 | 2 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.goal.gt` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_12.66_7` | Table 12 | 66.7 | 66.7 | ✅ REPRODUCED | `metrica_events/2026-11-18T213957Z` · `events.sportec.pooled.goal.f1` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.14298` | 5.5.2 Expected values | 14,298 | 14,298 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.test_shots` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_741` | Table 13 | 0.741 | 0.741 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.baseline_dist_angle.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_287` | Table 13 | 0.287 | 0.287 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.baseline_dist_angle.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_805` | Table 13 | 0.805 | 0.805 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.statsbomb.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_260` | Table 13 | 0.260 | 0.260 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.statsbomb.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_797` | Table 13 | 0.797 | 0.797 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `table_13.0_263` | Table 13 | 0.263 | 0.263 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_797` | 5.5.2 Expected values | 0.797 | 0.797 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_263` | 5.5.2 Expected values | 0.263 | 0.263 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_805` | 5.5.2 Expected values | 0.805 | 0.805 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.statsbomb.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_260` | 5.5.2 Expected values | 0.260 | 0.260 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.statsbomb.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_741` | 5.5.2 Expected values | 0.741 | 0.741 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.baseline_dist_angle.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s5_5_2.0_287` | 5.5.2 Expected values | 0.287 | 0.287 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.baseline_dist_angle.log_loss` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s6.24_9` | 6 Conclusion | 24.9 | 24.9 | ✅ REPRODUCED | `gsr_perception/2026-10-24T195045Z` · `runner.fps` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s6.1_1` | 6 Conclusion | 1.1 | 1.1 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 2, row Full Baseline (n/a split) |
| `s6.46_2` | 6 Conclusion | 46.2 | 46.2 | ✅ REPRODUCED | `gsr_gshota/2026-11-18T214717Z` · `gshota.pitch_only.person.HOTA` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s6.42_65` | 6 Conclusion | 42.65 | 42.65 | ✅ EXTERNAL_VERIFIED | 2404.11335v1 — Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗ (test split) |
| `s6.76_3` | 6 Conclusion | 76.3 | 76.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.ours_acc`, x1 = `h.poss.2.ours_acc`, x2 = `h.poss.3.ours_acc`, x3 = `h.poss.J03WMX.ours_acc` |
| `s6.44_3` | 6 Conclusion | 44.3 | 44.3 | ✅ REPRODUCED | `(x0 * f0 + x1 * f1 + x2 * f2 + x3 * f3) / (f0 + f1 + f2 + f3)` with f0 = `h.poss.1.frames`, f1 = `h.poss.2.frames`, f2 = `h.poss.3.frames`, f3 = `h.poss.J03WMX.frames`, x0 = `h.poss.1.base_acc`, x1 = `h.poss.2.base_acc`, x2 = `h.poss.3.base_acc`, x3 = `h.poss.J03WMX.base_acc` |
| `s6.0_797` | 6 Conclusion | 0.797 | 0.797 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.ours.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |
| `s6.0_805` | 6 Conclusion | 0.805 | 0.805 | ✅ REPRODUCED | `xg_analysis/2026-10-20T050704Z` · `xga.statsbomb.auc` · commit `ea5b40f7` (dirty tree) · NVIDIA GeForce RTX 4080 Laptop GPU |

Regenerate: `python -m evidence verify --paper 1` · reproduce everything: `python -m evidence reproduce --paper 1` · check tampering: `python -m evidence ledger`
