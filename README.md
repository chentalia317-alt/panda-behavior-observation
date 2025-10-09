# 🐼 Panda–Human Coexistence Database

**An open dataset exploring how visitor density and noise affect giant panda behavior and visibility.**

---

## Overview
This repository contains field and picture-coded observations collected at the **Chengdu Research Base of Giant Panda Breeding (CDGPB-OP1)**.  
Data were recorded every 5 minutes using direct observation and smartphone-based noise measurements.

| Date | Site | Duration | Interval | Records |
|------|------|-----------|-----------|----------|
| 2025-01-09 | Outdoor Observation Point #1 | 11:00–12:00 | 5 min | 94 rows |

---

## 📂 Repository Structure
data/
raw/          # Original CSVs (one per observation session)
processed/    # Cleaned and merged data
docs/           # Methodology, data dictionary, behavior codebook
scripts/        # Validation and merge scripts
notebooks/      # Jupyter notebooks for analysis
assets/         # Figures, diagrams
.github/        # Issue templates and workflows
---

## 🔍 Data Model
| Variable | Type | Description |
|-----------|------|-------------|
| `site_id` | string | Observation site ID (CDGPB-OP1) |
| `clip_date` | date | Date of observation |
| `clip_start_local` | time | Start time (local) |
| `visitor_count_est` | int | Estimated visitors visible |
| `noise_db_est` | float | Noise proxy (dB(A)) |
| `shouting_event` | int (0/1) | Tourist shouting observed |
| `flash_event` | int (0/1) | Flash photography observed |
| `panda_behavior_codes` | string | Panda behavior (REST, HIDE, PACE, etc.) |
| `panda_visibility` | int (0–3) | 0=not visible, 3=fully visible |
| `annotator_id` | string | Observer initials |

Full definitions in [`docs/data_dictionary.csv`](docs/data_dictionary.csv).

---

## ⚙️ Quickstart
1. **Install dependencies**
   ```bash
   pip install pandas
   git lfs install
2.	Validate and merge
python scripts/01_validate_and_merge.py --input_dir data/raw --out data/processed/observations.csv

## Example Analysis Ideas
	•	Correlation between visitor count and panda visibility
	•	Time-based activity trends (REST vs PLAY vs HIDE)
	•	Noise level distribution across weekdays vs weekends
	•	Impact of shouting or flash on visibility drops

⸻

## Preliminary Observations(pilot study)

P---

## 🧩 Preliminary Observations (Pilot Study)

This dataset represents a **pilot experiment** conducted on 9 January 2025 at the Chengdu Research Base of Giant Panda Breeding (CDGPB-OP1).  
The goal was to test the feasibility of human–panda coexistence observations and evaluate whether visitor behaviors noticeably affect panda activity patterns.

Preliminary findings suggest that **the behavioral response of pandas to human presence was smaller than initially expected**.  
Although visitor density fluctuated during the hour, most tourists maintained quiet, rule-abiding behavior, and shouting events were rare.  
Sound levels stayed within a moderate range (≈60–70 dB(A)), and pandas appeared to maintain their natural routines—feeding, resting, and playing—without visible signs of disturbance.

These results indicate that **public education and animal welfare management at the Chengdu base have been effective**, and that the observed pandas may have become partly habituated to regular visitor exposure.  
This pilot phase thus serves as a baseline for future, larger-scale behavioral and acoustic analyses.

> Note: Visitor counts were **estimated by eye** within the camera’s field of view.  
> Subsequent datasets may incorporate automated counting, decibel logging, or weather-related controls to improve precision and reproducibility.

---

## 📄 Pilot Summary (by a high-school student)
This repository documents a **pilot** observation project using simple methods  
(manual head counts, phone-based noise app).  
Read the one-page report here: [`docs/pilot_summary.md`](docs/pilot_summary.md)

### Preview
![Visitor vs Noise](assets/figures/visitor_noise_correlation.png)


## ✍️ Citation

If you use this dataset, please cite:

Chen, T. (2025). Panda–Human Coexistence Database (v0.1). GitHub repository.
https://github.com/yourusername/PANDA-BEHAVIOR-OBSERVATION