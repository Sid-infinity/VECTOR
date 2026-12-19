import pytest
from app.physics import circular, collision, orbit, projectile

def test_projectile_45_degree_range():
    u, g = 20.0, 9.81
    result = projectile.simulate(u, 45, gravity=g)
    assert result["range"] == pytest.approx(u**2/g, rel=1e-10)
    assert result["max_height"] == pytest.approx(u**2/(4*g), rel=1e-10)
    assert result["points"][0]["y"] == pytest.approx(0)
    assert result["points"][-1]["y"] == pytest.approx(0)

def test_elevated_projectile_stays_airborne_longer():
    assert projectile.simulate(15,30,height=10)["flight_time"] > projectile.simulate(15,30)["flight_time"]

def test_circular_motion_relations():
    result = circular.calculate(2,4,6)
    assert result["centripetal_acceleration"] == pytest.approx(9)
    assert result["centripetal_force"] == pytest.approx(18)
    assert result["angular_speed"] == pytest.approx(1.5)

def test_elastic_collision_conserves_momentum_and_energy():
    result = collision.calculate(2,3,4,-1,1)
    assert result["momentum_after"] == pytest.approx(result["momentum_before"])
    assert result["kinetic_energy_after"] == pytest.approx(result["kinetic_energy_before"])

def test_perfectly_inelastic_collision():
    result = collision.calculate(2,1,3,0,0)
    assert result["final_velocity1"] == pytest.approx(2)
    assert result["final_velocity2"] == pytest.approx(2)
    assert result["kinetic_energy_lost"] > 0

def test_orbit_initial_condition_and_sample_count():
    result = orbit.simulate(5.972e24,1000,7e6,7546,100,steps=100)
    assert result["points"][0]["x"] == pytest.approx(7e6)
    assert result["points"][0]["y"] == pytest.approx(0)
    assert len(result["points"]) == 101

def test_invalid_inputs():
    with pytest.raises(ValueError): circular.calculate(1,0,2)
    with pytest.raises(ValueError): collision.calculate(1,1,0,0,1.5)
