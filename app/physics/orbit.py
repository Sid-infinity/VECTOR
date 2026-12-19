"""Planar orbit using fixed-step velocity-Verlet integration."""
from math import sqrt
G = 6.67430e-11

def simulate(mass_central: float, mass_orbiting: float, radius: float,
             tangential_speed: float, duration: float, steps: int = 1000) -> dict:
    if min(mass_central, mass_orbiting, radius, tangential_speed, duration) <= 0:
        raise ValueError("masses, radius, speed, and duration must be positive")
    if steps < 2:
        raise ValueError("steps must be at least 2")
    dt = duration / steps
    x, y, vx, vy = radius, 0.0, 0.0, tangential_speed

    def acceleration(px: float, py: float) -> tuple[float, float]:
        r2 = px*px + py*py
        r = sqrt(r2)
        factor = -G * mass_central / (r2*r)
        return factor*px, factor*py

    ax, ay = acceleration(x, y)
    points = []
    for i in range(steps + 1):
        points.append({"t": i*dt, "x": x, "y": y})
        if i == steps:
            break
        nx = x + vx*dt + 0.5*ax*dt*dt
        ny = y + vy*dt + 0.5*ay*dt*dt
        nax, nay = acceleration(nx, ny)
        nvx = vx + 0.5*(ax+nax)*dt
        nvy = vy + 0.5*(ay+nay)*dt
        x, y, vx, vy, ax, ay = nx, ny, nvx, nvy, nax, nay

    final_radius = sqrt(x*x+y*y)
    return {"points": points, "time_step": dt, "final_radius": final_radius,
            "specific_orbital_energy": 0.5*(vx*vx+vy*vy)-G*mass_central/final_radius,
            "circular_speed_at_initial_radius": sqrt(G*mass_central/radius)}
