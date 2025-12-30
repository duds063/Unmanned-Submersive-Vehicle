# vehicle/state.py

from dataclasses import dataclass
import math

@dataclass
class VehicleState:
    x: float
    y: float
    z: float

    theta: float      # heading (rad)

    v: float          # velocidade linear
    omega: float      # velocidade angular

    def copy(self):
        return VehicleState(
            self.x, self.y, self.z,
            self.theta,
            self.v, self.omega
        )

    def integrate_kinematics(self, dt: float):
        self.x += self.v * math.cos(self.theta) * dt
        self.y += self.v * math.sin(self.theta) * dt
        self.theta += self.omega * dt
        self.normalize_angle()
    def normalize_angle(self):
        self.theta = (self.theta + math.pi) % (2 * math.pi) - math.pi
    def predict(self, v: float, omega: float, dt: float):
        new = self.copy()
        new.v = v
        new.omega = omega
        new.integrate_kinematics(dt)
        new.normalize_angle()
        return new