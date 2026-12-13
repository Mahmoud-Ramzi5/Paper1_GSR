# Evidence map

Every number printed in the paper (reference, section, figure and table numbers excluded), where it is printed, and the recorded run behind it.

**365 numbers. 244 reproduced by a recorded run, 15 quoted from another paper and checked in its PDF, 0 different, 106 not linked.**

*Not linked* = no recorded metric is tied to that number: design settings (for example image sizes), dataset sizes taken from the datasets' own documentation, and results quoted from other papers that the paper cites directly. They are listed so that nothing is hidden.

`run` is a folder of [evidence/store/runs](evidence/store/runs).

## Abstract

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 37 | The chain runs at 37 frames per second on an RTX | REPRODUCED | `runtime.engine.stats.throughput_fps` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 24.9 | on an RTX 3050 laptop graphics card, and at 24.9 (RTX 4080) on the broadcast | REPRODUCED | `runner.fps` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 1.1 | game-state reconstruction baseline runs at 1.1; it detects players with | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 2, row Full Baseline) |  |
| 89.8 | runs at 1.1; it detects players with 89.8% precision, assigns teams | REPRODUCED | `detection.per_class.player.precision` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 87.1 | with 89.8% precision, assigns teams with 87.1% accuracy and roles with | REPRODUCED | `team.team.accuracy_when_known` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 95.0 | teams with 87.1% accuracy and roles with 95.0% accuracy, gives the correct | REPRODUCED | `team.role.accuracy_when_known` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 76.3 | gives the correct possession state in 76.3% of the frames of four | REPRODUCED | computed from metrica_events/2026-11-18T213957Z, possession_baseline/2026-11-18T215835Z |  |
| 44.3 | 76.3% of the frames of four matches against 44.3% for a nearest-player rule, | REPRODUCED | computed from possession_baseline/2026-11-18T215835Z |  |
| 0.797 | receiver operating characteristic curve of 0.797. | REPRODUCED | `xga.ours.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |

## Fig 2 caption

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 60 | with the path of each identity over the last 60 frames (b), team assignment | not linked |  |  |

## 2.1 Game-state reconstruction

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 0 | The score lies between 0 and 100. | not linked |  |  |
| 100 | The score lies between 0 and 100. | not linked |  |  |

## 2.2 What a single tactical camera breaks

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 45 | separate identities, when a player is about 45 pixels tall in the | not linked |  |  |
| 15 | The methodology refits the matrix every 15 frames, carries it between | REPRODUCED | `homography.refit_interval_frames` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |

## Table 1

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 45 | identities (re-identification) players about 45 pixels tall; team-mates in | not linked |  |  |
| 15 | a carried matrix grows stale refit every 15 frames, propagation with | not linked |  |  |

## 3.1 Problem formulation

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 105 | Pitch coordinates are meters on a 105 × 68 m template with the | REPRODUCED | `pitch.length_m` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 68 | Pitch coordinates are meters on a 105 × 68 m template with the origin at | REPRODUCED | `pitch.width_m` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |

## 3.4 Layer 1 — visual perception

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 3 | detector (Jocher et al., 2026), trained in 3 model sizes matched to the | REPRODUCED | `detector.tiers` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 640 | matched to the available hardware, runs at 640, 960, or 1280 pixels with a | REPRODUCED | `detector.tier.small.imgsz` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 960 | to the available hardware, runs at 640, 960, or 1280 pixels with a low | REPRODUCED | `detector.tier.large.imgsz` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 1280 | the available hardware, runs at 640, 960, or 1280 pixels with a low global | REPRODUCED | `detector.tier.l_hr.imgsz` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 320 | found, the stage re-runs the detector on a 320-pixel crop at native | REPRODUCED | `const.det.rescue_crop_px` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 32 | A landmark detector finds 32 named pitch points; with at | REPRODUCED | `pitch.landmarks` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 6 | finds 32 named pitch points; with at least 6 reliable correspondences | not linked |  |  |
| 0.40 | 6 reliable correspondences above confidence 0.40, a homography is fitted with | REPRODUCED | `const.homography.keypoint_conf` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 15 | The fit runs every 15 frames. | REPRODUCED | `homography.refit_interval_frames` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 60 | During a warm-up of 60 frames, torso crops are | REPRODUCED | `const.team.warmup_frames` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 45 | Each track then votes over a window: once 45 of 60 votes agree, the team | REPRODUCED | `const.team.lock_votes` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 60 | track then votes over a window: once 45 of 60 votes agree, the team is | REPRODUCED | `const.team.lock_window` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 6 | team is locked, and the lock flips only if 6 of the last 12 samples favor | REPRODUCED | `const.team.unlock_votes` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 12 | and the lock flips only if 6 of the last 12 samples favor the other team, | REPRODUCED | `const.team.unlock_window` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |

## 3.5 Layer 2 — match-state representation

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 105 | homography, so that its position lies on the 105 × 68 m template. | REPRODUCED | `pitch.length_m` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 68 | so that its position lies on the 105 × 68 m template. | not linked |  |  |
| 2.3 | when players of both teams are inside the 2.3 m duel zone, a candidate when | REPRODUCED | `const.possession.r_dz` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 1.8 | a candidate when one player is inside the 1.8 m possession zone, a | REPRODUCED | `const.possession.r_pz` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |

## 4 Datasets

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 32 | dataset (Roboflow, 2024a), trained the 32 pitch keypoints. | REPRODUCED | `pitch.landmarks` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 45 | from several cameras; a player is about 45 pixels tall in both, and we | not linked |  |  |

## Table 2

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 4 | (Roboflow, 2024b) match frames, 4 classes ~7,000 frames (372 | not linked |  |  |
| 7,000 | (Roboflow, 2024b) match frames, 4 classes ~7,000 frames (372 annotated × 19 | not linked |  |  |
| 372 | match frames, 4 classes ~7,000 frames (372 annotated × 19 versions) | not linked |  |  |
| 19 | 4 classes ~7,000 frames (372 annotated × 19 versions) | not linked |  |  |
| 32 | (Roboflow, 2024a) match frames, 32 pitch keypoints 317 frames | REPRODUCED | `pitch.landmarks` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 317 | 2024a) match frames, 32 pitch keypoints 317 frames | not linked |  |  |
| 7,500 | view (Scott et al., 2024) fish-eye camera 7,500 frames(10 clips × 30 s) | not linked |  |  |
| 10 | et al., 2024) fish-eye camera 7,500 frames(10 clips × 30 s) | not linked |  |  |
| 30 | fish-eye camera 7,500 frames(10 clips × 30 s) | not linked |  |  |
| 2 | out by (Jian et al., 2025) stitched panorama 2 clips × 4 min | not linked |  |  |
| 4 | et al., 2025) stitched panorama 2 clips × 4 min | not linked |  |  |
| 36,750 | split (Somers et al., 2024) broadcast camera 36,750 frames(49 clips) | REPRODUCED | `gsr.frames` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 49 | et al., 2024) broadcast camera 36,750 frames(49 clips) | REPRODUCED | `gsr.sequences` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 887 | split (Chu et al., 2022) broadcast sequences 887 frames(10 sequences) | REPRODUCED | `reg.tswc.nbjw.hold.N1.frames` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 10 | et al., 2022) broadcast sequences 887 frames(10 sequences) | REPRODUCED | `reg.tswc.nbjw.sequences` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 3 | Sports, 2020) tracking and events, no video 3 matches | not linked |  |  |
| 1 | et al., 2025) tracking and events, no video 1 match | not linked |  |  |
| 101,227 | (StatsBomb, 2024) shots with provider xG 101,227 shots(3,961 matches) | REPRODUCED | `xg.dataset.shots` | [xg_artifact/2026-10-19T215032Z](evidence/store/runs/xg_artifact/2026-10-19T215032Z) |
| 3,961 | 2024) shots with provider xG 101,227 shots(3,961 matches) | REPRODUCED | `xg.dataset.matches` | [xg_artifact/2026-10-19T215032Z](evidence/store/runs/xg_artifact/2026-10-19T215032Z) |
| 4 | annotated frames our tactical recordings, 4 classes 350 frames | not linked |  |  |
| 350 | frames our tactical recordings, 4 classes 350 frames | not linked |  |  |
| 3,750 | tactical camera, DFL Bundesliga sample clips 3,750 frames(5 clips × 30 s) | not linked |  |  |
| 5 | DFL Bundesliga sample clips 3,750 frames(5 clips × 30 s) | not linked |  |  |
| 30 | sample clips 3,750 frames(5 clips × 30 s) | not linked |  |  |

## 5 Results

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 80 | with an RTX 4080 Laptop GPU limited to 80 W and a Ryzen 9 7940HS CPU, | not linked |  |  |
| 9 | 4080 Laptop GPU limited to 80 W and a Ryzen 9 7940HS CPU, except the | not linked |  |  |
| 4 | on a laptop with an RTX 3050 Laptop GPU (4 GB) and a | not linked |  |  |
| 60 | an RTX 3050 Laptop GPU (4 GB) and a Ryzen 7 5800H CPU. | not linked |  |  |
| 7 | GPU (4 GB) and a Ryzen 7 5800H CPU. | not linked |  |  |

## 5.1 Runtime

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 37.1 | events and value models — processes 37.1 frames per second of 1920 × | REPRODUCED | `runtime.engine.stats.throughput_fps` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 1920 | models — processes 37.1 frames per second of 1920 × 1080-pixel video (27.0 ms | not linked |  |  |
| 1080 | — processes 37.1 frames per second of 1920 × 1080-pixel video (27.0 ms per | not linked |  |  |
| 27.0 | per second of 1920 × 1080-pixel video (27.0 ms per frame), above the 25 | REPRODUCED | `runtime.engine.stats.ms_per_frame` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 25 | video (27.0 ms per frame), above the 25 frames per second of | not linked |  |  |
| 640 | per second of broadcast video, and the 640-pixel detector alone takes | not linked |  |  |
| 5.53 | and the 640-pixel detector alone takes 5.53 ms per frame as a TensorRT | REPRODUCED | `runtime.detector.fast.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 6.38 | The 6.38 ms outside the stages are | REPRODUCED | computed from runtime/2026-12-02T033017Z |  |
| 39.3 | last processed frame, the chain processes 39.3 frames per second (25.5 ms | REPRODUCED | `runtime.engine.stats.throughput_fps_to_last_frame` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 25.5 | the chain processes 39.3 frames per second (25.5 ms per frame). | REPRODUCED | `runtime.engine.stats.ms_per_frame_to_last_frame` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 19.90 | The four stages of Layer 1 take 19.90 ms, so the detector and the | REPRODUCED | computed from runtime/2026-12-02T033017Z |  |
| 49 | On the 49 test clips of Dataset 5 (also | not linked |  |  |
| 1920 | On the 49 test clips of Dataset 5 (also 1920 × 1080 pixels), reading every | not linked |  |  |
| 1080 | the 49 test clips of Dataset 5 (also 1920 × 1080 pixels), reading every frame | not linked |  |  |
| 24.9 | every prediction, the chain processes 24.9 frames per second on the RTX | REPRODUCED | `runner.fps` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 1.1 | on the same clips the GSR baseline processes 1.1, measured by its authors on | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 2, row Full Baseline) |  |

## Table 3

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 10.95 | Detection Layer 1 10.95 | REPRODUCED | `runtime.stage.detect.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 6.50 | Tracking Layer 1 6.50 | REPRODUCED | `runtime.stage.track.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 1.45 | Field registration Layer 1 1.45 | REPRODUCED | `runtime.stage.pitch.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 1.00 | Team colors Layer 1 1.00 | REPRODUCED | `runtime.stage.teams.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 0.60 | Events Layer 3 0.60 | REPRODUCED | `runtime.stage.events.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 0.10 | Projection Layer 2 0.10 | REPRODUCED | `runtime.stage.map.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 0.00 | Drawing output 0.00 | REPRODUCED | `runtime.stage.draw.ms` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 20.60 | All timed stages Layers 1–3 20.60 | REPRODUCED | computed from runtime/2026-12-02T033017Z |  |
| 6.38 | end-of-run flush, frame reading and queue — 6.38 | REPRODUCED | computed from runtime/2026-12-02T033017Z |  |
| 1 | Whole frame (1 / 37.1 frames per second) — | not linked |  |  |
| 37.1 | Whole frame (1 / 37.1 frames per second) — 26.98 | REPRODUCED | `runtime.engine.stats.throughput_fps` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |
| 26.98 | Whole frame (1 / 37.1 frames per second) — 26.98 | REPRODUCED | `runtime.engine.stats.ms_per_frame` | [runtime/2026-12-02T033017Z](evidence/store/runs/runtime/2026-12-02T033017Z) |

## 5.2 How the results are scored

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 0 | is reported as not measured, not as 0. | not linked |  |  |

## 5.3.1 Detection

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 65.2 | validation split: the small tier reaches 65.2% mAP50–95 and 90.7% mAP50 | REPRODUCED | `detector.ckpt.small.val.mAP50-95` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 90.7 | the small tier reaches 65.2% mAP50–95 and 90.7% mAP50 (Fig. 10), and the | REPRODUCED | `detector.ckpt.small.val.mAP50` | [code_facts/2026-10-20T200444Z](evidence/store/runs/code_facts/2026-10-20T200444Z) |
| 99 | and the confusion matrix gives a recall of 99% for players, 95% for | not linked |  |  |
| 95 | matrix gives a recall of 99% for players, 95% for goalkeepers, 97% for | not linked |  |  |
| 97 | of 99% for players, 95% for goalkeepers, 97% for referees and 66% for the | not linked |  |  |
| 66 | 95% for goalkeepers, 97% for referees and 66% for the ball. | not linked |  |  |
| 1.41 | annotation convention, whose boxes are 1.41 times as wide and 1.12 times | REPRODUCED | `ttc.box.width_ratio` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 1.12 | whose boxes are 1.41 times as wide and 1.12 times as tall as ours | REPRODUCED | `ttc.box.height_ratio` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 45.7 | as misses; as trained, the DetA is 45.7. | REPRODUCED | `tt.track.DetA` | [teamtrack/2026-11-13T152504Z](evidence/store/runs/teamtrack/2026-11-13T152504Z) |
| 57.5 | Ours reaches 57.5 on Dataset 3, against | REPRODUCED | `ttc.track.DetA` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 62.8 | Ours reaches 57.5 on Dataset 3, against 62.8–64.4, and 62.8 on Dataset 4, | not linked |  |  |
| 64.4 | Ours reaches 57.5 on Dataset 3, against 62.8–64.4, and 62.8 on Dataset 4, | not linked |  |  |
| 62.8 | 57.5 on Dataset 3, against 62.8–64.4, and 62.8 on Dataset 4, against 74–76. | REPRODUCED | `stv2s.track.DetA` | [soccertrack_v2_subset/2026-11-13T153942Z](evidence/store/runs/soccertrack_v2_subset/2026-11-13T153942Z) |
| 74 | 62.8–64.4, and 62.8 on Dataset 4, against 74–76. | not linked |  |  |
| 76 | 62.8–64.4, and 62.8 on Dataset 4, against 74–76. | not linked |  |  |
| 464,689 | Players, 464,689 of the 529,105 annotated | REPRODUCED | `gsr.objects.player` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 529,105 | Players, 464,689 of the 529,105 annotated athletes, are found | REPRODUCED | `gsr.athletes` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 89.8 | 529,105 annotated athletes, are found with 89.8% precision and 78.1% recall. | REPRODUCED | `detection.per_class.player.precision` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 78.1 | athletes, are found with 89.8% precision and 78.1% recall. | REPRODUCED | `detection.per_class.player.recall` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 8 | the ball the size decides: none smaller than 8 pixels is found, 13.6% of | not linked |  |  |
| 13.6 | none smaller than 8 pixels is found, 13.6% of those of 8–16 pixels and | REPRODUCED | `gsrb.recall.<16px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 8 | than 8 pixels is found, 13.6% of those of 8–16 pixels and 29.2% of those | not linked |  |  |
| 16 | than 8 pixels is found, 13.6% of those of 8–16 pixels and 29.2% of those of | not linked |  |  |
| 29.2 | is found, 13.6% of those of 8–16 pixels and 29.2% of those of 16–32 pixels, | REPRODUCED | `gsrb.recall.<32px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 16 | those of 8–16 pixels and 29.2% of those of 16–32 pixels, and detections | not linked |  |  |
| 32 | of 8–16 pixels and 29.2% of those of 16–32 pixels, and detections | not linked |  |  |
| 16 | of 16–32 pixels, and detections smaller than 16 pixels are almost all false | not linked |  |  |
| 2.2 | than 16 pixels are almost all false alarms (2.2% precision, against 59.3% for | REPRODUCED | `gsrb.precision.<16px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 59.3 | all false alarms (2.2% precision, against 59.3% for 16–32 pixels). | REPRODUCED | `gsrb.precision.<32px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 16 | alarms (2.2% precision, against 59.3% for 16–32 pixels). | not linked |  |  |
| 32 | alarms (2.2% precision, against 59.3% for 16–32 pixels). | not linked |  |  |

## Fig 10 caption

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 160 | and training and validation curves over 160 epochs (right) of the adopted | not linked |  |  |

## Table 4

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 64.4 | ByteTrack with YOLOv8 (Scott et al., 2024) 64.4 | not linked |  |  |
| 62.8 | BoT-SORT with YOLOv8 (Scott et al., 2024) 62.8 | not linked |  |  |
| 57.5 | Proposed methodology 57.5 | REPRODUCED | `ttc.track.DetA` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 74 | ByteTrack baseline (Jian et al., 2025) 74 | not linked |  |  |
| 76 | Deep-EIoU (Jian et al., 2025) 76 | not linked |  |  |
| 76 | challenge winner (Jian et al., 2025) 76 | not linked |  |  |
| 62.8 | Proposed methodology 62.8 | REPRODUCED | `stv2s.track.DetA` | [soccertrack_v2_subset/2026-11-13T153942Z](evidence/store/runs/soccertrack_v2_subset/2026-11-13T153942Z) |

## Fig 12 caption

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 1,920 | and recall of the ball by its size in the 1,920 × 1,080 frame (b). | not linked |  |  |
| 1,080 | of the ball by its size in the 1,920 × 1,080 frame (b). | not linked |  |  |

## Table 5

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 464,689 | Player 464,689 89.8 78.1 | REPRODUCED | `gsr.objects.player` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 89.8 | Player 464,689 89.8 78.1 | REPRODUCED | `detection.per_class.player.precision` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 78.1 | Player 464,689 89.8 78.1 | REPRODUCED | `detection.per_class.player.recall` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 19,459 | Goalkeeper 19,459 90.2 17.5 | REPRODUCED | `gsr.objects.goalkeeper` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 90.2 | Goalkeeper 19,459 90.2 17.5 | REPRODUCED | `detection.per_class.goalkeeper.precision` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 17.5 | Goalkeeper 19,459 90.2 17.5 | REPRODUCED | `detection.per_class.goalkeeper.recall` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 44,957 | Referee 44,957 72.2 43.3 | REPRODUCED | `gsr.objects.referee` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 72.2 | Referee 44,957 72.2 43.3 | REPRODUCED | `detection.per_class.referee.precision` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 43.3 | Referee 44,957 72.2 43.3 | REPRODUCED | `detection.per_class.referee.recall` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 34,129 | Ball 34,129 52.2 25.3 | REPRODUCED | `gsr.objects.ball` | [gsr_data/2026-10-19T202915Z](evidence/store/runs/gsr_data/2026-10-19T202915Z) |
| 52.2 | Ball 34,129 52.2 25.3 | REPRODUCED | `gsrb.pooled.precision` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 25.3 | Ball 34,129 52.2 25.3 | REPRODUCED | `detection.ball.recall` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 1,920 | Ball, by box diagonal in a 1,920 × 1,080 frame | not linked |  |  |
| 1,080 | Ball, by box diagonal in a 1,920 × 1,080 frame | not linked |  |  |
| 8 | Smaller than 8 px 37 0.0 0.0 | not linked |  |  |
| 37 | Smaller than 8 px 37 0.0 0.0 | REPRODUCED | `gsrb.gt.<8px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 0.0 | Smaller than 8 px 37 0.0 0.0 | REPRODUCED | `gsrb.precision.<8px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 0.0 | Smaller than 8 px 37 0.0 0.0 | REPRODUCED | `gsrb.recall.<8px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 8 | 8–16 px 5,695 2.2 13.6 | not linked |  |  |
| 16 | 8–16 px 5,695 2.2 13.6 | not linked |  |  |
| 5,695 | 8–16 px 5,695 2.2 13.6 | REPRODUCED | `gsrb.gt.<16px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 2.2 | 8–16 px 5,695 2.2 13.6 | REPRODUCED | `gsrb.precision.<16px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 13.6 | 8–16 px 5,695 2.2 13.6 | REPRODUCED | `gsrb.recall.<16px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 16 | 16–32 px 23,911 59.3 29.2 | not linked |  |  |
| 32 | 16–32 px 23,911 59.3 29.2 | not linked |  |  |
| 23,911 | 16–32 px 23,911 59.3 29.2 | REPRODUCED | `gsrb.gt.<32px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 59.3 | 16–32 px 23,911 59.3 29.2 | REPRODUCED | `gsrb.precision.<32px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |
| 29.2 | 16–32 px 23,911 59.3 29.2 | REPRODUCED | `gsrb.recall.<32px` | [gsr_ball_by_size/2026-11-15T210131Z](evidence/store/runs/gsr_ball_by_size/2026-11-15T210131Z) |

## 5.3.2 Tracking

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 36.9 | of Section 5.3.1 (as trained: HOTA 36.9, IDF1 48.0); on the fish-eye | REPRODUCED | `tt.track.HOTA` | [teamtrack/2026-11-13T152504Z](evidence/store/runs/teamtrack/2026-11-13T152504Z) |
| 48.0 | Section 5.3.1 (as trained: HOTA 36.9, IDF1 48.0); on the fish-eye view of | REPRODUCED | `tt.track.IDF1` | [teamtrack/2026-11-13T152504Z](evidence/store/runs/teamtrack/2026-11-13T152504Z) |
| 10.2 | tier runs on an enlarged input, at 10.2 and 13.7 frames per second. | REPRODUCED | `tt.runner.fps` | [teamtrack/2026-11-13T152504Z](evidence/store/runs/teamtrack/2026-11-13T152504Z) |
| 13.7 | tier runs on an enlarged input, at 10.2 and 13.7 frames per second. | REPRODUCED | `stv2.runner.fps` | [soccertrack_v2/2026-11-13T030914Z](evidence/store/runs/soccertrack_v2/2026-11-13T030914Z) |
| 45.9 | on Dataset 3 our chain reaches HOTA 45.9 and IDF1 60.0, against 59.3 | REPRODUCED | `ttc.track.HOTA` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 60.0 | 3 our chain reaches HOTA 45.9 and IDF1 60.0, against 59.3 and 74.2 for | REPRODUCED | `ttc.track.IDF1` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 59.3 | reaches HOTA 45.9 and IDF1 60.0, against 59.3 and 74.2 for ByteTrack with a | EXTERNAL_VERIFIED | published: TeamTrack: A Dataset for Multi-Sport Multi-Object Tracking in Full-pitch Videos (Table 5(a), row ByteTrack) |  |
| 74.2 | HOTA 45.9 and IDF1 60.0, against 59.3 and 74.2 for ByteTrack with a detector | EXTERNAL_VERIFIED | published: TeamTrack: A Dataset for Multi-Sport Multi-Object Tracking in Full-pitch Videos (Table 5(a), row ByteTrack) |  |
| 1,442 | the four-minute clips of Dataset 4 it makes 1,442 identity switches per clip, | REPRODUCED | computed from soccertrack_v2_subset/2026-11-13T153942Z |  |
| 630 | 1,442 identity switches per clip, against 630 for the challenge's ByteTrack | not linked |  |  |
| 41.7 | On Dataset 5 our HOTA is 41.7, against 57.64 for the GSR | REPRODUCED | `gshota.image_iou.person.HOTA` | [gsr_gshota/2026-10-20T074340Z](evidence/store/runs/gsr_gshota/2026-10-20T074340Z) |
| 57.64 | On Dataset 5 our HOTA is 41.7, against 57.64 for the GSR baseline, an | not linked |  |  |
| 1.1 | trained on the GSR training split, at 1.1 frames per second; ours runs | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 2, row Full Baseline) |  |
| 24.9 | 1.1 frames per second; ours runs online at 24.9, without broadcast training. | REPRODUCED | `runner.fps` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |

## Table 6

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 59.3 | with YOLOv8 (Scott et al., 2024) yes 59.3 74.2 | EXTERNAL_VERIFIED | published: TeamTrack: A Dataset for Multi-Sport Multi-Object Tracking in Full-pitch Videos (Table 5(a), row ByteTrack) |  |
| 74.2 | with YOLOv8 (Scott et al., 2024) yes 59.3 74.2 | EXTERNAL_VERIFIED | published: TeamTrack: A Dataset for Multi-Sport Multi-Object Tracking in Full-pitch Videos (Table 5(a), row ByteTrack) |  |
| 58.4 | with YOLOv8 (Scott et al., 2024) yes 58.4 73.8 | not linked |  |  |
| 73.8 | with YOLOv8 (Scott et al., 2024) yes 58.4 73.8 | not linked |  |  |
| 45.9 | Proposed methodology yes 45.9 60.0 | REPRODUCED | `ttc.track.HOTA` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 60.0 | Proposed methodology yes 45.9 60.0 | REPRODUCED | `ttc.track.IDF1` | [teamtrack_boxconv/2026-11-13T154357Z](evidence/store/runs/teamtrack_boxconv/2026-11-13T154357Z) |
| 42 | ByteTrack baseline (Jian et al., 2025) yes 42 — | not linked |  |  |
| 54 | Deep-EIoU (Jian et al., 2025) yes 54 — | not linked |  |  |
| 60 | challenge winner (Jian et al., 2025) no 60 — | not linked |  |  |
| 25.2 | Proposed methodology yes 25.2 24.9 | REPRODUCED | `stv2s.track.HOTA` | [soccertrack_v2_subset/2026-11-13T153942Z](evidence/store/runs/soccertrack_v2_subset/2026-11-13T153942Z) |
| 24.9 | Proposed methodology yes 25.2 24.9 | REPRODUCED | `stv2s.track.IDF1` | [soccertrack_v2_subset/2026-11-13T153942Z](evidence/store/runs/soccertrack_v2_subset/2026-11-13T153942Z) |
| 57.64 | GSR baseline (Somers et al., 2024) no 57.64 — | not linked |  |  |
| 41.7 | Proposed methodology yes 41.7 52.4 | REPRODUCED | `gshota.image_iou.person.HOTA` | [gsr_gshota/2026-10-20T074340Z](evidence/store/runs/gsr_gshota/2026-10-20T074340Z) |
| 52.4 | Proposed methodology yes 41.7 52.4 | REPRODUCED | `gshota.image_iou.person.IDF1` | [gsr_gshota/2026-10-20T074340Z](evidence/store/runs/gsr_gshota/2026-10-20T074340Z) |

## 5.3.3 Field registration

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 3,600 | 11 a homography is available on every frame (3,600 of 3,600): 220 of 250 | REPRODUCED | computed from homography_drift/2026-10-20T050456Z, homography_drift/2026-11-13T153937Z, homography_drift/2026-11-13T154038Z, homography_drift/2026-11-13T154133Z, homography_drift/2026-11-13T154240Z |  |
| 3,600 | is available on every frame (3,600 of 3,600): 220 of 250 landmark fits | REPRODUCED | computed from homography_drift/2026-10-20T050456Z, homography_drift/2026-11-13T153937Z, homography_drift/2026-11-13T154038Z, homography_drift/2026-11-13T154133Z, homography_drift/2026-11-13T154240Z |  |
| 220 | available on every frame (3,600 of 3,600): 220 of 250 landmark fits succeed | REPRODUCED | computed from homography_drift/2026-10-20T050456Z, homography_drift/2026-11-13T153937Z, homography_drift/2026-11-13T154038Z, homography_drift/2026-11-13T154133Z, homography_drift/2026-11-13T154240Z |  |
| 250 | on every frame (3,600 of 3,600): 220 of 250 landmark fits succeed and | REPRODUCED | computed from homography_drift/2026-10-20T050456Z, homography_drift/2026-11-13T153937Z, homography_drift/2026-11-13T154038Z, homography_drift/2026-11-13T154133Z, homography_drift/2026-11-13T154240Z |  |
| 93.8 | carries the matrix over the others (on 93.8% of the frames from a fit at | REPRODUCED | computed from homography_drift/2026-10-20T050456Z, homography_drift/2026-11-13T153937Z, homography_drift/2026-11-13T154038Z, homography_drift/2026-11-13T154133Z, homography_drift/2026-11-13T154240Z |  |
| 30 | (on 93.8% of the frames from a fit at most 30 frames old); the landmarks, | not linked |  |  |
| 0.37 | at a time, are predicted within a median of 0.37–0.50 m per clip, and all | REPRODUCED | `hdrift.propagate.homography.fit_quality.held_out_reproj_median_m` | [homography_drift/2026-11-13T154133Z](evidence/store/runs/homography_drift/2026-11-13T154133Z) |
| 0.50 | time, are predicted within a median of 0.37–0.50 m per clip, and all positions | REPRODUCED | `hdrift.propagate.homography.fit_quality.held_out_reproj_median_m` | [homography_drift/2026-11-13T154240Z](evidence/store/runs/homography_drift/2026-11-13T154240Z) |
| 0.20 | m per clip, and all positions jump by only 0.20–0.36 m at a new fit. | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T154240Z](evidence/store/runs/homography_drift/2026-11-13T154240Z) |
| 0.36 | clip, and all positions jump by only 0.20–0.36 m at a new fit. | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T154133Z](evidence/store/runs/homography_drift/2026-11-13T154133Z) |
| 0.22 | NBJW reaches a median projection error of 0.22 m in our re-run (its authors | REPRODUCED | `reg.tswc.nbjw.per_frame.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 0.20 | of 0.22 m in our re-run (its authors report 0.20 m) refitted on every frame, | not linked |  |  |
| 192 | report 0.20 m) refitted on every frame, at 192 ms per fit; fitted only every | REPRODUCED | `reg.wc14.nbjw.ms_per_frame` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 0.78 | frame and held still, its error rises to 0.78 m, and carried between fits | REPRODUCED | `reg.tswc.nbjw.hold.N15.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 0.34 | fits by our propagation it falls back to 0.34 m, so a slow but accurate | REPRODUCED | `reg.tswc.nbjw.propagate.N15.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |

## Table 7

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 0.25 | Clip 1 0.25 | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-10-20T050456Z](evidence/store/runs/homography_drift/2026-10-20T050456Z) |
| 0.30 | Clip 2 0.30 | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T153937Z](evidence/store/runs/homography_drift/2026-11-13T153937Z) |
| 0.21 | Clip 3 0.21 | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T154038Z](evidence/store/runs/homography_drift/2026-11-13T154038Z) |
| 0.36 | Clip 4 0.36 | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T154133Z](evidence/store/runs/homography_drift/2026-11-13T154133Z) |
| 0.20 | Clip 5 0.20 | REPRODUCED | `hdrift.propagate.homography.stability.refit_frames.median_m` | [homography_drift/2026-11-13T154240Z](evidence/store/runs/homography_drift/2026-11-13T154240Z) |
| 0.22 | & Agudo, 2024), fitted on every frame 0.22 | REPRODUCED | `reg.tswc.nbjw.hold.N1.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 0.78 | NBJW, fitted every 15th frame, held still 0.78 | REPRODUCED | `reg.tswc.nbjw.hold.N15.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |
| 0.34 | every 15th frame, with our propagation 0.34 | REPRODUCED | `reg.tswc.nbjw.propagate.N15.proj_err_m.median` | [field_registration/2026-10-24T205232Z](evidence/store/runs/field_registration/2026-10-24T205232Z) |

## 5.3.4 Team colors

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 93.4 | 5 the pipeline gives a team and a role to 93.4% of the athletes it detects, | REPRODUCED | `team.team.coverage` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 87.1 | when it gives one, the team is correct for 87.1% of them and the role for | REPRODUCED | `team.team.accuracy_when_known` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 95.0 | correct for 87.1% of them and the role for 95.0%, without labelled kit data. | REPRODUCED | `team.role.accuracy_when_known` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 99.0 | Requiring the role keeps 99.0% of our score and 95.6% of | REPRODUCED | computed from gsr_gshota/2026-10-20T074340Z |  |
| 95.6 | the role keeps 99.0% of our score and 95.6% of the baseline's, and | REPRODUCED | computed from published values |  |
| 92.4 | of the baseline's, and requiring the team 92.4% and 86.8%: our label-free | REPRODUCED | computed from gsr_gshota/2026-10-20T074340Z |  |
| 86.8 | baseline's, and requiring the team 92.4% and 86.8%: our label-free assignment | REPRODUCED | computed from published values |  |

## Table 8

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 100 | Position only 100 100 | not linked |  |  |
| 100 | Position only 100 100 | not linked |  |  |
| 99.0 | Position + role 99.0 95.6 | REPRODUCED | computed from gsr_gshota/2026-10-20T074340Z |  |
| 95.6 | Position + role 99.0 95.6 | REPRODUCED | computed from published values |  |
| 92.4 | Position + team 92.4 86.8 | REPRODUCED | computed from gsr_gshota/2026-10-20T074340Z |  |
| 86.8 | Position + team 92.4 86.8 | REPRODUCED | computed from published values |  |

## 5.4.1 Athlete positions

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 0.05 | the pitch, with a similarity that falls to 0.05 at 5 m, beyond which no match | not linked |  |  |
| 5 | with a similarity that falls to 0.05 at 5 m, beyond which no match is | not linked |  |  |
| 99.5 | With NBJW a homography is available on 99.5% of the frames, and the chain | REPRODUCED | `projection.frames_with_homography_rate` | [gsr_perception/2026-11-18T210354Z](evidence/store/runs/gsr_perception/2026-11-18T210354Z) |
| 46.2 | the chain reaches a position-only GS-HOTA of 46.2, against 42.65 for the | REPRODUCED | `gshota.pitch_only.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 42.65 | a position-only GS-HOTA of 46.2, against 42.65 for the baseline, and 45.1 | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗) |  |
| 45.1 | of 46.2, against 42.65 for the baseline, and 45.1 and 39.5 with the role or the | REPRODUCED | `gshota.pitch_role.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 39.5 | against 42.65 for the baseline, and 45.1 and 39.5 with the role or the team | REPRODUCED | `gshota.pitch_team.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 40.76 | with the role or the team required, against 40.76 and 37.03. | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✓ Team ✗ Jersey ✗) |  |
| 37.03 | role or the team required, against 40.76 and 37.03. | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✗ Team ✓ Jersey ✗) |  |
| 0.67 | The median error of the positions placed is 0.67 m; the benchmark publishes no | REPRODUCED | `projection.athlete_error_median_m` | [gsr_perception/2026-11-18T210354Z](evidence/store/runs/gsr_perception/2026-11-18T210354Z) |

## Table 9

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 42.65 | Position only 42.65 46.2 | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗) |  |
| 46.2 | Position only 42.65 46.2 | REPRODUCED | `gshota.pitch_only.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 40.76 | Position + role 40.76 45.1 | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✓ Team ✗ Jersey ✗) |  |
| 45.1 | Position + role 40.76 45.1 | REPRODUCED | `gshota.pitch_role.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 37.03 | Position + team 37.03 39.5 | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✗ Team ✓ Jersey ✗) |  |
| 39.5 | Position + team 37.03 39.5 | REPRODUCED | `gshota.pitch_team.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 99.5 | Frames with a homography (%) — 99.5 | REPRODUCED | `projection.frames_with_homography_rate` | [gsr_perception/2026-11-18T210354Z](evidence/store/runs/gsr_perception/2026-11-18T210354Z) |
| 0.67 | Position error, median (m) — 0.67 | REPRODUCED | `projection.athlete_error_median_m` | [gsr_perception/2026-11-18T210354Z](evidence/store/runs/gsr_perception/2026-11-18T210354Z) |

## Table 10

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 75.5 | Dataset 7, match 1 75.5 42.7 3.56 1.73 92.9 | REPRODUCED | `suite.metrica_Sample_Game_1.possession.frame_accuracy` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 42.7 | Dataset 7, match 1 75.5 42.7 3.56 1.73 92.9 | REPRODUCED | `posb.metrica_Sample_Game_1.frame_accuracy` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 3.56 | Dataset 7, match 1 75.5 42.7 3.56 1.73 92.9 | REPRODUCED | `suite.metrica_Sample_Game_1.possession.share_error_pp` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 1.73 | Dataset 7, match 1 75.5 42.7 3.56 1.73 92.9 | REPRODUCED | `posb.metrica_Sample_Game_1.share_error_pp` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 92.9 | Dataset 7, match 1 75.5 42.7 3.56 1.73 92.9 | REPRODUCED | `suite.metrica_Sample_Game_1.possession.per_state.dead.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 78.2 | Dataset 7, match 2 78.2 43.6 0.73 0.23 96.5 | REPRODUCED | `suite.metrica_Sample_Game_2.possession.frame_accuracy` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 43.6 | Dataset 7, match 2 78.2 43.6 0.73 0.23 96.5 | REPRODUCED | `posb.metrica_Sample_Game_2.frame_accuracy` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 0.73 | Dataset 7, match 2 78.2 43.6 0.73 0.23 96.5 | REPRODUCED | `suite.metrica_Sample_Game_2.possession.share_error_pp` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 0.23 | Dataset 7, match 2 78.2 43.6 0.73 0.23 96.5 | REPRODUCED | `posb.metrica_Sample_Game_2.share_error_pp` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 96.5 | Dataset 7, match 2 78.2 43.6 0.73 0.23 96.5 | REPRODUCED | `suite.metrica_Sample_Game_2.possession.per_state.dead.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 74.7 | Dataset 7, match 3 74.7 50.2 1.68 1.92 95.9 | REPRODUCED | `suite.metrica_Sample_Game_3.possession.frame_accuracy` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 50.2 | Dataset 7, match 3 74.7 50.2 1.68 1.92 95.9 | REPRODUCED | `posb.metrica_Sample_Game_3.frame_accuracy` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 1.68 | Dataset 7, match 3 74.7 50.2 1.68 1.92 95.9 | REPRODUCED | `suite.metrica_Sample_Game_3.possession.share_error_pp` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 1.92 | Dataset 7, match 3 74.7 50.2 1.68 1.92 95.9 | REPRODUCED | `posb.metrica_Sample_Game_3.share_error_pp` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 95.9 | Dataset 7, match 3 74.7 50.2 1.68 1.92 95.9 | REPRODUCED | `suite.metrica_Sample_Game_3.possession.per_state.dead.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 76.8 | Dataset 8 76.8 40.9 0.36 4.25 97.1 | REPRODUCED | `suite.sportec_Sportec_J03WMX.possession.frame_accuracy` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 40.9 | Dataset 8 76.8 40.9 0.36 4.25 97.1 | REPRODUCED | `posb.sportec_Sportec_J03WMX.frame_accuracy` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 0.36 | Dataset 8 76.8 40.9 0.36 4.25 97.1 | REPRODUCED | `suite.sportec_Sportec_J03WMX.possession.share_error_pp` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 4.25 | Dataset 8 76.8 40.9 0.36 4.25 97.1 | REPRODUCED | `posb.sportec_Sportec_J03WMX.share_error_pp` | [possession_baseline/2026-11-18T215835Z](evidence/store/runs/possession_baseline/2026-11-18T215835Z) |
| 97.1 | Dataset 8 76.8 40.9 0.36 4.25 97.1 | REPRODUCED | `suite.sportec_Sportec_J03WMX.possession.per_state.dead.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |

## 5.4.2 Possession

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 76.3 | — team 1, team 2, duel or dead ball — in 76.3% of the frames, against 44.3% | REPRODUCED | computed from metrica_events/2026-11-18T213957Z, possession_baseline/2026-11-18T215835Z |  |
| 44.3 | dead ball — in 76.3% of the frames, against 44.3% for the nearest-player | REPRODUCED | computed from possession_baseline/2026-11-18T215835Z |  |
| 95.6 | and finds dead-ball periods with an F1 of 95.6. | REPRODUCED | computed from metrica_events/2026-11-18T213957Z |  |
| 1.6 | match is close to the truth for both, off by 1.6 and 2.0 percentage points on | REPRODUCED | computed from metrica_events/2026-11-18T213957Z |  |
| 2.0 | close to the truth for both, off by 1.6 and 2.0 percentage points on average, | REPRODUCED | computed from possession_baseline/2026-11-18T215835Z |  |

## 5.5.1 Events and statistics

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 500 | player performs the annotated event within 500 ms, and crosses, clearances | not linked |  |  |
| 3,738 | score ours with the same rules on the same 3,738 passes and 68 shots (they | REPRODUCED | `mp.passlike.gt` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 68 | the same rules on the same 3,738 passes and 68 shots (they count 3,699 and | REPRODUCED | `mp.shot.gt` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 3,699 | same 3,738 passes and 68 shots (they count 3,699 and 68); their thresholds | not linked |  |  |
| 68 | passes and 68 shots (they count 3,699 and 68); their thresholds were | not linked |  |  |
| 65 | and 68); their thresholds were fitted on 65% of the game segments, and | not linked |  |  |
| 57.9 | Our shots reach an F1 of 57.9 against 65.0, and 65.0 on the | REPRODUCED | `mp.shot.f1` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 65.0 | Our shots reach an F1 of 57.9 against 65.0, and 65.0 on the third match | not linked |  |  |
| 65.0 | shots reach an F1 of 57.9 against 65.0, and 65.0 on the third match alone; our | not linked |  |  |
| 71.0 | on the third match alone; our passes reach 71.0 against 89.0 (67.5 on the | REPRODUCED | `mp.pass.f1` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 89.0 | match alone; our passes reach 71.0 against 89.0 (67.5 on the third match). | not linked |  |  |
| 67.5 | alone; our passes reach 71.0 against 89.0 (67.5 on the third match). | not linked |  |  |
| 71.0 | is dated: our pass category alone reaches 71.0 within 500 ms and 77.8 within | REPRODUCED | `mp.pass.f1` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 500 | our pass category alone reaches 71.0 within 500 ms and 77.8 within 2 s on the | not linked |  |  |
| 77.8 | alone reaches 71.0 within 500 ms and 77.8 within 2 s on the same | REPRODUCED | `events.metrica.pooled.pass.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 2 | reaches 71.0 within 500 ms and 77.8 within 2 s on the same matches. | not linked |  |  |
| 2 | the F1 of every event type of ours within 2 s on both datasets: restarts | not linked |  |  |
| 96.2 | most reliable — on Dataset 7 corners reach 96.2, throw-ins 92.0 and kick-offs | REPRODUCED | `events.metrica.pooled.corner.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 92.0 | — on Dataset 7 corners reach 96.2, throw-ins 92.0 and kick-offs 94.1 — while | REPRODUCED | `events.metrica.pooled.throw_in.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 94.1 | reach 96.2, throw-ins 92.0 and kick-offs 94.1 — while crosses and | REPRODUCED | `events.metrica.pooled.kickoff.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |

## Table 11

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 73.3 | Pass precision 73.3 89.0 | REPRODUCED | `mp.passlike.precision` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 89.0 | Pass precision 73.3 89.0 | not linked |  |  |
| 68.9 | recall 68.9 90.0 | REPRODUCED | `mp.passlike.recall` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 90.0 | recall 68.9 90.0 | not linked |  |  |
| 71.0 | F1 71.0 89.0 | REPRODUCED | `mp.passlike.f1` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 89.0 | F1 71.0 89.0 | not linked |  |  |
| 54.5 | Shot precision 54.5 65.0 | REPRODUCED | `mp.shot.precision` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 65.0 | Shot precision 54.5 65.0 | not linked |  |  |
| 61.8 | recall 61.8 65.0 | REPRODUCED | `mp.shot.recall` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 65.0 | recall 61.8 65.0 | not linked |  |  |
| 57.9 | F1 57.9 65.0 | REPRODUCED | `mp.shot.f1` | [metrica_protocol/2026-11-18T213421Z](evidence/store/runs/metrica_protocol/2026-11-18T213421Z) |
| 65.0 | F1 57.9 65.0 | not linked |  |  |

## Fig 19 caption

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 2 | 3 — EventsF1 per event type of ours within 2 s on Datasets 7 and 8. | not linked |  |  |

## Table 12

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 3,585 | Pass 3,585 77.8 883 65.2 | REPRODUCED | `events.metrica.pooled.pass.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 77.8 | Pass 3,585 77.8 883 65.2 | REPRODUCED | `events.metrica.pooled.pass.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 883 | Pass 3,585 77.8 883 65.2 | REPRODUCED | `events.sportec.pooled.pass.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 65.2 | Pass 3,585 77.8 883 65.2 | REPRODUCED | `events.sportec.pooled.pass.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 68 | Shot 68 60.7 20 39.1 | REPRODUCED | `events.metrica.pooled.shot.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 60.7 | Shot 68 60.7 20 39.1 | REPRODUCED | `events.metrica.pooled.shot.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 20 | Shot 68 60.7 20 39.1 | REPRODUCED | `events.sportec.pooled.shot.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 39.1 | Shot 68 60.7 20 39.1 | REPRODUCED | `events.sportec.pooled.shot.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 44 | Cross 44 23.3 — — | REPRODUCED | `events.metrica.pooled.cross.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 23.3 | Cross 44 23.3 — — | REPRODUCED | `events.metrica.pooled.cross.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 434 | Interception 434 22.3 — — | REPRODUCED | `events.metrica.pooled.interception.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 22.3 | Interception 434 22.3 — — | REPRODUCED | `events.metrica.pooled.interception.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 26 | Corner 26 96.2 10 95.2 | REPRODUCED | `events.metrica.pooled.corner.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 96.2 | Corner 26 96.2 10 95.2 | REPRODUCED | `events.metrica.pooled.corner.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 10 | Corner 26 96.2 10 95.2 | REPRODUCED | `events.sportec.pooled.corner.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 95.2 | Corner 26 96.2 10 95.2 | REPRODUCED | `events.sportec.pooled.corner.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 109 | Throw-in 109 92.0 52 76.2 | REPRODUCED | `events.metrica.pooled.throw_in.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 92.0 | Throw-in 109 92.0 52 76.2 | REPRODUCED | `events.metrica.pooled.throw_in.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 52 | Throw-in 109 92.0 52 76.2 | REPRODUCED | `events.sportec.pooled.throw_in.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 76.2 | Throw-in 109 92.0 52 76.2 | REPRODUCED | `events.sportec.pooled.throw_in.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 33 | Goal kick 33 71.7 14 34.5 | REPRODUCED | `events.metrica.pooled.goal_kick.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 71.7 | Goal kick 33 71.7 14 34.5 | REPRODUCED | `events.metrica.pooled.goal_kick.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 14 | Goal kick 33 71.7 14 34.5 | REPRODUCED | `events.sportec.pooled.goal_kick.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 34.5 | Goal kick 33 71.7 14 34.5 | REPRODUCED | `events.sportec.pooled.goal_kick.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 89 | Free kick 89 79.4 20 53.7 | REPRODUCED | `events.metrica.pooled.free_kick.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 79.4 | Free kick 89 79.4 20 53.7 | REPRODUCED | `events.metrica.pooled.free_kick.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 20 | Free kick 89 79.4 20 53.7 | REPRODUCED | `events.sportec.pooled.free_kick.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 53.7 | Free kick 89 79.4 20 53.7 | REPRODUCED | `events.sportec.pooled.free_kick.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 17 | Kick-off 17 94.1 5 80.0 | REPRODUCED | `events.metrica.pooled.kickoff.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 94.1 | Kick-off 17 94.1 5 80.0 | REPRODUCED | `events.metrica.pooled.kickoff.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 5 | Kick-off 17 94.1 5 80.0 | REPRODUCED | `events.sportec.pooled.kickoff.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 80.0 | Kick-off 17 94.1 5 80.0 | REPRODUCED | `events.sportec.pooled.kickoff.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 11 | Goal 11 90.0 2 66.7 | REPRODUCED | `events.metrica.pooled.goal.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 90.0 | Goal 11 90.0 2 66.7 | REPRODUCED | `events.metrica.pooled.goal.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 2 | Goal 11 90.0 2 66.7 | REPRODUCED | `events.sportec.pooled.goal.gt` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |
| 66.7 | Goal 11 90.0 2 66.7 | REPRODUCED | `events.sportec.pooled.goal.f1` | [metrica_events/2026-11-18T213957Z](evidence/store/runs/metrica_events/2026-11-18T213957Z) |

## Table 12 caption

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 2 | 12 Annotated events and F1 of ours within 2 s, per type (the data of Fig. | not linked |  |  |

## 5.5.2 Expected values

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 14,298 | The xG model is scored on 14,298 held-out shots of Dataset 9, | REPRODUCED | `xga.test_shots` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.5 | receives a higher xG than a random non-goal (0.5 is chance, 1 a perfect | not linked |  |  |
| 1 | xG than a random non-goal (0.5 is chance, 1 a perfect ranking), the area | not linked |  |  |
| 0.797 | Ours reaches an AUC of 0.797 and a log loss of 0.263, | REPRODUCED | `xga.ours.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.263 | reaches an AUC of 0.797 and a log loss of 0.263, against 0.805 and 0.260 for | REPRODUCED | `xga.ours.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.805 | of 0.797 and a log loss of 0.263, against 0.805 and 0.260 for the commercial | REPRODUCED | `xga.statsbomb.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.260 | and a log loss of 0.263, against 0.805 and 0.260 for the commercial model and | REPRODUCED | `xga.statsbomb.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.741 | 0.805 and 0.260 for the commercial model and 0.741 and 0.287 for the reference: | REPRODUCED | `xga.baseline_dist_angle.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.287 | 0.260 for the commercial model and 0.741 and 0.287 for the reference: it | REPRODUCED | `xga.baseline_dist_angle.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |

## Table 13

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 0.741 | et al., 2021) distance and angle to goal 0.741 0.287 | REPRODUCED | `xga.baseline_dist_angle.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.287 | al., 2021) distance and angle to goal 0.741 0.287 | REPRODUCED | `xga.baseline_dist_angle.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.805 | (StatsBomb, 2024) provider annotations 0.805 0.260 | REPRODUCED | `xga.statsbomb.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.260 | (StatsBomb, 2024) provider annotations 0.805 0.260 | REPRODUCED | `xga.statsbomb.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.797 | trees camera-reproducible features only 0.797 0.263 | REPRODUCED | `xga.ours.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.263 | camera-reproducible features only 0.797 0.263 | REPRODUCED | `xga.ours.log_loss` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |

## 6 Conclusion

| Printed | In the paper | Status | Evidence | Run |
|---|---|---|---|---|
| 24.9 | clips of SoccerNet-GSR the chain runs at 24.9 frames per second, against | REPRODUCED | `runner.fps` | [gsr_perception/2026-10-24T195045Z](evidence/store/runs/gsr_perception/2026-10-24T195045Z) |
| 1.1 | runs at 24.9 frames per second, against 1.1 for the published baseline, | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 2, row Full Baseline) |  |
| 46.2 | stage it reaches a position-only GS-HOTA of 46.2, against 42.65; its | REPRODUCED | `gshota.pitch_only.person.HOTA` | [gsr_gshota/2026-11-18T214717Z](evidence/store/runs/gsr_gshota/2026-11-18T214717Z) |
| 42.65 | a position-only GS-HOTA of 46.2, against 42.65; its possession model is | EXTERNAL_VERIFIED | published: SoccerNet Game State Reconstruction: End-to-End Athlete Tracking and Identification on a Minimap (Table 1, row Test / Pitch ✓ Role ✗ Team ✗ Jersey ✗) |  |
| 76.3 | 42.65; its possession model is correct in 76.3% of the frames of the four | REPRODUCED | computed from metrica_events/2026-11-18T213957Z, possession_baseline/2026-11-18T215835Z |  |
| 44.3 | of the frames of the four matches, against 44.3% for a nearest-player rule; | REPRODUCED | computed from possession_baseline/2026-11-18T215835Z |  |
| 0.797 | its expected-goals model reaches an AUC of 0.797, close to the 0.805 of a | REPRODUCED | `xga.ours.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
| 0.805 | model reaches an AUC of 0.797, close to the 0.805 of a commercial provider on | REPRODUCED | `xga.statsbomb.auc` | [xg_analysis/2026-10-20T050704Z](evidence/store/runs/xg_analysis/2026-10-20T050704Z) |
