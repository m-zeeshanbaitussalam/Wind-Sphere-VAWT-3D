# Wind-Sphere-VAWT-3D

<p align="center"><img src="assets/social_preview.png" alt="Wind-Sphere-VAWT-3D banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/Wind-Sphere-VAWT-3D/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/Wind-Sphere-VAWT-3D/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/Wind-Sphere-VAWT-3D/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Interactive Three.js 3D viewer and parametric geometry explorer for a 6-blade Wind Sphere Vertical-Axis Wind Turbine (VAWT).**

**Live 3D Demo:** https://m-zeeshanbaitussalam.github.io/Wind-Sphere-VAWT-3D/

## Interactive Controls
- **Wind Speed (`0–12 m/s`)** with analytical rotor RPM & tip speed readout (`TSR ≈ 0.8`)
- **Blade Twist (`0–75°`)**, **Scoop Depth (`0–35%`)**, and **Outward Curve (`0–25%`)** with live outer-diameter recalculation (`Ø533 mm` baseline)
- **360° Orbit & Turntable**, slow-motion modes (`1/10`, `1/30`, real speed), and light/dark auto-theme

## Baseline Mechanical Specifications
| Parameter | Value |
|---|---|
| Rotor Outer Diameter | `Ø533 mm` (dynamic) |
| Rotor Height | `485 mm` |
| Blades | `6` blades, max width `130 mm`, `1.5 mm` sheet |
| Shaft / End Caps | `Ø20 mm` / `Ø120 mm` |
| Frame Base | `650 × 650 mm` with brake casters |

> **Engineering Note:** RPM is an analytical estimate (`rpm = 27 × wind m/s` for `R = 0.29 m`, `TSR ≈ 0.8`), not CFD or wind-tunnel test data.

## Local Preview & Testing
```bash
python -m http.server -d docs 8000   # open http://localhost:8000
python -m unittest discover -s tests -v
```

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
