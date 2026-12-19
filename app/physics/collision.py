"""One-dimensional collision using a coefficient of restitution."""

def calculate(mass1: float, mass2: float, velocity1: float,
              velocity2: float, restitution: float) -> dict:
    if mass1 <= 0 or mass2 <= 0:
        raise ValueError("masses must be positive")
    if not 0 <= restitution <= 1:
        raise ValueError("restitution must be between 0 and 1")
    p0 = mass1 * velocity1 + mass2 * velocity2
    k0 = 0.5 * mass1 * velocity1**2 + 0.5 * mass2 * velocity2**2
    relative = velocity1 - velocity2
    v1 = (mass1*velocity1 + mass2*velocity2 - mass2*restitution*relative)/(mass1+mass2)
    v2 = (mass1*velocity1 + mass2*velocity2 + mass1*restitution*relative)/(mass1+mass2)
    p1 = mass1*v1 + mass2*v2
    k1 = 0.5*mass1*v1**2 + 0.5*mass2*v2**2
    return {"final_velocity1": v1, "final_velocity2": v2,
            "momentum_before": p0, "momentum_after": p1,
            "kinetic_energy_before": k0, "kinetic_energy_after": k1,
            "kinetic_energy_lost": max(0.0, k0-k1)}
