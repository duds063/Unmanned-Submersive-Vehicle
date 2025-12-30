# sensors/lidar.py

import math
from typing import List, Tuple
from vehicle.state import VehicleState


class SimpleLiDAR:
    def __init__(
        self,
        n_rays: int = 36,
        max_range: float = 5.0,
        fov: float = math.pi * 2
    ):
        self.n_rays = n_rays
        self.max_range = max_range
        self.fov = fov

    def scan(self, state: VehicleState, world) -> List[Tuple[float, float]]:
        """
        Retorna lista de (angle, distance)
        """
        readings = []
        start_angle = state.theta - self.fov / 2

        for i in range(self.n_rays):
            angle = start_angle + i * self.fov / self.n_rays
            dist = self._cast_ray(state, angle, world)
            readings.append((angle, dist))

        return readings

    def _cast_ray(self, state, angle, world) -> float:
        """
        Raycasting geométrico simples contra obstáculos.
        """
        step = 0.1
        d = 0.0

        while d < self.max_range:
            x = state.x + d * math.cos(angle)
            y = state.y + d * math.sin(angle)

            for obs in world.obstacles:
                dx = x - obs.x
                dy = y - obs.y
                if dx*dx + dy*dy <= obs.radius**2:
                    return d

            d += step

        return self.max_range