# GNSS-Denied Fixed-Wing UAV: Full GNC Stack in Simulation

![tests](https://github.com/DereviankoAndrew/uav-gnc-gnss-denied/actions/workflows/tests.yml/badge.svg)

A small fixed-wing UAV flies a waypoint mission. Partway through, GNSS is **jammed** and then **spoofed**.
The UAV keeps flying on inertial navigation plus terrain/visual aiding, detects the spoofing, and reports
its position drift. Performance is verified over 500+ Monte Carlo runs.

## Layout

| Path | Contents |
|---|---|
| `gnc/math/` | quaternions, rotations, frames |
| `gnc/dynamics/` | 6-DOF, aero, atmosphere, wind |
| `gnc/sensors/` | IMU, GNSS, baro, mag, altimeter |
| `gnc/navigation/` | INS, EKF, TRN/VO, spoof detection |
| `gnc/control/` | autopilot, TECS, LQR |
| `gnc/guidance/` | path following, Dubins |
| `gnc/sim/` | simulation loop, logging |
| `configs/` | YAML scenario files |
| `montecarlo/` | Monte Carlo runners |
| `analysis/` | plotting & report scripts |
| `tests/` | pytest suite |
| `docs/` | conventions and design notes |
| `NOTES.md` | engineering log |

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Optional speed-up: `pip install -e ".[fast]"` (numba).
