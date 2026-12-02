# -*- coding: utf-8 -*-
"""Verify deposited site tables against the adaptive BSRI rule and basic counts."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "scoring"))
from adaptive_bsri import adaptive_bsri  # noqa: E402


def check_unit(path: Path, expected_rows: int) -> None:
    df = pd.read_csv(path)
    if len(df) != expected_rows:
        raise SystemExit(f"{path.name}: expected {expected_rows} rows, got {len(df)}")

    channels = pd.DataFrame(
        {
            "PLI": df["channel_PLI"],
            "PHI": df["channel_PHI"],
            "DRI_size": df["channel_DRI_size"],
        }
    )
    # Reference = development split when available; otherwise all rows.
    if "split" in df.columns and (df["split"] == "development").any():
        ref = channels.loc[df["split"] == "development"]
    else:
        ref = channels
    got = adaptive_bsri(channels, reference=ref)["BSRI"]
    dep = pd.to_numeric(df["BSRI"], errors="coerce")
    both = got.notna() & dep.notna()
    if not both.any():
        raise SystemExit(f"{path.name}: no overlapping finite BSRI values")
    max_abs = float(np.nanmax(np.abs(got[both] - dep[both])))
    print(f"{path.name}: rows={len(df)}  BSRI overlap={int(both.sum())}  max|delta|={max_abs:.6g}")
    if max_abs > 1e-6:
        raise SystemExit(f"{path.name}: adaptive BSRI mismatch (max abs {max_abs})")


def main() -> None:
    check_unit(DATA / "sites_n_L.csv", 11748)
    check_unit(DATA / "sites_n_kg.csv", 7366)
    grid = pd.read_csv(DATA / "grid_2deg.csv")
    print(f"grid_2deg.csv: rows={len(grid)} cols={list(grid.columns)}")
    for name in [
        "ranking_scope.csv",
        "ranking_scenario.csv",
        "bootstrap_summary.csv",
        "benchmark_scoped.csv",
    ]:
        n = len(pd.read_csv(DATA / name))
        print(f"{name}: rows={n}")
    print("OK")


if __name__ == "__main__":
    main()
