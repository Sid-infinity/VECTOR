"""Ideal projectile motion in a uniform gravitational field."""
from math import cos, radians, sin, sqrt

def simulate(speed: float, angle_deg: float, height: float = 0.0,
             gravity: float = 9.81, samples: int = 120) -> dict:
    if speed <= 0 or gravity <= 0 or height < 0 or samples < 2:
        raise ValueError("speed and gravity must be positive; height non-negative; samples >= 2")
    theta = radians(angle_deg)
    vx, vy = speed * cos(theta), speed * sin(theta)
    flight_time = (vy + sqrt(vy * vy + 2 * gravity * height)) / gravity
    max_height = height + vy * vy / (2 * gravity)
    times = [flight_time * i / (samples - 1) for i in range(samples)]
    points = [{"t": t, "x": vx * t,
               "y": max(0.0, height + vy * t - 0.5 * gravity * t * t)} for t in times]
    return {"flight_time": flight_time, "range": vx * flight_time,
            "max_height": max_height, "time_to_peak": vy / gravity,
            "initial_velocity": {"x": vx, "y": vy}, "points": points}
