from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Astronaut:
    name: str
    activity: str
    oxygen: float
    heart_rate: float
    location: str
    suit_status: str = "NORMAL"

@dataclass
class MissionState:
    mission_time: float
    mission_phase: str
    mission_progress: float
    battery: float
    fuel: float
    oxygen: float
    cabin_pressure: float
    temperature: float
    communication: float
    radiation: float
    astronauts: List[Astronaut] = field(default_factory=list)
    active_event: Optional[str] = None

    @property
    def health(self) -> str:
        if self.oxygen < 70 or self.cabin_pressure < 90 or self.battery < 20 or self.communication < 20:
            return "CRITICAL"
        if self.oxygen < 85 or self.cabin_pressure < 95 or self.battery < 40 or self.communication < 60:
            return "WARNING"
        return "NOMINAL"
