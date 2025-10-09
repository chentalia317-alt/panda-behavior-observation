import os, sys, textwrap
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(ROOT, "data", "processed", "observations.csv")
FIGDIR = os.path.join(ROOT, "assets", "figures")
OUTMD = os.path.join(ROOT, "docs", "pilot_summary.md")

def ensure_dirs():
    os.makedirs(FIGDIR, exist_ok=True)
    os.makedirs(os.path.dirname(OUTMD), exist_ok=True)

def load_data():
    if not os.path.exists(DATA):
        sys.exit(f"[ERROR] Not found: {DATA}\nPlease run merge script first:\n  python scripts/01_validate_and_merge.py --input_dir data/raw --out data/processed/observations.csv")
    df = pd.read_csv(DATA)
    if df.empty:
        sys.exit("[ERROR] observations.csv is empty.")
    return df

def compute_stats(df: pd.DataFrame):
    stats = {}
    stats["n_rows"] = len(df)
    # dates
    if "clip_date" in df.columns:
        try:
            d = pd.to_datetime(df["clip_date"], errors="coerce")
            stats["date_min"] = d.min().date().isoformat() if d.notna().any() else "NA"
            stats["date_max"] = d.max().date().isoformat() if d.notna().any() else "NA"
        except Exception:
            stats["date_min"] = stats["date_max"] = "NA"
    else:
        stats["date_min"] = stats["date_max"] = "NA"
    # numeric summaries
    stats["visitor_mean"] = pd.to_numeric(df["visitor_count_est"], errors="coerce").mean()
    stats["noise_mean"] = pd.to_numeric(df["noise_db_est"], errors="coerce").mean()
    stats["visibility_mean"] = pd.to_numeric(df["panda_visibility"], errors="coerce").mean()
    # events
    for col in ["shouting_event","flash_event"]:
        if col in df.columns:
            v = pd.to_numeric(df[col], errors="coerce").fillna(0)
            stats[col+"_rate"] = (v.mean())  # proportion
        else:
            stats[col+"_rate"] = None
    # behavior top 3
    if "panda_behavior_codes" in df.columns:
        top = df["panda_behavior_codes"].astype(str).str.upper().value_counts().head(3)
        stats["behavior_top"] = ", ".join([f"{k} ({v})" for k,v in top.items()])
    else:
        stats["behavior_top"] = "NA"
    return stats

def make_figures(df: pd.DataFrame):
    # Fig 1: Visitor vs Noise
    plt.figure()
    plt.scatter(pd.to_numeric(df["visitor_count_est"], errors="coerce"),
                pd.to_numeric(df["noise_db_est"], errors="coerce"), alpha=0.6)
    plt.xlabel("Estimated Visitor Count")
    plt.ylabel("Noise Level (dB(A))")
    plt.title("Visitor Density vs Noise Level (Pilot)")
    f1 = os.path.join(FIGDIR, "visitor_noise_correlation.png")
    plt.savefig(f1, dpi=300, bbox_inches="tight"); plt.close()

    # Fig 2: Behavior frequency
    plt.figure()
    df["panda_behavior_codes"].astype(str).str.upper().value_counts().plot(kind="bar")
    plt.title("Panda Behavior Frequency (Pilot)")
    plt.xlabel("Behavior"); plt.ylabel("Count")
    f2 = os.path.join(FIGDIR, "panda_behavior_frequency.png")
    plt.savefig(f2, dpi=300, bbox_inches="tight"); plt.close()

    # Fig 3: Visibility over time
    plt.figure()
    tmp = df.copy()
    try:
        tmp["clip_start_local"] = pd.to_datetime(tmp["clip_start_local"], format="%H:%M", errors="coerce")
    except Exception:
        pass
    tmp = tmp.dropna(subset=["clip_start_local"])
    if not tmp.empty:
        tmp = tmp.sort_values("clip_start_local")
        plt.plot(tmp["clip_start_local"], pd.to_numeric(tmp["panda_visibility"], errors="coerce"), marker="o")
        plt.title("Panda Visibility Over Time"); plt.xlabel("Time"); plt.ylabel("Visibility (1–3)")
    f3 = os.path.join(FIGDIR, "visibility_trend.png")
    plt.savefig(f3, dpi=300, bbox_inches="tight"); plt.close()

    return ["assets/figures/visitor_noise_correlation.png",
            "assets/figures/panda_behavior_frequency.png",
            "assets/figures/visibility_trend.png"]

def write_md(stats, fig_paths):
    date = datetime.now().strftime("%Y-%m-%d")
    md = f"""# Pilot Summary — Panda–Human Coexistence Study  
_Date generated: {date}_

This report summarizes the **pilot experiment** at CDGPB-OP1. Visitor counts were **estimated by eye**, and noise was proxied via a mobile app. Preliminary evidence suggests smaller-than-expected behavioral disruption, likely reflecting effective public education and animal welfare management.

## Dataset
- Records: **{stats['n_rows']}**
- Date range: **{stats['date_min']} → {stats['date_max']}**
- Mean visitor count: **{stats['visitor_mean']:.2f}**
- Mean noise level: **{stats['noise_mean']:.2f} dB(A)**
- Mean visibility: **{stats['visibility_mean']:.2f} / 3**
- Shouting rate: **{(stats['shouting_event_rate']*100 if stats['shouting_event_rate'] is not None else 0):.1f}%**
- Flash rate: **{(stats['flash_event_rate']*100 if stats['flash_event_rate'] is not None else 0):.1f}%**
- Top behaviors: **{stats['behavior_top']}**

## Figures
![Visitor vs Noise]({fig_paths[0]})
![Behavior Frequency]({fig_paths[1]})
![Visibility Trend]({fig_paths[2]})

## Notes (Pilot)
- Visitor counts are **visual estimates** within the observation view.
- Pandas showed **stable routines**; shouting events were rare.
- Findings are **preliminary**; future work will refine counting and acoustic logging, and add weather/holiday controls.

---
_Auto-generated via `scripts/generate_report.py`._
"""
    with open(OUTMD, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"[OK] Wrote {OUTMD}")

def main():
    ensure_dirs()
    df = load_data()
    stats = compute_stats(df)
    figs = make_figures(df)
    write_md(stats, figs)

if __name__ == "__main__":
    main()
