# Analysis checks on the public deposit

```bash
pip install pandas numpy
python verify_public_tables.py
```

This check confirms:

1. Deposited site-table row counts (`11,748` n/L; `7,366` n/kg)
2. Adaptive BSRI values match recomputation from `channel_PLI` / `channel_PHI` / `channel_DRI_size`
3. Ranking and grid summary tables are present and readable

Main-text figure redrawing from panel tables remains under `../figures/run_all.py`.
