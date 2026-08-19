from copy import deepcopy
from data.mission_config import NORMAL_RATES, OXYGEN_LEAK_RATES
from simulation.state import Astronaut, MissionState

def clamp(value, minimum, maximum):
    return max(minimum, min(value, maximum))

class SimulationEngine:
    def __init__(self, state: MissionState):
        self.state = state

    @classmethod
    def from_initial_config(cls, config):
        astronauts = [Astronaut(**a) for a in config["astronauts"]]
        state = MissionState(
            mission_time=config["mission_time"], mission_phase=config["mission_phase"],
            mission_progress=config["mission_progress"], battery=config["battery"], fuel=config["fuel"],
            oxygen=config["oxygen"], cabin_pressure=config["cabin_pressure"], temperature=config["temperature"],
            communication=config["communication"], radiation=config["radiation"], astronauts=astronauts,
        )
        return cls(state)

    def step(self):
        s = self.state
        s.mission_time += 1
        s.battery = clamp(s.battery - NORMAL_RATES["battery_per_min"], 0, 100)
        s.fuel = clamp(s.fuel - NORMAL_RATES["fuel_per_min"], 0, 100)
        s.oxygen = clamp(s.oxygen - NORMAL_RATES["oxygen_per_min"], 0, 100)
        s.mission_progress = clamp(s.mission_progress + NORMAL_RATES["mission_progress_per_min"], 0, 100)

        if s.active_event == "oxygen_leak":
            s.oxygen = clamp(s.oxygen - OXYGEN_LEAK_RATES["oxygen_per_min"], 0, 100)
            s.cabin_pressure = clamp(s.cabin_pressure - OXYGEN_LEAK_RATES["pressure_per_min"], 0, 101)
        else:
            s.cabin_pressure = clamp(s.cabin_pressure + (101 - s.cabin_pressure) * 0.05, 0, 101)

        for a in s.astronauts:
            target_o2 = s.oxygen - (2 if a.activity == "EVA" else 0)
            a.oxygen += (target_o2 - a.oxygen) * 0.10
            a.suit_status = "CHECK REQUIRED" if s.active_event == "oxygen_leak" else "NORMAL"

        self._update_phase()
        return s

    def _update_phase(self):
        p = self.state.mission_progress
        if p < 10: self.state.mission_phase = "Launch"
        elif p < 75: self.state.mission_phase = "Cruise"
        elif p < 95: self.state.mission_phase = "Mars Approach"
        else: self.state.mission_phase = "Mars Orbit"

    def clone(self):
        return SimulationEngine(deepcopy(self.state))
