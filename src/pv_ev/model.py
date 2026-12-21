"""Photovoltaic EV-charging station sizing, simulation and economics.

Clear-sky irradiance model + panel/battery sizing + life-cycle cost (LCOE).
All inputs are configurable; defaults are illustrative Dhaka-like values,
not measurements. Companion code to the BRAC University thesis
"Design of a Photovoltaic Based Electric Vehicle (EV) Charging Station" (2021).
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
import numpy as np

@dataclass
class StationConfig:
    daily_ev_energy_kwh: float = 120.0      # energy delivered to EVs per day
    peak_sun_hours: float = 4.6             # equivalent full-sun hours/day
    panel_watt: float = 550.0               # Wp per module
    system_efficiency: float = 0.82         # inverter, wiring, soiling, temp
    autonomy_days: float = 0.5              # battery autonomy
    battery_dod: float = 0.85               # usable depth of discharge
    panel_cost_per_wp_usd: float = 0.32
    battery_cost_per_kwh_usd: float = 180.0
    bos_cost_fraction: float = 0.35         # balance-of-system vs panel+battery
    opex_fraction_per_year: float = 0.015
    lifetime_years: int = 20
    discount_rate: float = 0.06
    grid_price_usd_kwh: float = 0.11

def size_station(cfg: StationConfig) -> dict:
    """Size PV array and battery for the requested daily EV energy."""
    required_kwp = cfg.daily_ev_energy_kwh / (cfg.peak_sun_hours * cfg.system_efficiency)
    n_panels = int(np.ceil(required_kwp * 1000 / cfg.panel_watt))
    installed_kwp = n_panels * cfg.panel_watt / 1000
    daily_yield = installed_kwp * cfg.peak_sun_hours * cfg.system_efficiency
    battery_kwh = cfg.daily_ev_energy_kwh * cfg.autonomy_days / cfg.battery_dod
    capex = (installed_kwp * 1000 * cfg.panel_cost_per_wp_usd
             + battery_kwh * cfg.battery_cost_per_kwh_usd)
    capex *= (1 + cfg.bos_cost_fraction)
    annual_energy = daily_yield * 365
    # LCOE with discounted costs and energy
    years = np.arange(1, cfg.lifetime_years + 1)
    disc = (1 + cfg.discount_rate) ** -years
    degradation = 0.995 ** years
    npv_cost = capex + float(np.sum(capex * cfg.opex_fraction_per_year * disc))
    npv_energy = float(np.sum(annual_energy * degradation * disc))
    lcoe = npv_cost / npv_energy
    annual_saving = annual_energy * cfg.grid_price_usd_kwh - capex * cfg.opex_fraction_per_year
    payback = capex / annual_saving if annual_saving > 0 else float("inf")
    return {"required_kwp": round(required_kwp, 2), "n_panels": n_panels,
            "installed_kwp": round(installed_kwp, 2),
            "daily_yield_kwh": round(daily_yield, 1),
            "battery_kwh": round(battery_kwh, 1),
            "capex_usd": round(capex, 0), "annual_energy_kwh": round(annual_energy, 0),
            "lcoe_usd_kwh": round(lcoe, 4), "simple_payback_years": round(payback, 1),
            "config": asdict(cfg)}

def clear_sky_irradiance(hours: np.ndarray, peak_w_m2: float = 950.0,
                         sunrise: float = 6.0, sunset: float = 18.0) -> np.ndarray:
    """Simple sinusoidal clear-sky global irradiance profile (W/m^2)."""
    h = np.asarray(hours, dtype=float)
    x = (h - sunrise) / (sunset - sunrise)
    return np.where((x > 0) & (x < 1), peak_w_m2 * np.clip(np.sin(np.pi * x), 0, None) ** 1.2, 0.0)

def simulate_day(cfg: StationConfig, sizing: dict, dt_h: float = 0.25) -> dict:
    """Hourly-resolution day simulation: PV power, EV load, battery SOC."""
    hours = np.arange(0, 24, dt_h)
    irr = clear_sky_irradiance(hours)
    pv_kw = sizing["installed_kwp"] * irr / 1000 * cfg.system_efficiency
    # EV charging demand concentrated 08:00-20:00 (trapezoid), scaled to daily energy
    load_shape = np.clip(1 - np.abs(hours - 14) / 7, 0, 1)
    load_kw = load_shape / (load_shape.sum() * dt_h) * cfg.daily_ev_energy_kwh
    cap = sizing["battery_kwh"]; soc = np.empty_like(hours); energy = cap * 0.5
    grid_import = np.zeros_like(hours); curtailed = np.zeros_like(hours)
    for i in range(len(hours)):
        net = (pv_kw[i] - load_kw[i]) * dt_h
        if net >= 0:
            charge = min(net, cap - energy); energy += charge; curtailed[i] = net - charge
        else:
            discharge = min(-net, energy); energy -= discharge
            grid_import[i] = -net - discharge
        soc[i] = energy / cap if cap > 0 else 0
    return {"hours": hours, "irradiance_w_m2": irr, "pv_kw": pv_kw, "load_kw": load_kw,
            "battery_soc": soc, "grid_import_kwh": float(grid_import.sum()),
            "curtailed_kwh": float(curtailed.sum()),
            "pv_energy_kwh": float(pv_kw.sum() * dt_h)}
