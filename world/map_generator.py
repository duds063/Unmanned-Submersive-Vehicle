# world/map_generator.py

import random
from .world import World, Obstacle

def generate_random_world(
    size_x: float,
    size_y: float,
    size_z: float,
    n_obstacles: int,
    seed: int | None = None
) -> World:
    if seed is not None:
        random.seed(seed)

    obstacles = []
    for _ in range(n_obstacles):
        obstacle = Obstacle(
            x=random.uniform(0, size_x),
            y=random.uniform(0, size_y),
            z=random.uniform(0, size_z),
            radius=random.uniform(0.5, 2.0)
        )
        obstacles.append(obstacle)

    goal = (
        random.uniform(0, size_x),
        random.uniform(0, size_y),
        random.uniform(0, size_z)
    )

    return World(
        size_x=size_x,
        size_y=size_y,
        size_z=size_z,
        obstacles=obstacles,
        goal=goal
    )