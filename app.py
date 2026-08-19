from data.mission_config import INITIAL_STATE
from simulation.engine import SimulationEngine
from simulation.scenarios import activate_event, clear_event

def print_state(engine):
    s = engine.state
    print(f"\nMinute {s.mission_time:.0f} | {s.mission_phase} | Health: {s.health} | Event: {s.active_event or 'None'}")
    print(f"Battery {s.battery:.2f}% | Fuel {s.fuel:.2f}% | O2 {s.oxygen:.2f}% | Pressure {s.cabin_pressure:.2f} kPa")
    for a in s.astronauts:
        print(f"  {a.name}: {a.activity}, O2 {a.oxygen:.2f}%, HR {a.heart_rate:.0f}, Suit {a.suit_status}")

def run_minutes(engine, count):
    for _ in range(count):
        engine.step()
        print_state(engine)

def main():
    engine = SimulationEngine.from_initial_config(INITIAL_STATE)
    print("MARS MISSION DIGITAL TWIN — STAGE 1")
    print_state(engine)
    print("\n--- 5 NORMAL MINUTES ---")
    run_minutes(engine, 5)
    print("\n--- OXYGEN LEAK TRIGGERED ---")
    activate_event(engine.state, "oxygen_leak")
    run_minutes(engine, 5)
    print("\n--- LEAK SEALED ---")
    clear_event(engine.state, "oxygen_leak")
    run_minutes(engine, 5)
    print("\nStage 1 complete: normal operation → oxygen leak → recovery.")

if __name__ == "__main__":
    main()
