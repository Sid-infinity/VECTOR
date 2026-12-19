"""VECTOR FastAPI application."""
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.models import CircularMotionRequest, CollisionRequest, OrbitRequest, ProjectileRequest
from app.physics import circular, collision, orbit, projectile

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="VECTOR Physics Lab",
              description="Interactive computational physics experiments.", version="0.1.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "operational", "name": "VECTOR", "version": "0.1.0"}

@app.post("/api/projectile")
def projectile_endpoint(request: ProjectileRequest):
    return projectile.simulate(**request.model_dump())

@app.post("/api/circular-motion")
def circular_endpoint(request: CircularMotionRequest):
    return circular.calculate(**request.model_dump())

@app.post("/api/collision")
def collision_endpoint(request: CollisionRequest):
    return collision.calculate(**request.model_dump())

@app.post("/api/orbit")
def orbit_endpoint(request: OrbitRequest):
    return orbit.simulate(**request.model_dump())
