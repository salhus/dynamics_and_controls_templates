"""Closed-loop simulation: plant + optional controller + optional observer."""

import numpy as np

from core.integrators import get_integrator


class Simulator:
    def __init__(self, system, controller=None, observer=None):
        self.system = system
        self.controller = controller
        self.observer = observer

    def _control(self, t, x, ref, dt):
        if self.controller is None:
            return 0.0
        if hasattr(self.controller, 'control'):
            return self.controller.control(t, x, ref, dt)
        # Legacy controllers exposing only compute(error, dt) regulate state[0]
        return self.controller.compute(np.atleast_1d(ref)[0] - x[0], dt)

    def run(self, x0, dt, tf, reference=0.0, integrator='rk4', measurement=None,
            noise=None, disturbance=None, use_estimate=False):
        """Simulate from t = 0 to t = tf with a fixed step ``dt``.

        reference    -- constant (scalar / state-sized array) or callable ref(t)
        integrator   -- 'rk4' (default) or 'euler'
        measurement  -- y = measurement(x); defaults to the full state
        noise        -- callable noise(t) added to y
        disturbance  -- callable d(t) added to the applied input
        use_estimate -- feed the observer's estimate to the controller instead
                        of the true state (requires an observer)

        Returns a dict of numpy arrays: t, state, u, y, reference and, when an
        observer is used, x_hat. Index k holds values at time t[k]; u[k] is the
        input applied over [t[k], t[k+1]).
        """
        if use_estimate and self.observer is None:
            raise ValueError("use_estimate=True requires an observer")
        step = get_integrator(integrator)
        n_steps = int(round(tf / dt))
        state = np.array(x0, dtype=float)
        if self.controller is not None and hasattr(self.controller, 'reset'):
            self.controller.reset()

        history = {'t': [], 'state': [], 'u': [], 'y': [], 'reference': []}
        if self.observer is not None:
            history['x_hat'] = []

        u_prev = 0.0
        for k in range(n_steps + 1):
            t = k * dt
            ref = reference(t) if callable(reference) else reference

            y = np.atleast_1d(measurement(state) if measurement else state).astype(float)
            if noise is not None:
                y = y + noise(t)

            feedback = state
            if self.observer is not None:
                if k > 0:
                    self.observer.predict(u_prev, dt)
                x_hat = np.array(self.observer.update(y), dtype=float)
                history['x_hat'].append(x_hat.copy())
                if use_estimate:
                    feedback = x_hat

            u = self._control(t, feedback, ref, dt)
            u_applied = u + disturbance(t) if disturbance is not None else u

            history['t'].append(t)
            history['state'].append(state.copy())
            history['u'].append(u_applied)
            history['y'].append(y.copy())
            history['reference'].append(ref)

            if k < n_steps:
                state = step(self.system.dynamics, t, state, u_applied, dt)
            u_prev = u_applied

        return {key: np.asarray(val) for key, val in history.items()}
