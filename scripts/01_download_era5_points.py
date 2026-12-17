"""Hourly ERA5 at the pixel closest to each river mouth (CDS point time-series product).
Atmospheric variables use the 0.25 deg grid; waves use the 0.5 deg wave grid at the nearest sea cell.
Needs a CDS account and ~/.cdsapirc. Usage: python 01_download_era5_points.py [end_date]"""
import cdsapi, os, sys
END = sys.argv[1] if len(sys.argv) > 1 else "2026-11-30"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "raw_era5")
ATM = ["total_precipitation", "10m_u_component_of_wind", "10m_v_component_of_wind",
       "surface_solar_radiation_downwards", "2m_temperature", "mean_sea_level_pressure", "total_cloud_cover"]
WAV = ["significant_height_of_combined_wind_waves_and_swell", "mean_wave_direction", "mean_wave_period"]
# river mouths: Ter 42.04N 3.20E (snaps to 42.00, 3.25), Tordera 41.65N 2.78E (snaps to 41.75, 2.75)
POINTS = {"ter":     {"atm": (42.04, 3.20), "wave": (42.0, 3.5)},
          "tordera": {"atm": (41.65, 2.78), "wave": (41.5, 3.0)}}
c = cdsapi.Client()
for basin, p in POINTS.items():
    for kind, vars_ in (("atm", ATM), ("wave", WAV)):
        f = os.path.join(OUT, f"era5_{kind}_{basin}_hourly.zip")
        if os.path.exists(f): continue
        lat, lon = p[kind]
        c.retrieve("reanalysis-era5-single-levels-timeseries",
                   {"variable": vars_, "location": {"latitude": lat, "longitude": lon},
                    "date": [f"1985-01-01/{END}"], "data_format": "csv"}, f)
