# Analysis-ready tables (public deposit)

These files are the site- and grid-level analysis layer used for adaptive BSRI, index disagreement, seven-metric ranking summaries, and 2° spatial screens in the manuscript.

## `sites_n_L.csv` / `sites_n_kg.csv`

One row per site record in the abundance-unit track (`n/L` or `n/kg`).

| Column group | Examples | Notes |
|---|---|---|
| Identity / location | `paper_id`, `sample_id`, `lat_dd`, `lon_dd`, `compartment_main`, `concentration` | Coordinates are those used in mapping |
| Background | `c0_main`, `c0_stratified`, neighborhood diagnostics | Local C₀ used by load-based indices |
| Published indices | `ORI`, `ERI`, `MPERI`, `MultiMP`, `NPI`, `PHI`, `PLI`, `PRI`, `MESI` | Score columns used in benchmarking |
| Adaptive BSRI inputs | `channel_PLI`, `channel_PHI`, `channel_DRI_size`, `BSRI_inputs` | Channels after validity masks |
| Adaptive BSRI | `BSRI`, `percentile_*` | Equal mean of available channel mid-percentiles; PLI required and at least one of PHI / size DRI |
| Disagreement | `H`, `n_indices`, `index_set`, related variants | Site-level disagreement among computable indices |

Row counts: 11,748 (`n/L`) and 7,366 (`n/kg`), matching the manuscript unit tracks.

## `grid_2deg.csv`

2° aggregation used for hotspot / outside-hotspot screens (`unit`, `metric`, grid coordinates, `n`, smoothed values, hotspot flags).

## Ranking summaries

| File | Role |
|---|---|
| `ranking_scope.csv` | Mean ranks / orders by scenario scopes used in the manuscript |
| `ranking_scenario.csv` | Scenario-level ranking summary |
| `bootstrap_summary.csv` | Bootstrap summary for ranking stability |
| `benchmark_scoped.csv` | Scoped seven-metric benchmark values |

## Not deposited here

Raw PDF-level extraction drafts and the full end-to-end recomputation stack from unprocessed composition blocks. The public site tables already contain the index scores required to recompute adaptive BSRI aggregation and to audit ranking/map inputs.
