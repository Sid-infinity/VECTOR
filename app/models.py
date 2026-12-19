"""Validated request models for the VECTOR API."""
from pydantic import BaseModel, Field

class ProjectileRequest(BaseModel):
    speed: float = Field(gt=0, le=10000)
    angle_deg: float = Field(ge=0, le=90)
    height: float = Field(default=0, ge=0, le=100000)
    gravity: float = Field(default=9.81, gt=0, le=100)
    samples: int = Field(default=120, ge=10, le=1000)

class CircularMotionRequest(BaseModel):
    mass: float = Field(gt=0, le=1e9)
    radius: float = Field(gt=0, le=1e9)
    speed: float = Field(gt=0, le=1e9)

class CollisionRequest(BaseModel):
    mass1: float = Field(gt=0, le=1e9)
    mass2: float = Field(gt=0, le=1e9)
    velocity1: float = Field(ge=-1e6, le=1e6)
    velocity2: float = Field(ge=-1e6, le=1e6)
    restitution: float = Field(ge=0, le=1)

class OrbitRequest(BaseModel):
    mass_central: float = Field(gt=0, le=1e30)
    mass_orbiting: float = Field(gt=0, le=1e25)
    radius: float = Field(gt=0, le=1e15)
    tangential_speed: float = Field(gt=0, le=1e10)
    duration: float = Field(gt=0, le=1e12)
    steps: int = Field(default=1000, ge=100, le=10000)
