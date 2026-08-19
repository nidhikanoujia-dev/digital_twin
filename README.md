# Mars Mission Digital Twin — Stage 1

Core simulator for SW07. This version deliberately uses a terminal interface before the Streamlit dashboard is added.

## Included
- Mission and spacecraft state
- Three simulated astronauts
- One-minute simulation engine
- Normal battery/fuel/oxygen consumption
- Oxygen-leak emergency
- Leak sealing/recovery
- Basic mission health calculation

## Run
Requires Python 3.10+ and no third-party packages.

```bash
python app.py
```

Expected demo flow: 5 normal minutes → 5 minutes of oxygen leak → seal leak → 5 recovery minutes.

## Structure
- `data/mission_config.py` — starting values and rates
- `simulation/state.py` — digital twin data model
- `simulation/engine.py` — time-step logic
- `simulation/scenarios.py` — emergency activation/recovery
- `app.py` — Stage 1 terminal demo

## Next stage
Add Streamlit UI, charts, Solar Storm, Power Failure, anomaly detection, recommendations and what-if prediction.
