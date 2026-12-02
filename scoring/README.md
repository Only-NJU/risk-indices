# Scoring (minimal deposit)

## What is included

| File | Role |
|------|------|
| `adaptive_bsri.py` | Adaptive BSRI from channel scores (PLI required; PHI and/or size DRI) |
| `demo_channels.csv` | Tiny example input |
| `demo_channels_bsri.csv` | Written when you run the demo |

## Reproduce the demo

```bash
pip install pandas numpy
python adaptive_bsri.py
```

## What is not included

- The full site-level analysis table (N = 19,114) used for manuscript ranks and maps
- End-to-end recomputation of all ten published indices from raw polymer/shape/size blocks

Those materials may be requested from the corresponding author. This folder documents the adaptive BSRI aggregation rule used in the manuscript once channel scores are available.
