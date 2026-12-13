# Annotated clips of Dataset 11

The five clips of Dataset 11 (clips 1–5 of Table 7 in the paper) as the MatchLens application shows them. Each clip
folder holds:

| File | Content |
|---|---|
| `annotated.mp4` | the video with every detected athlete: track number, team color, confidence, direction of motion; the ball and the referees |
| `pitch_view.mp4` | the same moments on the 105 × 68 m pitch, in meters |
| `app_output/events.jsonl` | the event records of Layer 3: time, type, team, player, position on the pitch in meters, confidence |
| `app_output/stats.json`, `stats_timeline.jsonl` | the statistics at the end of the clip and over time |
| `app_output/heatmaps.json`, `heatmaps/` | the heat map of every track |
| `app_output/meta.json` | the settings of the run |
| `record.json` | the SHA-256 of the input clip, the frame counts, the GPU and the date |
| `SHA256SUMS` | the SHA-256 of every file in the folder |

| Clip | File in Dataset 11 | Frames in the videos | Events recorded | Passes | Possession share, team 1 / team 2 (%) |
|---|---|--:|--:|--:|---|
| 1 | `2e57b9_0.mp4` | 750 | 28 | 6 | 96.6 / 3.4 |
| 2 | `08fd33_0.mp4` | 750 | 57 | 13 | 38.6 / 60.1 |
| 3 | `0bfacc_0.mp4` | 750 | 35 | 7 | 0 / 100 |
| 4 | `121364_0.mp4` | 750 | 78 | 7 | 57 / 19.7 |
| 5 | `573e61_0.mp4` | 750 | 34 | 6 | 100 / 0 |

These are illustrations, not scored results. Dataset 11 has no annotations, so the events and statistics here
cannot be checked against ground truth; the scored results of the paper are in [../EVIDENCE_MAP.md](../EVIDENCE_MAP.md).
Possession shares do not always add up to 100 because time in a duel or out of play belongs to neither team.

* **Frames.** Each video holds all 750 frames of its clip, in the order of the source. The ball drawn on each frame also
  uses the next 30 frames, so that short gaps in the ball track are filled from both sides.
* **Speed.** The `fps` in `stats.json` includes drawing and writing the videos. It is not the runtime of the paper
  (Section 5.1), which is measured without drawing.
* **Version.** Rendered on 2026-12-13 on the RTX 4080 laptop with the authors' current version of the application
  (later than some of the recorded runs), on the input clips whose SHA-256 is in `record.json`.

Check a folder: `sha256sum -c SHA256SUMS` inside it.
