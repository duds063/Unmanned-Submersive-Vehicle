# decision/obstacle_avoidance.py

import math

def avoidance_steering(lidar_readings, threshold=2.0, gain=1.5):
    """
    Gera um termo angular de evasão baseado no LiDAR.
    """
    omega_avoid = 0.0

    for angle, dist in lidar_readings:
        if dist < threshold:
            strength = (threshold - dist) / threshold
            omega_avoid += -gain * strength * math.sin(angle)

    return omega_avoid