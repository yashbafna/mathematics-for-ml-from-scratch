# Mathematics for ML from Scratch

Independent Python and NumPy implementations of mathematical concepts used
in machine learning and deep learning. Each topic will connect its derivation
to numerical behavior and a concrete ML application.

## Implementation philosophy

Keep each implementation focused and use type hints and docstrings to make
inputs, shapes, and return values clear. Explain the intuition and equations,
then test against hand-computable cases, invariants, and reference libraries
where appropriate. Use SciPy and scikit-learn for reference comparisons and
Matplotlib for visualization.

Document numerical assumptions, tolerances, and failure cases. For experiments,
record the random seed, input scale and dtype, and the command or notebook used
to reproduce the results.

## Installation and execution

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run
the commands from the repository root. Python 3.12 is the minimum version.

```bash
uv sync --locked --python 3.12
```

Start JupyterLab with the optional experiment dependencies.

```bash
uv run --locked --group experiments jupyter lab
```

## Tests and code quality

```bash
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
```

GitHub Actions runs these checks on Python 3.12 for pushes and pull requests.
The initial suite contains a NumPy environment smoke test.

## Repository structure and progress

Create the topic folders below as implementations are added. Keep automated
checks in `tests/`, experiment notebooks in `notebooks/`, and shared technical
notes in `docs/`. The workflow lives in `.github/workflows/`.

### Linear algebra · `linear_algebra/`

- [ ] Covariance (`covariance/`)
- [ ] Principal component analysis (`pca/`)
- [ ] Singular value decomposition (`svd/`)
- [ ] Image compression (`image_compression/`)

### Probability · `probability/`

- [ ] Distributions (`distributions/`)
- [ ] Bayesian inference (`bayesian_inference/`)
- [ ] Monte Carlo methods (`monte_carlo/`)

### Statistics · `statistics/`

- [ ] Maximum likelihood (`maximum_likelihood/`)
- [ ] Maximum a posteriori estimation (`maximum_a_posteriori/`)
- [ ] Sampling (`sampling/`)
- [ ] Hypothesis testing (`hypothesis_testing/`)

### Calculus · `calculus/`

- [ ] Numerical differentiation (`numerical_differentiation/`)
- [ ] Gradients (`gradients/`)
- [ ] Gradient checking (`gradient_checking/`)

### Optimization · `optimization/`

- [ ] Gradient descent (`gradient_descent/`)
- [ ] Stochastic gradient descent (`stochastic_gradient_descent/`)
- [ ] Momentum (`momentum/`)
- [ ] Adam (`adam/`)

### Information theory · `information_theory/`

- [ ] Entropy (`entropy/`)
- [ ] Cross-entropy (`cross_entropy/`)
- [ ] Kullback–Leibler divergence (`kl_divergence/`)

## Learning references

- Deisenroth, Faisal, and Ong, [Mathematics for Machine Learning](https://mml-book.github.io/)
- Boyd and Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/)

## License

[MIT](LICENSE)
