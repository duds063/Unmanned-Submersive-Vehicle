# decision/action_selector.py

import numpy as np
from dataclasses import dataclass
from desicion.score import DecisionScore


@dataclass
class ControlAction:
    v: float
    omega: float


class SteeringSweepSelector:
    """
    Avalia múltiplas ações candidatas variando omega
    e escolhe a que maximiza S = g * (1 - R).
    """
    def __init__(
        self,
        world,
        base_speed: float = 1.0,
        omega_max: float = 1.5,
        n_samples: int = 15,
        prediction_dt: float = 0.5,
    ):
        self.base_speed = base_speed
        self.omega_candidates = np.linspace(
            -omega_max, omega_max, n_samples
        )
        self.prediction_dt = prediction_dt
        self.score_fn = DecisionScore(world)

    def select(self, state):
        best_score = -1.0
        best_action = ControlAction(self.base_speed, 0.0)

        for omega in self.omega_candidates:
            action = ControlAction(self.base_speed, omega)
            # Predict where this action would take us
            predicted = state.predict(action.v, action.omega, self.prediction_dt)
            S = self.score_fn.compute(predicted, action)

            if S > best_score:
                best_score = S
                best_action = action

        return best_action, best_score