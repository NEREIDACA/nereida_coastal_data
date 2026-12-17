"""Ter discharge at the mouth = river release below El Pasteral + GR4J runoff of the lower basin.
Release: ACA gauge EA060 (la Cellera de Ter, Pasteral I) when it has data. On missing days and after the
gauge record ends, Susqueda outflow minus the typical Ter-Llobregat diversion taken at El Pasteral
(median of Susqueda outflow minus EA060, by calendar month, 2016-2025), floored at zero.
Usage: python 05_ter_total_at_mouth.py /path/to/NEREIDA/main"""
import os, sys
import pandas as pd
main = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/Documents/NEREIDA/claude/main")
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
g = pd.read_csv(os.path.join(main, "calibration/ter/data/water/postdam/q_aca_postdam_ter.csv"), parse_dates=["date"]).groupby("date").value.mean()
b = pd.read_csv(os.path.join(main, "observation/balance_susqueda.csv"))
b["date"] = pd.to_datetime(b.date, format="%m/%d/%Y", errors="coerce")
b = b.dropna(subset=["date"])
qo = pd.to_numeric(b.q_out, errors="coerce").groupby(b.date).mean()
sim = pd.read_csv(os.path.join(R, "gr4j_era5", "q_sim_ter_lower_basin_gr4j_era5.csv"), parse_dates=["date"]).set_index("date").Q_sim_m3s
diff = (qo - g).dropna().loc["2016":"2025"]
div = diff.groupby(diff.index.month).median()
est = (qo - qo.index.month.map(div).values).clip(lower=0)
idx = sim.index
rel = g.reindex(idx)
src = pd.Series("EA060_gauge", index=idx).where(rel.notna(), "susqueda_outflow_minus_diversion")
rel = rel.fillna(est.reindex(idx))
src[rel.isna()] = "missing"
out = pd.DataFrame({"Q_release_pasteral_m3s": rel.round(4), "Q_sim_lower_basin_m3s": sim,
                    "Q_total_mouth_m3s": (rel + sim).round(4), "release_source": src})
out.index.name = "date"
out.to_csv(os.path.join(R, "gr4j_era5", "q_ter_mouth_release_plus_gr4j_era5.csv"))
print("diversion by month (m3/s):", div.round(2).to_dict())
print(out.release_source.value_counts().to_dict(), out.index.min().date(), out.index.max().date())
obs = pd.read_csv(os.path.join(R, "discharge", "q_ter_torroella_EA080_daily.csv"), parse_dates=["date"]).groupby("date").value.mean()
c = pd.concat([out.Q_total_mouth_m3s, obs], axis=1, keys=["sim", "obs"]).dropna()
kge = lambda s, o: 1 - (((s.corr(o) - 1) ** 2 + (s.std() / o.std() - 1) ** 2 + (s.mean() / o.mean() - 1) ** 2) ** 0.5)
print("vs Torroella EA080: n", len(c), "KGE daily", round(kge(c.sim, c.obs), 2), "KGE monthly", round(kge(*[c.resample('ME').mean()[k] for k in ('sim','obs')]), 2), "bias %", round(100 * (c.sim.mean() / c.obs.mean() - 1), 1))
