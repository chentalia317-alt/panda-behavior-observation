#!/usr/bin/env python3
"""Validate and merge raw observation CSVs into a clean table."""
import argparse, sys, glob
import pandas as pd

SCHEMA = [
    "site_id","clip_date","clip_start_local","visitor_count_est","noise_db_est",
    "shouting_event","flash_event","panda_behavior_codes","panda_visibility",
    "annotator_id"
]

def main(args):
    files = sorted(glob.glob(f"{args.input_dir.rstrip('/')}/**/*.csv", recursive=True))
    if not files:
        print("No CSV files found in", args.input_dir, file=sys.stderr)
        sys.exit(1)
    dfs = []
    for f in files:
        df = pd.read_csv(f)
        missing = [c for c in SCHEMA if c not in df.columns]
        if missing:
            print(f"[warn] {f} missing columns: {missing}")
            for col in missing:
                df[col] = pd.NA
        df = df[SCHEMA]
        dfs.append(df)
    out = pd.concat(dfs, ignore_index=True)

    # Basic validations
    out['panda_visibility'] = pd.to_numeric(out['panda_visibility'], errors='coerce').clip(0,3)
    out['visitor_count_est'] = pd.to_numeric(out['visitor_count_est'], errors='coerce').fillna(0)
    out['noise_db_est'] = pd.to_numeric(out['noise_db_est'], errors='coerce')

    out.to_csv(args.out, index=False)
    print("Wrote", args.out)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input_dir", required=True)
    p.add_argument("--out", default="data/processed/observations.csv")
    main(p.parse_args())