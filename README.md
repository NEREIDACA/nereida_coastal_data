# NEREIDA coastal data: Ter and Tordera river mouths

Daily meteorology, waves and observed river discharge at the mouths of the Ter and the Tordera (Catalonia), for work in the coastal zone. Prepared by the NEREIDA project (CEAB-CSIC), funded by the Agència Catalana de l'Aigua (ACA).

## Contents

| Folder | What | Period |
|---|---|---|
| `data/era5/` | Daily ERA5 at the pixel closest to each mouth: the variables requested for coastal work | 1985-01-01 to 2026-11-29 |
| `data/raw_era5/` | The hourly ERA5 downloads the daily files are built from | 1985 to 2026-11 |
| `data/openmeteo_era5/` | Daily ERA5 from Open-Meteo used by the NEREIDA hydrological models (adds humidity, ET0, soil temperature and moisture) | 1985-01-01 to 2026-10-31 |
| `data/discharge/` | Observed daily discharge from ACA gauges | see below |
| `data/gr4j_era5/` | Daily discharge simulated by the NEREIDA GR4J model forced with ERA5 (use instead of ERA5 surface runoff) | 1990-01-01 to 2025-10-31 |
| `scripts/` | Code to download and rebuild everything | |

## ERA5 pixels

| Basin | River mouth | Atmosphere pixel (0.25°) | Wave pixel (0.5°, sea) |
|---|---|---|---|
| Ter | 42.04 N, 3.20 E | 42.00 N, 3.25 E | 42.0 N, 3.5 E |
| Tordera | 41.65 N, 2.78 E | 41.75 N, 2.75 E | 41.5 N, 3.0 E |

Waves come from the ERA5 ocean-wave model, which has a coarser grid and only sea cells, so the wave pixel is the nearest sea cell, offshore of the mouth.

## Variables in `data/era5/era5_<basin>_daily.csv`

| Column | ERA5 variable | Daily value | Unit |
|---|---|---|---|
| `t2m_mean_C`, `t2m_min_C`, `t2m_max_C` | 2m_temperature | mean, min, max of hourly | °C |
| `precip_mm` | total_precipitation | sum | mm |
| `ssrd_MJ_m2` | surface_solar_radiation_downwards | sum | MJ m⁻² |
| `msl_hPa` | mean_sea_level_pressure | mean | hPa |
| `tcc_frac` | total_cloud_cover | mean | 0-1 |
| `u10_ms`, `v10_ms` | 10m_u/v_component_of_wind | mean | m s⁻¹ |
| `wind_speed_ms` | from u10, v10 | mean of hourly speed | m s⁻¹ |
| `swh_m`, `swh_max_m` | significant_height_of_combined_wind_waves_and_swell | mean, max | m |
| `mwp_s` | mean_wave_period | mean | s |
| `mwd_deg_from` | mean_wave_direction | vector mean | degrees, direction waves come from (0 = north) |

Days are UTC. Accumulated variables (precipitation, radiation) are assigned to the day in which the hour falls. u10 and v10 follow the meteorological convention: positive u blows towards the east, positive v towards the north.

## Discharge

| File | ACA gauge | Location | Distance to mouth | Period |
|---|---|---|---|---|
| `q_ter_torroella_EA080_daily.csv` | EA080, Torroella de Montgrí | 42.035 N, 3.125 E | about 6 km | 2001-06-01 to 2025-07-08 |
| `q_tordera_fogars_EA089_daily.csv` | EA089, Fogars de la Selva (Can Simó) | 41.739 N, 2.694 E | about 10 km | 1993-01-01 to 2025-09-25 |

Daily mean discharge in m³ s⁻¹, from the ACA "Consulta de dades del medi". Values are as downloaded; there are gaps. The Ter at Torroella is regulated by the Sau, Susqueda and El Pasteral reservoirs and by the Colomers and Pasteral diversions. There is no gauge closer to the Tordera mouth.

## Simulated discharge (GR4J forced by ERA5)

Daily discharge in m³ s⁻¹ from the NEREIDA GR4J model (with soil moisture and CemaNeige snow), forced with the Open-Meteo ERA5 series in `data/openmeteo_era5/`, after a five-year warm-up. It gives a continuous series without the gaps of the gauges, and it is the river input to use for the coast instead of ERA5 surface runoff.

| File | Catchment | Area | Notes |
|---|---|---|---|
| `q_sim_tordera_coast_gr4j_era5.csv` | Whole Tordera to the mouth | 895.1 km² | Parameters calibrated at Fogars (EA089) |
| `q_sim_ter_lower_basin_gr4j_era5.csv` | Lower Ter, below the El Pasteral dam | 1713.5 km² | Natural runoff of the lower basin only. It does not include water released by Sau, Susqueda and El Pasteral, so it is not the total flow at the mouth |

## Rebuilding

Needs a Copernicus CDS account with `~/.cdsapirc`, and Python with `cdsapi`, `pandas` and `numpy`.

```bash
python scripts/01_download_era5_points.py 2026-11-30   # atmosphere and waves, point time series
python scripts/03_make_daily.py                         # builds data/era5/*.csv
```

## Citation

Hersbach, H. et al. (2023): ERA5 hourly data on single levels from 1940 to present. Copernicus Climate Change Service (C3S) Climate Data Store, doi:10.24381/cds.adbb2d47. Discharge: Agència Catalana de l'Aigua.

Contact: Daniel Mercado-Bettín, CEAB-CSIC.
