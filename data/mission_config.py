INITIAL_STATE = {
    "mission_time": 0.0,
    "mission_phase": "Cruise",
    "mission_progress": 10.0,
    "battery": 87.0,
    "fuel": 72.0,
    "oxygen": 94.0,
    "cabin_pressure": 101.0,
    "temperature": 26.0,
    "communication": 100.0,
    "radiation": 1.0,
    "astronauts": [
        {"name": "Astronaut 1", "activity": "EVA", "oxygen": 94.0, "heart_rate": 82.0, "location": "Airlock", "suit_status": "NORMAL"},
        {"name": "Astronaut 2", "activity": "Maintenance", "oxygen": 97.0, "heart_rate": 75.0, "location": "Main Module", "suit_status": "NORMAL"},
        {"name": "Astronaut 3", "activity": "Rest", "oxygen": 98.0, "heart_rate": 68.0, "location": "Crew Module", "suit_status": "NORMAL"},
    ],
}

NORMAL_RATES = {
    "battery_per_min": 0.05,
    "fuel_per_min": 0.01,
    "oxygen_per_min": 0.03,
    "mission_progress_per_min": 0.05,
}

OXYGEN_LEAK_RATES = {"oxygen_per_min": 0.50, "pressure_per_min": 0.30}
