# CubeSat Reentry Simulator

## Overview
3D ballistic reentry simulation of a 3U CubeSat from LEO (120km)
to ground. Models atmospheric drag, aerodynamic heating via
Sutton-Graves, tumbling rotation, and aluminum burnup threshold
using cumulative heat energy.

## Physics Models
- US Standard Atmosphere 1976 (piecewise, 9 layers to 120km)
- Sutton-Graves stagnation point heat flux
- Mach-dependent drag coefficient (interpolated lookup table)
- Sinusoidal tumbling model (variable projected area)
- Cumulative thermal energy burnup criterion

## Key Results
- Unshielded 3U CubeSat burns up at ~59km altitude
- Peak heat flux: ~9 MW/m² at 60km
- Peak deceleration: ~12g at peak dynamic pressure
- Total heat absorbed: ~10 MJ

## Files
- `config.py` — vehicle parameters, atmosphere model, material properties
- `physics.py` — equations of motion, atmosphere lookup, heating model
- `main.py` — simulation loop, data collection, visualization

## Requirements
numpy, matplotlib

## Usage
```bash
python main.py
```

## Future Work
- Heat shield design to enable survival
- FEA structural analysis under thermal loads