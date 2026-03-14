from world_model import WorldState, RelocateGoal
from planner import PickPlacePlanner

print("RUN_DEMO STARTING")
def dict_to_world_state(raw_state: dict) -> WorldState:
    return WorldState(
        robot_location=raw_state["robot_location"],
        holding=raw_state["holding"],
        objects=raw_state["objects"],
    )


def main() -> None:
    from omni.isaac.kit import SimulationApp

    simulation_app = SimulationApp({
        "headless": False,
        "hide_ui": False,
        "multi_gpu": False,
        "width": 640,
        "height": 480,
    })

    try:
        from isaac_skills import IsaacSkills

        skills = IsaacSkills()
        skills.setup_scene()

        print("Initial state:", skills.inspect_world())
        print(skills.move_to("bin_A"))
        print(skills.pick("red_block"))
        print(skills.move_to("bin_B"))
        print(skills.place("bin_B"))
        print("Final state:", skills.inspect_world())

        for _ in range(120):
            skills.step_idle()

    finally:
        simulation_app.close()


if __name__ == "__main__":
    main()