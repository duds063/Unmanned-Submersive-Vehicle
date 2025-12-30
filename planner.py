# decision/simple_planner.py

import math
from dataclasses import dataclass
from vehicle.state import VehicleState


@dataclass
class ControlCommand:
    v: float
    omega: float


class SimpleGoalPlanner:
    """
    Planner extremamente simples:
    aponta o veículo para o goal e avança.
    """

    def __init__(self, goal_x: float, goal_y: float):
        self.goal_x = goal_x
        self.goal_y = goal_y

    def compute_command(self, state: VehicleState) -> ControlCommand:
        dx = self.goal_x - state.x
        dy = self.goal_y - state.y

        desired_theta = math.atan2(dy, dx)
        heading_error = self._angle_wrap(desired_theta - state.theta)

        v = 1.0
        omega = 2.0 * heading_error

        return ControlCommand(v=v, omega=omega)

    @staticmethod
    def _angle_wrap(angle: float) -> float:
        while angle > math.pi:
            angle -= 2 * math.pi
        while angle < -math.pi:
            angle += 2 * math.pi
        return angle