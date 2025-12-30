# simulation/clock.py

class SimulationClock:
    """
    Clock determinístico para simulação.
    Controla o tempo simulado e o passo de integração.
    """

    def __init__(self, dt: float):
        if dt <= 0:
            raise ValueError("dt must be positive")

        self.dt = dt
        self.time = 0.0
        self.step_count = 0

    def tick(self):
        """
        Avança o clock em um passo de tempo.
        """
        self.time += self.dt
        self.step_count += 1
        return self.dt

    def reset(self):
        """
        Reinicia o tempo da simulação.
        """
        self.time = 0.0
        self.step_count = 0

    def now(self) -> float:
        """
        Retorna o tempo atual da simulação.
        """
        return self.time