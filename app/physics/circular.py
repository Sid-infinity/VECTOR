"""Uniform circular motion calculations."""
from math import pi

def calculate(mass: float, radius: float, speed: float) -> dict:
    if min(mass, radius, speed) <= 0:
        raise ValueError("mass, radius, and speed must be positive")
    omega = speed / radius
    period = 2 * pi / omega
    acceleration = speed**2 / radius
    return {"angular_speed": omega, "period": period, "frequency": 1 / period,
            "centripetal_acceleration": acceleration,
            "centripetal_force": mass * acceleration}
