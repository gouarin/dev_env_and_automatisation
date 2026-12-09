# splinart-cpp

[![CI](https://github.com/gouarin/splinart-cpp/actions/workflows/ci.yml/badge.svg)](https://github.com/gouarin/splinart-cpp/actions/workflows/ci.yml)
[![Documentation](https://github.com/gouarin/splinart-cpp/actions/workflows/doc.yml/badge.svg)](https://gouarin.github.io/splinart-cpp)
[![Release](https://img.shields.io/github/v/release/gouarin/splinart-cpp)](https://github.com/gouarin/splinart-cpp/releases)
[![Conda](https://img.shields.io/conda/vn/votre_compte/splinart-cpp)](https://anaconda.org/votre_compte/splinart-cpp)
[![License](https://img.shields.io/github/license/gouarin/splinart-cpp)](LICENSE)

Generative art with circles and splines: splinart-cpp draws circles, then moves their points a little at a time and plots the cubic spline that goes through them, like sand blown around a ring.

![An image drawn by splinart-cpp](tests/data/reference.png)

## Installation

With [pixi](https://pixi.sh), from the conda channel of the project:

```bash
pixi global install --channel conda-forge --channel votre_compte splinart-cpp
```

From the sources:

```bash
git clone https://github.com/gouarin/splinart-cpp.git
cd splinart-cpp
pixi run build
```

The executable is then `.build/splinart-cpp`.

## Usage

```bash
splinart-cpp --help
```

The image above was drawn with

```bash
splinart-cpp --seed 42 --img-size 200 --nb-samples 1000 --output reference.png
```

Without `--output`, the image opens in a window. The same seed always gives the same image.

## Documentation

The [documentation](https://gouarin.github.io/splinart-cpp) explains how the splines are drawn and describes the C++ API.

## Contributing

Found a bug or want a new feature? [Open an issue](https://github.com/gouarin/splinart-cpp/issues/new/choose): the forms ask for what we need to help you.

To propose a change, open a pull request. Install the hooks with `pixi run -e lint pre-commit install` and give the pull request a [conventional commit](https://www.conventionalcommits.org/en/v1.0.0/) title: it becomes the commit message and decides the next version.

## License

splinart-cpp is distributed under the [BSD-3-Clause license](LICENSE).
