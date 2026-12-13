# Results and evidence

This folder holds the results of the paper and the recorded run behind every linked number. It holds no source code:
the code, the evaluation recipes and the application are available from the corresponding author on request. The
datasets are described in the [main README](../README.md).

| | |
|---|---|
| [EVIDENCE_MAP.md](EVIDENCE_MAP.md) ([.csv](EVIDENCE_MAP.csv)) | every number printed in the paper, and the run behind it |
| [evidence/store/reports/paper1.md](evidence/store/reports/paper1.md) | the check of every linked number against its run |
| [annotated_clips/](annotated_clips) | the five clips of Dataset 11 as the application shows them |
| [RTX3050_RERUN.md](RTX3050_RERUN.md) | the runs on an RTX 3050 laptop, next to the recorded ones |
| [check_evidence.py](check_evidence.py) | checks that no recorded result was changed (the only script here) |

## The results

| Paper | Result | Ours | Compared with | Recorded run |
|---|---|--:|---|---|
| 5.1, Table 3 | full chain, frames per second (RTX 3050 laptop) | 37.1 | 25 in broadcast video | `runtime/2026-12-02T033017Z` |
| 5.1 | same, on the SoccerNet-GSR test clips | 24.9 | 1.1, GSR baseline | `gsr_perception/2026-10-24T195045Z` |
| 5.3.1, Table 5 | player detection, precision (%) | 89.8 | – | `gsr_perception/2026-10-24T195045Z` |
| 5.3.2, Table 6 | tracking on TeamTrack, HOTA | 45.9 | 59.3, ByteTrack fine-tuned on TeamTrack | `teamtrack_boxconv/2026-11-13T154357Z` |
| 5.3.2, Table 6 | tracking on SoccerNet-GSR, HOTA | 41.7 | 57.64, GSR baseline | `gsr_gshota/2026-10-20T074340Z` |
| 5.3.3, Table 7 | NBJW fitted every 15th frame, with our propagation (m) | 0.34 | 0.78, held still | `field_registration/2026-10-24T205232Z` |
| 5.3.4 | team correct when given (%) | 87.1 | – | `gsr_perception/2026-10-24T195045Z` |
| 5.4.1, Table 9 | athlete positions, position-only GS-HOTA | 46.2 | 42.65, GSR baseline | `gsr_gshota/2026-11-18T214717Z` |
| 5.4.2, Table 10 | correct possession state (% of frames) | 76.3 | 44.3, nearest-player rule | `metrica_events/2026-11-18T213957Z`, `possession_baseline/2026-11-18T215835Z` |
| 5.5.1, Table 11 | passes, F1 | 71.0 | 89.0, Bischofberger et al. | `metrica_protocol/2026-11-18T213421Z` |
| 5.5.1, Table 11 | shots, F1 | 57.9 | 65.0, Bischofberger et al. | `metrica_protocol/2026-11-18T213421Z` |
| 5.5.2, Table 13 | expected goals, AUC | 0.797 | 0.805, StatsBomb | `xg_analysis/2026-10-20T050704Z` |

The paper prints 365 numbers (reference, section, figure and table numbers excluded):

| | Numbers |
|---|--:|
| reproduced by a recorded run, at the printed precision | 244 |
| quoted from another paper and found in that paper's PDF | 15 |
| different from the evidence | 0 |
| not linked to a run: settings, dataset sizes, hardware, and other results quoted from other papers | 106 |

## The evidence

Every measurement was made by a **recipe**, a script that runs the methodology on a dataset and scores it. Each run
of a recipe wrote one folder, `evidence/store/runs/<recipe>/<UTC time>/`:

| File | Content |
|---|---|
| `metrics.json` | the results |
| `manifest.json` | the parameters and commands, the computer (GPU, CPU, driver), and the SHA-256 of every input file |
| `log.txt`, `outputs/` | everything the run printed, and the scorer's own files |
| `packages.txt` | the version of every installed package |
| `SHA256SUMS` | the SHA-256 of all the files above |

[`evidence/store/ledger.jsonl`](evidence/store/ledger.jsonl) lists the 100 runs in order, and each line contains the
hash of the line before it. Changing a result, or deleting or inserting a run, breaks that chain.

**Computer.** 91 runs were made on a laptop with an NVIDIA RTX 4080 Laptop GPU (12 GB) and an AMD Ryzen 9 7940HS,
set to a low-power mode: the GPU was limited to 80 W (recorded in every run's `manifest.json`), although this laptop
allows up to 125 W. Other laptops run the RTX 4080 Laptop GPU at up to 175 W; we did not test those. The other 9 runs,
including the runtime of the full chain in the paper, were made on a laptop with an NVIDIA RTX 3050 Laptop GPU (4 GB)
and an AMD Ryzen 7 5800H; see [RTX3050_RERUN.md](RTX3050_RERUN.md).

**Find the run behind a number.** Look the number up in [EVIDENCE_MAP.md](EVIDENCE_MAP.md); it gives the run folder
and the key in that run's `metrics.json`. Numbers computed from several runs (for example the 76.3% over four matches)
name their formula in [the report](evidence/store/reports/paper1.md). Values quoted from other papers, with the exact
PDF version, table and SHA-256 of the PDF, are in [`evidence/external/published.yaml`](evidence/external/published.yaml).

**Check that nothing was changed.** Python 3, nothing to install:

```bash
python check_evidence.py
```

```
OK: 100 runs, ledger chain intact, every file matches its SHA-256
```

Without Python, each run folder can be checked on its own with `sha256sum -c SHA256SUMS`.
