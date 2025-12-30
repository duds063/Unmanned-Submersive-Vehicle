# visualization/viewer.py

import matplotlib.pyplot as plt
import numpy as np
from typing import Optional

from world.world import World
from world.cost_map import CostMap
from vehicle.state import VehicleState


class WorldViewer:
    """
    Visualizador simples do mundo, obstáculos, objetivo
    e opcionalmente do estado do veículo.
    """

    def __init__(self, world: World, cost_map: Optional[CostMap] = None):
        self.world = world
        self.cost_map = cost_map

        self.fig, self.ax = plt.subplots()
        self.ax.set_aspect("equal")

        self._setup_axes()

    # ------------------------
    # Setup básico
    # ------------------------
    def _setup_axes(self):
        self.ax.set_xlim(0, self.world.size_x)
        self.ax.set_ylim(0, self.world.size_y)

        self.ax.set_xlabel("X")
        self.ax.set_ylabel("Y")
        self.ax.set_title("USV Simulation World")

    # ------------------------
    # Render principal
    # ------------------------
    def render(
        self,
        state: Optional[VehicleState] = None,
        show_cost: bool = False,
        resolution: int = 100,
    ):
        """
        Renderiza o mundo.
        """
        self.ax.clear()
        self._setup_axes()

        if show_cost and self.cost_map is not None:
            self._draw_cost_map(resolution)

        self._draw_obstacles()
        self._draw_goal()

        if state is not None:
            self._draw_vehicle(state)

        plt.pause(0.001)

    # ------------------------
    # Elementos gráficos
    # ------------------------
    def _draw_obstacles(self):
        for obs in self.world.obstacles:
            circle = plt.Circle(
                (obs.x, obs.y),
                obs.radius,
                color="red",
                alpha=0.6
            )
            self.ax.add_patch(circle)

    def _draw_goal(self):
        gx, gy, _ = self.world.goal
        self.ax.plot(gx, gy, marker="*", color="green", markersize=15)
        self.ax.text(gx, gy, " Goal", fontsize=9)

    def _draw_vehicle(self, state: VehicleState):
        x, y = state.x, state.y
        theta = state.theta

        # corpo do veículo
        self.ax.plot(x, y, marker="o", color="blue")

        # heading
        arrow_len = 1.0
        dx = arrow_len * np.cos(theta)
        dy = arrow_len * np.sin(theta)

        self.ax.arrow(
            x, y, dx, dy,
            head_width=0.3,
            head_length=0.4,
            fc="blue",
            ec="blue"
        )

    def _draw_cost_map(self, resolution: int):
        """
        Desenha o cost map como um mapa de calor 2D.
        """
        xs = np.linspace(0, self.world.size_x, resolution)
        ys = np.linspace(0, self.world.size_y, resolution)

        cost_grid = np.zeros((resolution, resolution))

        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                # usando z = 0 por enquanto
                cost_grid[j, i] = self.cost_map.cost_at(x, y, 0.0)

        self.ax.imshow(
            cost_grid,
            origin="lower",
            extent=[0, self.world.size_x, 0, self.world.size_y],
            cmap="viridis",
            alpha=0.6
        )