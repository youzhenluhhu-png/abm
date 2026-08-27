# Simple ABM Model

This repository contains a minimal agent-based model (ABM) in Python. Agents move on a toroidal grid, spread infection when they share a cell with infected agents, and recover after a fixed number of steps.

## Run the simulation

```bash
python abm_model.py --steps 20 --population 50 --grid-size 10 --initial-infected 3
```

The output is CSV-like for easy plotting:

```
step,S,I,R
1,47,3,0
2,45,5,0
...
```

## Parameters

- `--population`: number of agents.
- `--grid-size`: width/height of the grid.
- `--initial-infected`: starting infected agents.
- `--infection-prob`: infection probability per contact.
- `--recovery-steps`: steps before an infected agent recovers.
- `--seed`: random seed for reproducibility.
