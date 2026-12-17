"""Turn the hourly ERA5 downloads into one daily CSV per basin (data/era5/era5_<basin>_daily.csv).
Daily = mean for state variables, sum for accumulated ones (precipitation, radiation).
Wind direction is averaged as a vector; wave direction as a vector of unit length."""
import glob, os, zipfile, io
import numpy as np, pandas as pd
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
def hourly(name):
    with zipfile.ZipFile(os.path.join(R, "raw_era5", name)) as z:
        return pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), parse_dates=["valid_time"]).set_index("valid_time")
for basin in ("ter", "tordera"):
    a, w = hourly(f"era5_atm_{basin}_hourly.zip"), hourly(f"era5_wave_{basin}_hourly.zip")
    lat, lon = a.latitude.iloc[0], a.longitude.iloc[0]
    # ERA5 accumulations are for the hour ending at valid_time; shift 1 h so each value falls in its own day
    acc = a[["tp", "ssrd"]].shift(-1)
    d = pd.DataFrame({
        "t2m_mean_C": a.t2m.resample("D").mean() - 273.15,
        "t2m_min_C": a.t2m.resample("D").min() - 273.15,
        "t2m_max_C": a.t2m.resample("D").max() - 273.15,
        "precip_mm": acc.tp.resample("D").sum() * 1000,
        "ssrd_MJ_m2": acc.ssrd.resample("D").sum() / 1e6,
        "msl_hPa": a.msl.resample("D").mean() / 100,
        "tcc_frac": a.tcc.resample("D").mean(),
        "u10_ms": a.u10.resample("D").mean(), "v10_ms": a.v10.resample("D").mean(),
        "wind_speed_ms": np.hypot(a.u10, a.v10).resample("D").mean(),
        "swh_m": w.swh.resample("D").mean(), "swh_max_m": w.swh.resample("D").max(),
        "mwp_s": w.mwp.resample("D").mean(),
    })
    th = np.deg2rad(w.mwd)
    d["mwd_deg_from"] = (np.rad2deg(np.arctan2(np.sin(th).resample("D").mean(), np.cos(th).resample("D").mean())) % 360)
    d.index.name = "date"
    d = d.loc[: a.index.max().normalize() - pd.Timedelta(days=1)].round(4)
    d.to_csv(os.path.join(R, "era5", f"era5_{basin}_daily.csv"))
    print(basin, "atm", lat, lon, "wave", w.latitude.iloc[0], w.longitude.iloc[0], d.index.min().date(), d.index.max().date(), d.isna().sum().sum(), "NaN")
