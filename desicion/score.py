# decision/score.py

import math


class DecisionScore:
    """
    Score local para avaliar ações candidatas.
    S = g * (1 - R)
    """

    def __init__(self, world, risk_radius=1.0):
        self.world = world
        self.risk_radius = risk_radius

    def compute(self, state, action):
        g = self._compute_gain(state, action)
        R = self._compute_risk(state)

        # Penalização suave por giro excessivo
        steering_penalty = 0.003 * abs(action.omega)
        S = g * (1.0 - R) - steering_penalty
        return S
    # ------------------------
    # Ganho (goal-oriented)
    # ------------------------
    def _compute_gain(self, state, action):
        gx, gy = self.world.goal[0], self.world.goal[1]

        dx = gx - state.x
        dy = gy - state.y
        dist = math.hypot(dx, dy)
        desired_theta = math.atan2(dy, dx)

        heading_error = abs(
            (desired_theta - state.theta + math.pi) % (2 * math.pi) - math.pi
        )

    # Ganho por proximidade
        g_dist = math.exp(-0.3 * dist)

    # Ganho por alinhamento angular
        g_heading = math.exp(-2.0 * heading_error)

    # Ganho combinado
        g = g_dist * g_heading

        return max(0.0, min(1.0, g))
    # ------------------------
    # Risco (obstacles)
    # ------------------------
    def _compute_risk(self, state):
        R = 0.0

        for obs in self.world.obstacles:
            dx = obs.x - state.x
            dy = obs.y - state.y
            d = math.hypot(dx, dy)

            if d < obs.radius:
                return 1.0  # colisão

        # Ângulo do obstáculo relativo ao heading
            angle_to_obs = math.atan2(dy, dx)
            heading_error = abs(
                (angle_to_obs - state.theta + math.pi) % (2 * math.pi) - math.pi
            )

        # Só considera obstáculo à frente
            if heading_error < math.pi / 4:
                if d < obs.radius + self.risk_radius:
                    R += (self.risk_radius + obs.radius - d) / self.risk_radius

        return max(0.0, min(1.0, R))