from dataclasses import FrozenInstanceError

import pytest

from ulgen.orbital.bodies import CelestialBody


def test_celestial_body_creation() -> None:
    body = CelestialBody(
        name="Earth",
        radius=6.371e6,
        mu=3.986004418e14,
    )

    assert body.name == "Earth"
    assert body.radius == 6.371e6
    assert body.mu == 3.986004418e14


@pytest.mark.parametrize("name", ["", "   ", "\t\n"])
def test_invalid_name(name: str) -> None:
    with pytest.raises(ValueError):
        CelestialBody(name=name, radius=10.0, mu=1000.0)


@pytest.mark.parametrize(
    "radius",
    [0.0, -1.0, float("nan"), float("inf"), float("-inf")],
)
def test_invalid_radius(radius: float) -> None:
    with pytest.raises(ValueError):
        CelestialBody(name="Test Body", radius=radius, mu=1000.0)


@pytest.mark.parametrize(
    "mu",
    [0.0, -1.0, float("nan"), float("inf"), float("-inf")],
)
def test_invalid_mu(mu: float) -> None:
    with pytest.raises(ValueError):
        CelestialBody(name="Test Body", radius=10.0, mu=mu)


@pytest.mark.parametrize(
    ("radius", "mu", "expected"),
    [
        (10.0, 1000.0, 10.0),
        (20.0, 1000.0, 2.5),
    ],
)
def test_surface_gravity_calculation(
    radius: float,
    mu: float,
    expected: float,
) -> None:
    body = CelestialBody(name="Test Body", radius=radius, mu=mu)

    assert body.surface_gravity == pytest.approx(expected)


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("name", "Mars"),
        ("radius", 20.0),
        ("mu", 2000.0),
    ],
)
def test_body_immutability(field: str, value: str | float) -> None:
    body = CelestialBody(name="Test Body", radius=10.0, mu=1000.0)

    with pytest.raises(FrozenInstanceError):
        setattr(body, field, value)


def test_body_equality() -> None:
    body_1 = CelestialBody(
        name="Earth",
        radius=6.371e6,
        mu=3.986004418e14,
    )
    body_2 = CelestialBody(
        name="Earth",
        radius=6.371e6,
        mu=3.986004418e14,
    )

    assert body_1 == body_2
    assert body_1 is not body_2
