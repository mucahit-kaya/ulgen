import math
from dataclasses import dataclass


@dataclass(frozen=True)
class CelestialBody:
    """Represent the fundamental properties of a celestial body.

    Attributes:
        name: Name of the celestial body.
        radius: Mean radius in metres (m).
        mu: Standard gravitational parameter in m^3/s^2.

    Notes:
        The body is assumed to be spherically symmetric.
        Rotational effects are neglected.
    """

    name: str
    radius: float
    mu: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Name cannot be empty or whitespace.")

        if not math.isfinite(self.radius) or self.radius <= 0:
            raise ValueError("Radius must be positive and finite.")

        if not math.isfinite(self.mu) or self.mu <= 0:
            raise ValueError(
                "Gravitational parameter (mu) must be positive and finite."
            )

    @property
    def surface_gravity(self) -> float:
        """Return the surface gravitational acceleration in m/s^2."""
        return self.mu / self.radius**2
