# risk-indices

Public deposit for the manuscript *Global Benchmarking of Microplastic Risk Indices and Complementary Spatial Screening with Index Disagreement*.

## FAIR scope of this repository

| Available here | Purpose |
|---|---|
| `data/sites_n_L.csv`, `data/sites_n_kg.csv` | Site-level analysis tables (N = 11,748 / 7,366) with index scores, adaptive BSRI channels/scores, and disagreement fields |
| `data/grid_2deg.csv` | 2° hotspot / outside-hotspot grid layer |
| `data/ranking_*.csv`, `bootstrap_summary.csv`, `benchmark_scoped.csv` | Ranking and benchmark summaries used in the manuscript |
| `scoring/adaptive_bsri.py` | Recompute adaptive BSRI from channel columns |
| `analysis/verify_public_tables.py` | Automated check that deposited BSRI matches the public rule |
| `figures/` | Plot-ready panel tables + scripts for main-text figures |
| `corpus/` | Publication list (1,436) + occurrence-extraction prompt |

Raw PDF drafts and the full engineering stack that rebuilds every published index from unprocessed composition blocks are not mirrored here. The deposited site tables already contain the score columns needed to audit adaptive BSRI, disagreement inputs, rankings, and map layers.

## Quick checks

```bash
# 1) Verify public site tables (row counts + adaptive BSRI)
pip install pandas numpy
python analysis/verify_public_tables.py

# 2) Redraw main-text figures from panel tables
cd figures
pip install -r requirements.txt
python run_all.py

# 3) Tiny adaptive-BSRI demo
cd ../scoring
python adaptive_bsri.py
```

## Layout

```
analysis/   verification scripts for deposited tables
corpus/     publication list + extraction prompt
data/       site, grid, and ranking tables + data dictionary
figures/    panel CSV/TIF/GeoJSON + plot_fig01.py … plot_fig07.py
scoring/    adaptive BSRI helper + demo CSV
```

## Citation

Please cite the associated manuscript when reusing these materials.
