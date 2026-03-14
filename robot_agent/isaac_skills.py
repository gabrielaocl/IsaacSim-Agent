import numpy as np
from omni.isaac.core import World
from omni.isaac.core.objects import DynamicCuboid, VisualCuboid


class IsaacSkills:
    def __init__(self):
        self.world = World(stage_units_in_meters=1.0)
        self.scene = self.world.scene

        self.location_positions = {
            "home": np.array([0.0, 0.0, 0.6]),
            "bin_A": np.array([0.5, 0.3, 0.05]),
            "bin_B": np.array([0.5, -0.3, 0.05]),
        }

        self.robot_location = "home"
        self.holding = None
        self.object_locations = {}
        self._object_prims = {}

    def setup_scene(self):
        print("Starting scene setup...")
        self.scene.add_default_ground_plane()

        self.scene.add(
            VisualCuboid(
                prim_path="/World/bin_A_marker",
                name="bin_A_marker",
                position=self.location_positions["bin_A"],
                scale=np.array([0.22, 0.22, 0.02]),
            )
        )

        self.scene.add(
            VisualCuboid(
                prim_path="/World/bin_B_marker",
                name="bin_B_marker",
                position=self.location_positions["bin_B"],
                scale=np.array([0.22, 0.22, 0.02]),
            )
        )

        red = self.scene.add(
            DynamicCuboid(
                prim_path="/World/red_block",
                name="red_block",
                position=np.array([0.50, 0.30, 0.08]),
                scale=np.array([0.04, 0.04, 0.04]),
            )
        )
        self._object_prims["red_block"] = red
        self.object_locations["red_block"] = "bin_A"

        blue = self.scene.add(
            DynamicCuboid(
                prim_path="/World/blue_block",
                name="blue_block",
                position=np.array([0.50, -0.30, 0.08]),
                scale=np.array([0.04, 0.04, 0.04]),
            )
        )
        self._object_prims["blue_block"] = blue
        self.object_locations["blue_block"] = "bin_B"

        self.world.reset()
        for _ in range(10):
            self.world.step(render=False)

        print("Scene created.")

    def inspect_world(self):
        return {
            "robot_location": self.robot_location,
            "holding": self.holding,
            "objects": dict(self.object_locations),
        }

    def move_to(self, location):
        self.robot_location = location
        for _ in range(5):
            self.world.step(render=False)
        return {"ok": True, "message": f"Moved to {location}"}

    def pick(self, object_name):
        self.holding = object_name
        self.object_locations[object_name] = "robot_hand"
        self._object_prims[object_name].set_world_pose(position=np.array([0.0, 0.0, 0.5]))
        for _ in range(5):
            self.world.step(render=False)
        return {"ok": True, "message": f"Picked {object_name}"}

    def place(self, location):
        if self.holding is None:
            return {"ok": False, "message": "Not holding anything"}

        object_name = self.holding
        pos = self.location_positions[location].copy()
        pos[2] = 0.08
        self._object_prims[object_name].set_world_pose(position=pos)
        self.object_locations[object_name] = location
        self.holding = None

        for _ in range(5):
            self.world.step(render=False)

        return {"ok": True, "message": f"Placed {object_name} at {location}"}