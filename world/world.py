# world/world.py

from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Obstacle:
    x: float
    y: float
    z: float
    radius: float

@dataclass
class World:
    size_x: float
    size_y: float
    size_z: float

    obstacles: List[Obstacle]
    goal: Tuple[float, float, float]