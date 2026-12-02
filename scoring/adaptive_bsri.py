# -*- coding: utf-8 -*-
"""
Adaptive BSRI from channel scores (minimal deposit).

Manuscript rule
---------------
- Channels: PLI (load), PHI (polymer hazard), DRI_size (size-specific DRI).
- PLI is required.
- At least one of PHI or DRI_size must be available.
- Each available channel is converted to a mid-percentile against a reference
  sample, then BSRI is the arithmetic mean of the available channel percentiles.

This script does not recompute PLI/PHI/DRI from raw compositions. Provide those
channel columns (for example from the analysis table available on request).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

CHANNELS = ("PLI", "PHI", "DRI_size")


def mid_percentile(values: pd.Series, reference: pd.Series) -> pd.Series:
    values = pd.Series(values)
    reference = pd.Series(reference)
    ref = np.sort(pd.to_numeric(reference, errors="coerce").dropna().to_numpy(dtype=float))
    out = pd.Series(np.nan, index=values.index, dtype=float)
    valid = pd.to_numeric(values, errors="coerce")
    mask = valid.notna()
    if ref.size and mask.any():
        x = valid[mask].to_numpy(dtype=float)
        out.loc[mask] = (np.searchsorted(ref, x, side="left") + np.searchsorted(ref, x, side="right")) / (
            2.0 * ref.size
        )
    return out


def adaptive_bsri(
    channels: pd.DataFrame,
    reference: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Return channel percentiles and adaptive BSRI."""
    missing = [c for c in CHANNELS if c not in channels.columns]
    if missing:
        raise ValueError(f"missing channel columns: {missing}")

    src = channels[list(CHANNELS)].apply(pd.to_numeric, errors="coerce")
    ref = src if reference is None else reference[list(CHANNELS)].apply(pd.to_numeric, errors="coerce")

    pct = pd.DataFrame(index=src.index)
    for col in CHANNELS:
        pct[f"{col}_pct"] = mid_percentile(src[col], ref[col])

    pli_ok = src["PLI"].notna()
    other_ok = src["PHI"].notna() | src["DRI_size"].notna()
    eligible = pli_ok & other_ok

    parts = pct[[f"{c}_pct" for c in CHANNELS]]
    bsri = parts.mean(axis=1, skipna=True)
    n_channels = parts.notna().sum(axis=1)
    bsri = bsri.where(eligible & n_channels.ge(2))

    out = src.copy()
    out = out.join(pct)
    out["n_channels"] = n_channels
    out["BSRI"] = bsri
    out["eligible"] = eligible
    return out


def demo(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    return adaptive_bsri(df)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).with_name("demo_channels.csv"),
        help="CSV with columns PLI, PHI, DRI_size",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("demo_channels_bsri.csv"),
    )
    args = parser.parse_args()
    result = demo(args.input)
    result.to_csv(args.output, index=False, encoding="utf-8-sig")
    print(result.to_string(index=False))
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
