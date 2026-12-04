import numpy as np
import pytest

from simulation.simulator import Simulator
from systems.mass_spring_damper import MassSpringDamper


def test_history_starts_at_initial_state_and_ends_at_tf():
    h = Simulator(MassSpringDamper(1.0, 1.0, 0.0)).run(x0=[1.0, 0.0], dt=0.01, tf=1.0)
    assert len(h["t"]) == 101
    assert h["t"][0] == 0.0 and np.isclose(h["t"][-1], 1.0)
    assert np.array_equal(h["state"][0], [1.0, 0.0])


@pytest.mark.parametrize("integrator, tol", [("rk4", 1e-8), ("euler", 1e-1)])
def test_integrators_match_analytic_oscillator(integrator, tol):
    h = Simulator(MassSpringDamper(1.0, 1.0, 0.0)).run(x0=[1.0, 0.0], dt=0.01, tf=2.0, integrator=integrator)
    assert np.max(np.abs(h["state"][:, 0] - np.cos(h["t"]))) < tol


def test_unknown_integrator_rejected():
    with pytest.raises(ValueError):
        Simulator(MassSpringDamper(1.0, 1.0, 0.0)).run(x0=[0, 0], dt=0.1, tf=1.0, integrator="rk45")
