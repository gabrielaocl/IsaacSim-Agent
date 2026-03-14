from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class WorldState:
    robot_location: str = "home"
    holding: Optional[str] = None
    objects: Dict[str, str] = field(default_factory=dict)

    def is_object_at(self, object_name: str, location: str) -> bool:
        return self.objects.get(object_name) == location

    def copy(self) -> "WorldState":
        return WorldState(
            robot_location=self.robot_location,
            holding=self.holding,
            objects=dict(self.objects),
        )


@dataclass
class RelocateGoal:
    object_name: str
    source: str
    target: str

    def is_satisfied(self, state: WorldState) -> bool:
        return state.objects.get(self.object_name) == self.target and state.holding is None