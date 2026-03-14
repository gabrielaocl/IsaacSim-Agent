from typing import Dict, Any

from world_model import WorldState, RelocateGoal


class PickPlacePlanner:
    """
    Very simple rule-based planner for:
    move object from source bin to target bin.
    """

    def next_action(self, state: WorldState, goal: RelocateGoal) -> Dict[str, Any]:
        # Goal already done
        if goal.is_satisfied(state):
            return {"type": "done"}

        # If holding the goal object, place it in target
        if state.holding == goal.object_name:
            if state.robot_location != goal.target:
                return {"type": "move_to", "location": goal.target}
            return {"type": "place", "location": goal.target}

        # If not holding anything, go get the object
        object_location = state.objects.get(goal.object_name)

        if object_location is None:
            return {
                "type": "fail",
                "reason": f"Object '{goal.object_name}' not found in world state."
            }

        if state.holding is None:
            if state.robot_location != object_location:
                return {"type": "move_to", "location": object_location}
            return {"type": "pick", "object_name": goal.object_name}

        # Holding some other object: unsupported for this simple demo
        return {
            "type": "fail",
            "reason": f"Planner does not handle holding '{state.holding}' while targeting '{goal.object_name}'."
        }