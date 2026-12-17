# NEREIDA coastal data: Ter and Tordera river mouths

Daily data, 1985-01-01 to 2026-11-29, in `nereida_coastal_daily.csv`. Columns start with `ter_` or `tordera_`. Empty cells are missing data.

## ERA5 pixels

| Basin | Atmosphere (0.25°) | Waves (0.5°, nearest sea cell) |
|---|---|---|
| Ter | 42.00 N, 3.25 E | 42.0 N, 3.5 E |
| Tordera | 41.75 N, 2.75 E | 41.5 N, 3.0 E |

## Columns

| Column | Description | Unit |
|---|---|---|
| `t2m_mean_C`, `t2m_min_C`, `t2m_max_C` | 2 m temperature, daily mean, min, max | °C |
| `precip_mm` | Total precipitation, daily sum | mm |
| `ssrd_MJ_m2` | Surface solar radiation downwards, daily sum | MJ m⁻² |
| `msl_hPa` | Mean sea level pressure | hPa |
| `tcc_frac` | Total cloud cover | 0-1 |
| `u10_ms`, `v10_ms` | 10 m wind components | m s⁻¹ |
| `wind_speed_ms` | 10 m wind speed | m s⁻¹ |
| `swh_m`, `swh_max_m` | Significant height of combined wind waves and swell, daily mean and max | m |
| `mwp_s` | Mean wave period | s |
| `mwd_deg_from` | Mean wave direction, coming from (0 = north) | degrees |
| `q_obs_m3s` | Observed discharge, ACA gauge: Ter at Torroella de Montgrí (EA080), Tordera at Fogars de la Selva (EA089) | m³ s⁻¹ |
| `q_sim_m3s` | Discharge at the mouth simulated with the NEREIDA GR4J model forced by ERA5. For the Ter it includes the release from the Sau-Susqueda-El Pasteral reservoirs and starts in August 1994 | m³ s⁻¹ |

Days are UTC. Sources: ERA5 (Copernicus Climate Change Service, doi:10.24381/cds.adbb2d47) and Agència Catalana de l'Aigua.

Contact: Daniel Mercado-Bettín, CEAB-CSIC.
