"""Common controller interface used by the Simulator."""

from abc import ABC, abstractmethod


class Controller(ABC):
    @abstractmethod
    def control(self, t, state, reference, dt):
        """Return the control input given the (estimated) full state."""

    def reset(self):
        """Clear any internal memory (integrators, previous errors...)."""
