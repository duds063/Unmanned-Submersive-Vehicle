# world/cost_map.py

import math
from typing import List
from .world import World, Obstacle


class CostMap:
    """
    Cost map estático do mundo.
    Retorna um custo escalar associado a uma posição (x, y, z).
    NÃO depende de ação, tempo ou sensores.
    """

    def __init__(
        self,
        world: World,
        w_obstacle: float = 1.0,
        w_depth: float = 1.0,
        w_congestion: float = 1.0,
        obstacle_sigma: float = 2.0,
        congestion_radius: float = 3.0,
        min_depth: float = 0.5,
    ):
        self.world = world

        # pesos
        self.w_obstacle = w_obstacle
        self.w_depth = w_depth
        self.w_congestion = w_congestion

        # parâmetros geométricos
        self.obstacle_sigma = obstacle_sigma
        self.congestion_radius = congestion_radius
        self.min_depth = min_depth

    # ------------------------
    # Função pública principal
    # ------------------------
    def cost_at(self, x: float, y: float, z: float) -> float:
        """
        Retorna o custo total normalizado da posição (x, y, z).
        """

        c_obs = self._obstacle_cost(x, y, z)
        c_depth = self._depth_cost(z)
        c_cong = self._congestion_cost(x, y, z)

        cost = (
            self.w_obstacle * c_obs
            + self.w_depth * c_depth
            + self.w_congestion * c_cong
        )

        return cost

    # ------------------------
    # Componentes de custo
    # ------------------------
    def _obstacle_cost(self, x: float, y: float, z: float) -> float:
        """
        Custo baseado na distância ao obstáculo mais próximo.
        """
        if not self.world.obstacles:
            return 0.0

        min_dist = float("inf")
        for obs in self.world.obstacles:
            d = self._distance_to_obstacle(x, y, z, obs)
            min_dist = min(min_dist, d)

        # custo exponencial: perto = caro
        return math.exp(-min_dist / self.obstacle_sigma)

    def _depth_cost(self, z: float) -> float:
        """
        Penaliza regiões rasas ou proibidas.
        """
        if z < self.min_depth:
            return 1.0
        return 0.0

    def _congestion_cost(self, x: float, y: float, z: float) -> float:
        """
        Penaliza regiões com muitos obstáculos próximos.
        """
        count = 0
        for obs in self.world.obstacles:
            d = self._distance_to_obstacle(x, y, z, obs)
            if d < self.congestion_radius:
                count += 1

        # normalização simples
        return count / max(1, len(self.world.obstacles))

    # ------------------------
    # Utilidades geométricas
    # ------------------------
    def _distance_to_obstacle(
        self, x: float, y: float, z: float, obs: Obstacle
    ) -> float:
        """
        Distância euclidiana até a superfície do obstáculo.
        """
        dx = x - obs.x
        dy = y - obs.y
        dz = z - obs.z

        center_dist = math.sqrt(dx * dx + dy * dy + dz * dz)
        return max(0.0, center_dist - obs.radius)