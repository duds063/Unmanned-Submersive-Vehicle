# main.py

import matplotlib.pyplot as plt

from simulation.clock import SimulationClock
from vehicle.state import VehicleState
from world.map_generator import generate_random_world
from world.cost_map import CostMap

from viewer import WorldViewer
from loop import SimulationLoop


def main():
    # ------------------------
    # Configuração básica
    # ------------------------
    dt = 0.1
    n_steps = 300
    seed = 42

    # ------------------------
    # Mundo
    # ------------------------
    world = generate_random_world(
        size_x=20.0,
        size_y=20.0,
        size_z=5.0,
        n_obstacles=8
    )

    cost_map = CostMap(world)

    # ------------------------
    # Estado inicial do veículo
    # ------------------------
    state = VehicleState(
        x=2.0,
        y=2.0,
        z=1.0,
        theta=0.0,
        v=1.0,
        omega=0.2
    )

    # ------------------------
    # Clock, Viewer e Loop
    # ------------------------
    clock = SimulationClock(dt)

    viewer = WorldViewer(
        world=world,
        cost_map=cost_map
    )

    sim = SimulationLoop(
        clock=clock,
        world=world,
        initial_state=state,
        viewer=viewer
    )

    # ------------------------
    # Executar
    # ------------------------
    sim.run(n_steps)

    plt.show()


if __name__ == "__main__":
    main()