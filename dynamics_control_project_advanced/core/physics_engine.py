"""Automatic equations of motion from a Lagrangian using SymPy.

Example (simple pendulum, theta = 0 hanging down)::

    th, dth, tau = sp.symbols('theta dtheta tau')
    m, l, g = 1.0, 1.0, 9.81
    L = 0.5*m*l**2*dth**2 + m*g*l*sp.cos(th)
    engine = PhysicsEngine([th], [dth], L, generalized_forces=[tau], inputs=[tau])
    engine.dynamics(0.0, [0.1, 0.0], 0.0)   # -> [dtheta, ddtheta]
"""

import numpy as np
import sympy as sp


class PhysicsEngine:
    """Derive M(q) ddq = rhs(q, dq, u) from L(q, dq) and generalized forces."""

    def __init__(self, q_symbols, dq_symbols, L, generalized_forces=None, inputs=()):
        self.q = list(q_symbols)
        self.dq = list(dq_symbols)
        self.L = L
        self.n = len(self.q)
        if len(self.dq) != self.n:
            raise ValueError("q_symbols and dq_symbols must have the same length")
        self.inputs = list(inputs)
        self.Q = list(generalized_forces) if generalized_forces is not None else [0] * self.n
        if len(self.Q) != self.n:
            raise ValueError("generalized_forces must have one entry per coordinate")

        self.ddq = list(sp.symbols(f'ddq0:{self.n}'))
        self.eqns = self._lagrange_eqns()
        M, rhs = sp.linear_eq_to_matrix(self.eqns, self.ddq)
        self.mass_matrix = sp.simplify(M)
        self.rhs = sp.simplify(rhs)

        # lambdify needs at least one input symbol to keep a uniform signature
        u_syms = self.inputs if self.inputs else [sp.Dummy('u')]
        args = (tuple(self.q), tuple(self.dq), tuple(u_syms))
        self._n_inputs = len(u_syms)
        self._M = sp.lambdify(args, self.mass_matrix, 'numpy')
        self._rhs = sp.lambdify(args, self.rhs, 'numpy')

    def _lagrange_eqns(self):
        """Euler-Lagrange: d/dt(dL/d(dq_i)) - dL/dq_i - Q_i = 0."""
        eqns = []
        for i in range(self.n):
            dL_dq = sp.diff(self.L, self.q[i])
            dL_ddq = sp.diff(self.L, self.dq[i])
            d_dt = sum(sp.diff(dL_ddq, self.q[j]) * self.dq[j]
                       + sp.diff(dL_ddq, self.dq[j]) * self.ddq[j]
                       for j in range(self.n))
            eqns.append(sp.expand(d_dt - dL_dq - self.Q[i]))
        return eqns

    def accelerations(self, q, dq, u=0.0):
        u = np.broadcast_to(np.atleast_1d(np.asarray(u, dtype=float)), (self._n_inputs,))
        q, dq = tuple(np.atleast_1d(q)), tuple(np.atleast_1d(dq))
        M = np.array(self._M(q, dq, tuple(u)), dtype=float)
        rhs = np.array(self._rhs(q, dq, tuple(u)), dtype=float).reshape(-1)
        return np.linalg.solve(M, rhs)

    def dynamics(self, t, state, u=0.0):
        """State-space form: state = [q, dq] -> [dq, ddq]."""
        state = np.asarray(state, dtype=float)
        q, dq = state[:self.n], state[self.n:]
        return np.concatenate([dq, self.accelerations(q, dq, u)])

    def numeric_f(self, q_val, dq_val, u=0.0):
        """Backwards-compatible alias returning the accelerations."""
        return self.accelerations(q_val, dq_val, u)
