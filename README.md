# ÜLGEN

ÜLGEN is an open-source aerospace engineering platform for computational physics,
scientific simulation, experimental rocketry, and spacecraft engineering. Its
library-first design pairs an independent scientific computing engine with a
planned native GTK4 desktop application.

## First milestone

The first release focuses on an independent orbital mechanics engine, starting
with the Earth–Moon system and designed to support future Solar System models.
The first milestone is a tested foundational physics library with celestial body
and state vector models and two-body orbital mechanics. The library will document
its physical assumptions, units, reference frames, numerical limitations, and
validation methods.

The repository currently contains the Python package scaffold. ÜLGEN is intended
for education and preliminary engineering analysis.

## Development setup

Use Python 3.12 or later. To install the package and its development tools in an
active virtual environment, run:

```sh
python -m pip install -e '.[dev]'
```

## License

ÜLGEN is released under the [MIT License](LICENSE).
