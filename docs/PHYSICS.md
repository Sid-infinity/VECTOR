# Physics models and assumptions

## Projectile motion
For launch speed u and angle θ:
- x(t) = u cos(θ)t
- y(t) = h + u sin(θ)t − ½gt²
- Flight time = [u sin(θ) + √((u sin(θ))² + 2gh)] / g
- Maximum height = h + u²sin²(θ)/(2g)

Assumptions: constant gravitational acceleration, no drag, and landing at y=0.

## Uniform circular motion
For mass m, radius r, and constant speed v:
- Angular speed: ω = v/r
- Period: T = 2π/ω
- Frequency: f = 1/T
- Centripetal acceleration: a = v²/r
- Centripetal force: F = mv²/r

The centripetal force is the net inward force required to maintain the path.

## One-dimensional collision
For coefficient of restitution e, the model solves conservation of linear momentum together with e = (v₂ − v₁)/(u₁ − u₂). The supported range is 0 ≤ e ≤ 1. Kinetic energy is conserved only when e=1.

## Newtonian orbit
Central acceleration: a(r) = −GM r / |r|³.

Velocity-Verlet update:
1. r(n+1) = r(n) + v(n)Δt + ½a(n)Δt²
2. Evaluate a(n+1) at r(n+1).
3. v(n+1) = v(n) + ½[a(n)+a(n+1)]Δt

The central body is fixed at the origin; the orbiting mass does not move it. This test-particle approximation is educational, not a precision ephemeris. Finite time steps introduce error, so compare results at smaller Δt when studying numerical convergence.
