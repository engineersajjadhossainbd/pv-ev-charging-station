"""CLI: size a PV EV-charging station from a JSON config, simulate a day, plot.
Usage: python -m pv_ev.cli --config examples/dhaka_station.json --out results/
"""
from __future__ import annotations
import argparse, json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .model import StationConfig, size_station, simulate_day

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=None); ap.add_argument("--out", default="results")
    args = ap.parse_args(argv)
    cfg = StationConfig(**json.load(open(args.config))) if args.config else StationConfig()
    sizing = size_station(cfg); day = simulate_day(cfg, sizing)
    os.makedirs(args.out, exist_ok=True)
    summary = {k: v for k, v in sizing.items() if k != "config"}
    summary.update({k: round(day[k], 2) for k in
                    ("grid_import_kwh", "curtailed_kwh", "pv_energy_kwh")})
    json.dump({"sizing": sizing, "day_summary": summary},
              open(os.path.join(args.out, "metrics.json"), "w"), indent=2)
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(day["hours"], day["pv_kw"], label="PV power (kW)")
    ax.plot(day["hours"], day["load_kw"], label="EV charging load (kW)")
    ax.set_xlabel("Hour of day"); ax.set_ylabel("Power (kW)")
    ax2 = ax.twinx(); ax2.plot(day["hours"], day["battery_soc"] * 100, "g--", label="Battery SOC (%)")
    ax2.set_ylabel("Battery SOC (%)")
    ax.set_title("PV EV-charging station: simulated day (clear-sky model)")
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(args.out, "results.png"), dpi=150)
    print(json.dumps(summary, indent=2)); return summary

if __name__ == "__main__":
    main()
