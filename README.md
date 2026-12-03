# Mathematics for ML from Scratch

Notebook-based explorations of the mathematics behind machine learning and
deep learning, with space for derivations, NumPy experiments, and correctness
checks. The notebooks are templates. See the [roadmap](ROADMAP.md) for
individual concepts, priorities, and suggested learning activities.

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run
these commands from the repository root.

```bash
uv sync --locked --python 3.12 --group experiments
uv run --locked --group experiments jupyter lab
```

Run local checks with `uv run --locked pytest`,
`uv run --locked ruff check .`, and `uv run --locked ruff format --check .`.

## Notebooks

**Prerequisite: NumPy Fundamentals**

Start with the [NumPy Fundamentals learning sequence](00_numpy_fundamentals/README.md) before the mathematics notebooks. These exercises also prepare you for machine learning implementations.

- [Array Fundamentals](00_numpy_fundamentals/array_fundamentals.ipynb)
- [Indexing and Slicing](00_numpy_fundamentals/indexing_and_slicing.ipynb)
- [Broadcasting](00_numpy_fundamentals/broadcasting.ipynb)
- [Vectorization](00_numpy_fundamentals/vectorization.ipynb)
- [Random Operations](00_numpy_fundamentals/random_operations.ipynb)

**Linear Algebra**

- [Vectors and Matrices](01_linear_algebra/01_vectors_and_matrices.ipynb)
- [Transformations Basis and Rank](01_linear_algebra/02_transformations_basis_and_rank.ipynb)
- [Eigenvalues and Eigenvectors](01_linear_algebra/03_eigenvalues_and_eigenvectors.ipynb)
- [Covariance and PCA](01_linear_algebra/04_covariance_and_pca.ipynb)
- [SVD and Image Compression](01_linear_algebra/05_svd_and_image_compression.ipynb)
**Probability**

- [Probability and Bayes](02_probability/01_probability_and_bayes.ipynb)
- [Probability Distributions](02_probability/02_probability_distributions.ipynb)
- [Expectation and Variance](02_probability/03_expectation_and_variance.ipynb)
- [Monte Carlo Sampling](02_probability/04_monte_carlo_sampling.ipynb)
**Statistics**

- [Descriptive Statistics](03_statistics/01_descriptive_statistics.ipynb)
- [Sampling and CLT](03_statistics/02_sampling_and_clt.ipynb)
- [MLE and MAP](03_statistics/03_mle_and_map.ipynb)
- [Statistical Inference](03_statistics/04_statistical_inference.ipynb)
**Calculus**

- [Derivatives and Chain Rule](04_calculus/01_derivatives_and_chain_rule.ipynb)
- [Gradients Jacobian Hessian](04_calculus/02_gradients_jacobian_hessian.ipynb)
- [Numerical Differentiation](04_calculus/03_numerical_differentiation.ipynb)
**Optimization**

- [Gradient Descent](05_optimization/01_gradient_descent.ipynb)
- [SGD and Mini Batch](05_optimization/02_sgd_and_mini_batch.ipynb)
- [Momentum and Adaptive Optimizers](05_optimization/03_momentum_and_adaptive_optimizers.ipynb)
- [Optimizer Comparison](05_optimization/04_optimizer_comparison.ipynb)
**Information Theory**

- [Entropy and Cross Entropy](06_information_theory/01_entropy_and_cross_entropy.ipynb)
- [KL Divergence and Perplexity](06_information_theory/02_kl_divergence_and_perplexity.ipynb)
**Numerical Methods**

- [Numerical Stability](07_numerical_methods/01_numerical_stability.ipynb)
- [Gradient Checking](07_numerical_methods/02_gradient_checking.ipynb)
- [Automatic Differentiation](07_numerical_methods/03_automatic_differentiation.ipynb)

Advanced mathematics topics are listed in the [roadmap](ROADMAP.md#advanced-mathematics).

## Learning references

- Deisenroth, Faisal, and Ong, [Mathematics for Machine Learning](https://mml-book.github.io/)
- Boyd and Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/)

## License

[MIT](LICENSE)
