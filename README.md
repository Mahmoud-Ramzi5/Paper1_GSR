# A Layered Methodology for Football Game-State Reconstruction and Analysis from a Single Tactical Camera

Datasets, results and recorded evidence of the paper by M. Ramzi, H. Alzain, M. G. Alkhani, M. Almajzoub,
K. A. Katbi, Z. Safi and M. Alsoos, Department of Artificial Intelligence, Faculty of Information Technology
Engineering, Damascus University.

| Folder | What it holds |
|---|---|
| [`Datasets/`](Datasets) | Datasets 10 and 11 of the paper |
| [`Paper_Reproducibility/`](Paper_Reproducibility) | The results, the recorded evidence behind every linked number, and annotated videos of Dataset 11 |

**Code and application.** This repository holds no source code. The code of the methodology, the evaluation
recipes that produced the evidence, and the MatchLens desktop application are available from the corresponding
author on request (contact details are in the paper).

## Datasets

The paper uses eleven datasets, numbered as in its Table 2. Datasets 1–9 are public and stay with their authors.

| No. | Dataset | Used for | Where |
|---|---|---|---|
| 1 | Roboflow Universe football-players-detection | training the detector | [Roboflow Universe](https://universe.roboflow.com/roboflow-jvuqo/football-players-detection-3zvbc) |
| 2 | Roboflow Universe football-field-detection | training the pitch-landmark model | [Roboflow Universe](https://universe.roboflow.com/roboflow-jvuqo/football-field-detection-f07vi) |
| 3 | TeamTrack, soccer side view | detection, tracking | [arXiv:2404.13868](https://arxiv.org/abs/2404.13868) |
| 4 | SoccerTrack v2 | detection, tracking | [arXiv:2508.01802](https://arxiv.org/abs/2508.01802) |
| 5 | SoccerNet-GSR, test split | detection, tracking, team colors, positions, speed | [SoccerNet](https://www.soccer-net.org/) |
| 6 | TS-WorldCup, test split | field registration | [TS-WorldCup.zip](https://cgv.cs.nthu.edu.tw/KpSFR_data/TS-WorldCup.zip) |
| 7 | Metrica Sports sample data | possession, events | [GitHub](https://github.com/metrica-sports/sample-data) |
| 8 | DFL / Sportec open match | possession, events | [Scientific Data](https://doi.org/10.1038/s41597-025-04505-y) |
| 9 | StatsBomb open data | expected goals | [GitHub](https://github.com/statsbomb/open-data) |
| 10 | Our annotated frames | training and validating the detector | [`Datasets/Dataset 10`](<Datasets/Dataset 10>) |
| 11 | Our tactical-camera subset | field registration, speed | [`Datasets/Dataset 11`](<Datasets/Dataset 11>) |

**Dataset 10** is in YOLO format: `images/` and `labels/` for `train`, `valid` and `test`, and `data.yaml` with the
four classes (ball, goalkeeper, player, referee). Licence: CC BY 4.0.

**Dataset 11** is five 30-second clips (1920 × 1080, 25 frames per second) without annotations. They are the sample
clips of [roboflow/sports](https://github.com/roboflow/sports), from the DFL Bundesliga Data Shootout.

## Results and evidence

* [Paper_Reproducibility/README.md](Paper_Reproducibility/README.md): the main results, what the evidence is and how
  to check it
* [Paper_Reproducibility/EVIDENCE_MAP.md](Paper_Reproducibility/EVIDENCE_MAP.md): every number of the paper and the
  recorded run behind it
* [Paper_Reproducibility/annotated_clips/](Paper_Reproducibility/annotated_clips): the five clips of Dataset 11 as
  the application shows them, with its event and statistics output
* [Paper_Reproducibility/RTX3050_RERUN.md](Paper_Reproducibility/RTX3050_RERUN.md): the runs on an RTX 3050
  laptop, including the runtime reported in the paper

To check that no recorded result was changed (Python 3, nothing to install):

```bash
git clone https://github.com/Mahmoud-Ramzi5/Paper1_GSR.git
cd Paper1_GSR/Paper_Reproducibility
python check_evidence.py
```

## Licence and citation

Every public dataset keeps its own licence; the annotated clips are derived from Dataset 11 and keep its terms.
To cite this work, see [CITATION.cff](CITATION.cff).
