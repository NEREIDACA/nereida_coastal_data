# Daily discharge simulated by the NEREIDA GR4J model forced with ERA5 (Open-Meteo series).
# Needs the NEREIDA main repository (model code, parameters, meteo). Usage: Rscript 04_run_gr4j.R /path/to/NEREIDA/main
args <- commandArgs(trailingOnly = TRUE)
main <- if (length(args)) args[1] else "~/Documents/NEREIDA/claude/main"
out  <- file.path(dirname(normalizePath(sub("--file=", "", grep("--file=", commandArgs(), value = TRUE)))), "..", "data", "gr4j_era5")
source(file.path(main, "codes/functions.R"))
cases <- list(
  ter_lower_basin = list(meteo = "ter_gola",      area = 1713.5, par = "calibration/gr4j_final/par_ter_gola.RData"),
  tordera_coast   = list(meteo = "tordera_coast", area = 895.1,  par = "calibration/tordera/models/river/gr4j_sm/fogars/par_tordera_fogars_N1_AFALSE_SKGE.RData"))
for (nm in names(cases)) {
  cs <- cases[[nm]]
  met <- read.csv(file.path(main, "seasonal/data/reanalysis", paste0("meteo-soil_dailydata_", cs$meteo, ".csv")))
  load(file.path(main, cs$par))  # provides best_params
  sim <- GR4J_with_SM(best_params, met$pr, met$temperature_2m, met$pet, assimilate = FALSE, warmup = 1825, snow_method = 2, q_up = NULL)
  d <- data.frame(date = as.Date(met$date), Q_sim_m3s = round(sim$streamflow * cs$area * 1e6 / (1000 * 86400), 4))
  d <- d[complete.cases(d), ]
  write.csv(d, file.path(out, paste0("q_sim_", nm, "_gr4j_era5.csv")), quote = FALSE, row.names = FALSE)
  cat(nm, format(range(d$date)), nrow(d), "\n")
}
