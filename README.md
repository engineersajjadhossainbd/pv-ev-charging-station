# ☀️ Design of a Photovoltaic Based Electric Vehicle (EV) Charging Station

**Undergraduate thesis research — BRAC University, Department of Electrical & Electronic Engineering (2021).**

[![Thesis](https://img.shields.io/badge/Thesis-BRAC_University_2021-0B2C4A?style=flat-square)](https://dspace.bracu.ac.bd/xmlui/handle/10361/16994)
[![Grade](https://img.shields.io/badge/Thesis_CGPA-4.00%2F4.00-1E7B34?style=flat-square)](https://dspace.bracu.ac.bd/xmlui/handle/10361/16994)
[![Author](https://img.shields.io/badge/Author-Sajjad_Hossain_Shawon-0B2C4A?style=flat-square)](https://github.com/engineersajjadhossainbd)

> ⚠️ **Repository status:** This is a research showcase for a completed undergraduate thesis. The full thesis is archived in BRAC University's institutional repository (link below). This repository summarizes the work; it does not redistribute the thesis document.

## 📌 Overview

This thesis designed a **photovoltaic (PV) based electric vehicle charging station** — using solar generation to supply EV charging in a sustainable, grid-conscious way. The work combined renewable-energy system design, simulation-based analysis, and life-cycle cost evaluation.

- 🎓 **Degree:** B.Sc. in Electrical & Electronic Engineering, BRAC University (Power Systems concentration)
- 📅 **Completed:** September 2021
- 👨‍🏫 **Supervisor:** Prof. Md. Mosaddeq Rahman, PhD — Professor & Chairperson, Dept. of EEE, BRAC University
- 🏅 **Thesis grade:** CGPA **4.00 / 4.00**
- 👥 Also led the undergraduate thesis research group

## 🎯 Problem

EV adoption increases electricity demand; charging that demand from a fossil-heavy grid shifts emissions rather than removing them. In a high-solar-resource country like Bangladesh, a well-designed PV charging station can serve EV loads sustainably — but sizing, simulation, and cost must be worked out carefully for the design to be practical.

## 🔬 Approach

- Renewable-energy **system design** for a PV-based EV charging station
- **Simulation-based analysis** of system performance
- **Life-cycle cost evaluation** for sustainable-engineering feasibility

*(Method summary as described in the thesis record and supervisor testimonial; see the archived thesis for full design parameters and results.)*

## 🛠️ Tools & Skills

Renewable-energy system design · Solar PV · EV charging infrastructure · Simulation-based analysis · Life-cycle costing

Related engineering tools in my practice: PVsyst · HOMER · MATLAB/Simulink · ETAP

## 📍 Status

- ✅ Thesis completed and archived (2021)
- 📚 Full text available via BRAC University DSpace

## 🔗 Links

- 📄 **Thesis record:** [dspace.bracu.ac.bd — handle 10361/16994](https://dspace.bracu.ac.bd/xmlui/handle/10361/16994)
- 🌐 Portfolio: [sajjad-shawon.vercel.app](https://sajjad-shawon.vercel.app)
- 🆔 ORCID: [0009-0009-0497-5335](https://orcid.org/0009-0009-0497-5335)
- ✉️ Contact: [engineer.sajjad.hossain.bd@gmail.com](mailto:engineer.sajjad.hossain.bd@gmail.com)

---

*This thesis began my research direction in renewable-energy systems, which continues today in AI fault detection and smart-energy research.*

---

## 💻 Code in this repository

Runnable sizing/simulation calculator companion to the thesis:

- `src/pv_ev/model.py` — clear-sky irradiance model, PV + battery sizing, day simulation with battery SOC, capex / LCOE / payback
- `src/pv_ev/cli.py` — JSON-config driven CLI; example in `examples/dhaka_station.json`

```bash
pip install -r requirements.txt
python examples/run_demo.py
python -m pytest tests/ -q
```

### Example results (120 kWh/day EV demand, 4.6 peak sun hours)

![Results](results/results.png)

| Quantity | Value |
|---|---|
| Installed PV | 31.9 kWp (58 × 550 Wp) |
| Battery | 70.6 kWh |
| Daily yield | 120.3 kWh |
| Capex | $30,934 |
| LCOE | $0.075/kWh |
| Simple payback | 7.1 years |

Illustrative configurable inputs — see `results/metrics.json` for the full run. MIT licensed.
