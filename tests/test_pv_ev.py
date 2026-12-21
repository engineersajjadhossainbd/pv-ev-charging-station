import numpy as np
from pv_ev.model import StationConfig, size_station, simulate_day, clear_sky_irradiance

def test_sizing_meets_demand():
    cfg = StationConfig(daily_ev_energy_kwh=120)
    s = size_station(cfg)
    assert s["daily_yield_kwh"] >= 120
    assert s["n_panels"] > 0 and s["battery_kwh"] > 0
    assert 0 < s["lcoe_usd_kwh"] < 1.0

def test_bigger_demand_bigger_station():
    small = size_station(StationConfig(daily_ev_energy_kwh=60))
    big = size_station(StationConfig(daily_ev_energy_kwh=240))
    assert big["installed_kwp"] > small["installed_kwp"] * 3

def test_irradiance_profile():
    irr = clear_sky_irradiance(np.array([0, 6, 12, 18, 23], dtype=float))
    assert irr[0] == 0 and irr[2] > 900 and irr[4] == 0

def test_day_simulation_energy_balance():
    cfg = StationConfig(); s = size_station(cfg); day = simulate_day(cfg, s)
    assert day["pv_energy_kwh"] > 0
    assert np.all((day["battery_soc"] >= 0) & (day["battery_soc"] <= 1.0001))
