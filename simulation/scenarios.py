from simulation.state import MissionState

VALID_EVENTS = {"oxygen_leak"}

def activate_event(state: MissionState, event_name: str) -> None:
    if event_name not in VALID_EVENTS:
        raise ValueError(f"Unknown event: {event_name}")
    state.active_event = event_name

def clear_event(state: MissionState, event_name: str) -> None:
    if state.active_event == event_name:
        state.active_event = None
