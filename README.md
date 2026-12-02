# risk-indices

Public deposit for the manuscript *Global Benchmarking of Microplastic Risk Indices and Complementary Spatial Screening with Index Disagreement*.

## What you can reproduce from this repository

1. **Main-text figures from deposited panel tables** (`figures/`)
2. **Adaptive BSRI aggregation from channel scores** (`scoring/`, demo included)
3. **Corpus inventory and extraction prompt** (`corpus/`)

## What is not in this repository

- The full curated site-level analysis database (N = 19,114)
- End-to-end pipelines that rebuild all ten index columns and spatial maps from raw extractions

Those materials are available from the corresponding author upon reasonable request. This deposit is sized so that figure panels and the adaptive BSRI rule can be checked without redistributing the full site table.

## Layout

```
corpus/     publication list (1,436) + occurrence-extraction prompt
figures/    panel CSV/TIF/GeoJSON + plot_fig01.py … plot_fig07.py + run_all.py
scoring/    adaptive BSRI helper + demo CSV
```

## Quick start (figures)

```bash
cd figures
pip install -r requirements.txt
python run_all.py
```

PNG outputs are written next to the scripts (ignored by git).

## Quick start (adaptive BSRI demo)

```bash
cd scoring
pip install pandas numpy
python adaptive_bsri.py
```

## Citation

Please cite the associated manuscript when reusing these materials.
