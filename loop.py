# simulation/loop.py

from typing import Optional

from simulation.clock import SimulationClock
from vehicle.state import VehicleState
from world.world import World
from viewer import WorldViewer
from planner import SimpleGoalPlanner
from sensors.lidar import SimpleLiDAR
from desicion.action_space import avoidance_steering
from action_selector import SteeringSweepSelector

class SimulationLoop:
    """
    Loop principal da simulação.
    Orquestra tempo, estado e visualização.
    """

    def __init__(
        self,
        clock: SimulationClock,
        world: World,
        initial_state: VehicleState,
        viewer: Optional[WorldViewer] = None,
    ):
        self.clock = clock
        self.world = world
        self.state = initial_state
        self.viewer = viewer

        self.running = False
        goal_x = self.world.goal[0]
        goal_y = self.world.goal[1]
        self.planner = SimpleGoalPlanner(
        goal_x=goal_x,
        goal_y=goal_y
)
        self.action_selector = SteeringSweepSelector(self.world)
        self.lidar = SimpleLiDAR()
    def step(self):
        """
        Executa um único passo da simulação.
        """
        dt = self.clock.tick()
        # Goal command
        cmd = self.planner.compute_command(self.state)

# LiDAR perception
        lidar_data = self.lidar.scan(self.state, self.world)

# Seleção de ação baseada em score
        action, score = self.action_selector.select(self.state)

        self.state.v = action.v
        self.state.omega = action.omega
# Integra apenas a cinemática por enquanto
        self.state.integrate_kinematics(dt)

        # Renderização (projeção 2D)
        if self.viewer is not None:
            self.viewer.render(
                state=self.state,
                show_cost=True
            )

    def run(self, n_steps: int):
        """
        Executa a simulação por um número fixo de passos.
        """
        self.running = True

        for _ in range(n_steps):
            if not self.running:
                break
            self.step()

    def stop(self):
        """
        Interrompe a simulação.
        """
        self.running = False