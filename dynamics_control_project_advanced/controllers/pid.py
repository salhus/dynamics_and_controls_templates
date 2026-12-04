"""PID controller acting on one component of the state."""

from dataclasses import dataclass, field

import numpy as np

from controllers.base import Controller
from core.utils import clamp


@dataclass
class PID(Controller):
    kp: float
    ki: float
    kd: float
    integral: float = 0.0
    prev_error: float = 0.0
    u_min: float = -np.inf
    u_max: float = np.inf
    state_index: int = 0  # which state component is regulated to the reference
    _initialized: bool = field(default=False, init=False, repr=False)

    def compute(self, error, dt):
        error = float(error)
        # No derivative "kick" on the very first sample
        derivative = (error - self.prev_error) / dt if (dt > 0 and self._initialized) else 0.0
        self.prev_error = error
        self._initialized = True

        new_integral = self.integral + error * dt
        u = self.kp*error + self.ki*new_integral + self.kd*derivative
        u_sat = clamp(u, self.u_min, self.u_max)
        # Anti-windup: only integrate while the output is not saturated
        if u_sat == u:
            self.integral = new_integral
        return float(u_sat)

    def control(self, t, state, reference, dt):
        ref = np.atleast_1d(reference)
        ref = ref[self.state_index] if ref.size > 1 else ref[0]
        return self.compute(ref - state[self.state_index], dt)

    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0
        self._initialized = False
