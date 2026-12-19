# VECTOR
### An Interactive Computational Physics Laboratory

VECTOR is a browser-based workbench for exploring mechanics through equations, numerical models, and interactive plots.

## 🚀 Live Demo

**[Launch VECTOR](https://vector-9itc.onrender.com/)**

Explore interactive computational physics experiments directly in your browser.

## 🔬 Technologies

- Python
- FastAPI
- JavaScript
- HTML & CSS
- Chart.js
## Experiments
- **Projectile motion:** trajectory, range, maximum height, and flight time.
- **Uniform circular motion:** angular speed, period, centripetal acceleration, and force.
- **1D collisions:** final velocities, momentum, and kinetic-energy change.
- **Gravitational orbit:** Newtonian point-mass gravity with velocity-Verlet integration.

## Run locally
Requires Python 3.10+.

```bash
git clone https://github.com/Sid-infinity/VECTOR.git
cd VECTOR
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. API documentation: http://127.0.0.1:8000/docs.

## API
| Endpoint | Purpose |
|---|---|
| GET /api/health | Health check |
| POST /api/projectile | Projectile trajectory |
| POST /api/circular-motion | Circular-motion quantities |
| POST /api/collision | 1D collision |
| POST /api/orbit | Numerical orbit |

## Structure
```text
app/
  main.py
  models.py
  physics/
    projectile.py
    circular.py
    collision.py
    orbit.py
  static/
    index.html
    styles.css
    app.js
tests/
docs/PHYSICS.md
```

## Model assumptions
- Projectile motion: uniform gravity, no air resistance, level landing surface at y=0.
- Circular motion: constant speed and fixed radius.
- Collision: isolated one-dimensional bodies; coefficient of restitution in [0, 1].
- Orbit: fixed central body, Newtonian gravity, fixed-step velocity-Verlet. This is an educational model, not an ephemeris.

## Tests
Run `pytest`.

## Roadmap
- [x] Four mechanics models and API
- [x] Interactive dashboard and plots
- [x] Core physics and API tests
- [ ] CSV export and numerical convergence tools
- [ ] Energy diagnostics and more mechanics experiments

## License
MIT. See [LICENSE](LICENSE).
