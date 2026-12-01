# Mathematics for ML Roadmap

**P0** covers essential foundations. **P1** topics can be learned alongside ML and deep learning. **P2** is optional and research-oriented.

Start with the NumPy fundamentals prerequisite, then vectors, matrix multiplication, basic probability, derivatives, and gradients. Then apply gradient descent to a simple regression problem. Pick up covariance and PCA for dimensionality reduction, likelihood for probabilistic models, and cross-entropy for classifiers. Start ML alongside these foundations and revisit the remaining notebooks as they become relevant.

## NumPy Fundamentals (Prerequisite)

Complete the [NumPy Fundamentals learning sequence](00-numpy-fundamentals/README.md) before mathematical and machine learning implementations.

- [ ] [Array fundamentals](00-numpy-fundamentals/array_fundamentals.ipynb) · **P0** · Creation, dimensions, shapes, data types, reshape, transpose, axes
- [ ] [Indexing and slicing](00-numpy-fundamentals/indexing_and_slicing.ipynb) · **P0** · Slices, boolean and fancy indexing, copies, views
- [ ] [Broadcasting](00-numpy-fundamentals/broadcasting.ipynb) · **P0** · Shape compatibility, element-wise operations
- [ ] [Vectorization](00-numpy-fundamentals/vectorization.ipynb) · **P0** · Loops, aggregation, dot products, matrix multiplication, benchmarking
- [ ] [Random operations](00-numpy-fundamentals/random_operations.ipynb) · **P0** · Generators, seeds, sampling, shuffling, permutations, reproducibility

## Linear Algebra

### [Vectors and Matrices](01_linear_algebra/01_vectors_and_matrices.ipynb)

- [ ] Vector norms · **P0** · Understanding only
- [ ] Dot products · **P0** · Understanding only
- [ ] Matrix multiplication · **P0** · Understanding only
- [ ] Transposes and identities · **P0** · Understanding only

### [Transformations Basis and Rank](01_linear_algebra/02_transformations_basis_and_rank.ipynb)

- [ ] Linear transformations · **P0** · Understanding only
- [ ] Span and linear independence · **P0** · Understanding only
- [ ] Bases and change of coordinates · **P0** · Understanding only
- [ ] Rank and null space · **P0** · Understanding only

### [Eigenvalues and Eigenvectors](01_linear_algebra/03_eigenvalues_and_eigenvectors.ipynb)

- [ ] Eigenvalues and eigenvectors · **P0** · Understanding only
- [ ] Diagonalization · **P0** · Understanding only
- [ ] Spectral theorem for real symmetric matrices · **P0** · Understanding only

### [Covariance and PCA](01_linear_algebra/04_covariance_and_pca.ipynb)

- [ ] Sample covariance · **P0** · Understanding only
- [ ] Principal component analysis · **P0** · Complete implementation and experiment
- [ ] Explained variance and reconstruction · **P0** · Understanding only

### [SVD and Image Compression](01_linear_algebra/05_svd_and_image_compression.ipynb)

- [ ] Singular value decomposition · **P1** · Understanding only
- [ ] Low-rank approximation · **P1** · Small coding exercise
- [ ] Image compression · **P1** · Complete implementation and experiment

## Probability

### [Probability and Bayes](02_probability/01_probability_and_bayes.ipynb)

- [ ] Joint and marginal probability · **P0** · Understanding only
- [ ] Conditional probability and independence · **P0** · Understanding only
- [ ] Bayes’ rule · **P0** · Understanding only
- [ ] Bayesian inference · **P1** · Small coding exercise

### [Probability Distributions](02_probability/02_probability_distributions.ipynb)

- [ ] PMFs PDFs and CDFs · **P0** · Understanding only
- [ ] Bernoulli and binomial distributions · **P0** · Understanding only
- [ ] Gaussian distribution · **P0** · Understanding only
- [ ] Uniform and exponential distributions · **P0** · Understanding only
- [ ] Multivariate Gaussian · **P1** · Small coding exercise

### [Expectation and Variance](02_probability/03_expectation_and_variance.ipynb)

- [ ] Expectation and linearity · **P0** · Understanding only
- [ ] Variance and standard deviation · **P0** · Understanding only
- [ ] Covariance and correlation · **P0** · Understanding only

For the sample covariance matrix and its use in PCA, see [Covariance and PCA](01_linear_algebra/04_covariance_and_pca.ipynb).
- [ ] Law of total expectation · **P1** · Understanding only

### [Monte Carlo Sampling](02_probability/04_monte_carlo_sampling.ipynb)

- [ ] Random sampling and seeds · **P0** · Small coding exercise
- [ ] Monte Carlo estimation · **P1** · Complete implementation and experiment
- [ ] Monte Carlo error · **P1** · Small coding exercise
- [ ] Importance sampling · **P2** · Small coding exercise

## Statistics

### [Descriptive Statistics](03_statistics/01_descriptive_statistics.ipynb)

- [ ] Mean median and quantiles · **P0** · Understanding only
- [ ] Dispersion and outliers · **P0** · Understanding only
- [ ] Sample variance and degrees of freedom · **P0** · Understanding only

### [Sampling and CLT](03_statistics/02_sampling_and_clt.ipynb)

- [ ] Populations and random samples · **P0** · Understanding only
- [ ] Sampling distributions · **P0** · Understanding only
- [ ] Law of large numbers · **P0** · Understanding only
- [ ] Central limit theorem · **P0** · Small coding exercise

### [MLE and MAP](03_statistics/03_mle_and_map.ipynb)

- [ ] Likelihood and log-likelihood · **P0** · Understanding only
- [ ] Maximum likelihood estimation · **P0** · Small coding exercise
- [ ] Maximum a posteriori estimation · **P1** · Small coding exercise
- [ ] Priors and regularization · **P1** · Understanding only

### [Statistical Inference](03_statistics/04_statistical_inference.ipynb)

- [ ] Confidence intervals · **P1** · Small coding exercise
- [ ] Hypothesis testing · **P1** · Small coding exercise
- [ ] p-values and error types · **P1** · Understanding only
- [ ] Bootstrap intervals · **P1** · Small coding exercise

## Calculus

### [Derivatives and Chain Rule](04_calculus/01_derivatives_and_chain_rule.ipynb)

- [ ] Derivatives and local linearization · **P0** · Understanding only
- [ ] Product and chain rules · **P0** · Understanding only
- [ ] Partial derivatives · **P0** · Understanding only

### [Gradients Jacobian Hessian](04_calculus/02_gradients_jacobian_hessian.ipynb)

- [ ] Gradients and directional derivatives · **P0** · Understanding only
- [ ] Jacobians · **P0** · Small coding exercise
- [ ] Hessians and curvature · **P1** · Small coding exercise
- [ ] Second-order Taylor approximations · **P1** · Understanding only

### [Numerical Differentiation](04_calculus/03_numerical_differentiation.ipynb)

- [ ] Forward and central differences · **P0** · Small coding exercise
- [ ] Truncation and rounding error · **P1** · Small coding exercise
- [ ] Step-size sensitivity · **P1** · Small coding exercise

## Optimization

### [Gradient Descent](05_optimization/01_gradient_descent.ipynb)

- [ ] Objectives and stationary points · **P0** · Understanding only
- [ ] Convexity · **P1** · Understanding only
- [ ] Gradient descent · **P0** · Complete implementation and experiment
- [ ] Learning rate and convergence · **P0** · Small coding exercise

### [SGD and Mini Batch](05_optimization/02_sgd_and_mini_batch.ipynb)

- [ ] Stochastic gradient descent · **P0** · Small coding exercise
- [ ] Mini-batch gradient estimates · **P1** · Small coding exercise
- [ ] Gradient noise · **P1** · Understanding only

### [Momentum and Adaptive Optimizers](05_optimization/03_momentum_and_adaptive_optimizers.ipynb)

- [ ] Momentum · **P1** · Small coding exercise
- [ ] AdaGrad and RMSProp · **P1** · Understanding only
- [ ] Adam and bias correction · **P1** · Small coding exercise

### [Optimizer Comparison](05_optimization/04_optimizer_comparison.ipynb)

- [ ] Seeded optimizer comparison · **P1** · Complete implementation and experiment
- [ ] Conditioning and loss landscapes · **P1** · Small coding exercise
- [ ] Convergence and compute trade-offs · **P1** · Understanding only

## Information Theory

### [Entropy and Cross Entropy](06_information_theory/01_entropy_and_cross_entropy.ipynb)

- [ ] Self-information · **P0** · Understanding only
- [ ] Shannon entropy · **P0** · Small coding exercise
- [ ] Cross-entropy and log loss · **P0** · Small coding exercise

### [KL Divergence and Perplexity](06_information_theory/02_kl_divergence_and_perplexity.ipynb)

- [ ] KL divergence and support mismatch · **P1** · Small coding exercise
- [ ] Perplexity and logarithm bases · **P1** · Small coding exercise

## Numerical Methods

### [Numerical Stability](07_numerical_methods/01_numerical_stability.ipynb)

- [ ] Floating-point precision · **P0** · Understanding only
- [ ] Cancellation and overflow · **P0** · Small coding exercise
- [ ] Conditioning versus algorithmic stability · **P1** · Understanding only
- [ ] Stable log-sum-exp and softmax · **P1** · Small coding exercise

### [Gradient Checking](07_numerical_methods/02_gradient_checking.ipynb)

- [ ] Finite-difference gradient checking · **P1** · Complete implementation and experiment
- [ ] Error tolerances and nondifferentiable points · **P1** · Small coding exercise

### [Automatic Differentiation](07_numerical_methods/03_automatic_differentiation.ipynb)

- [ ] Computational graphs · **P1** · Understanding only
- [ ] Forward mode and Jacobian–vector products · **P1** · Understanding only
- [ ] Reverse mode and vector–Jacobian products · **P1** · Understanding only
- [ ] Reverse-mode differentiation on a scalar graph · **P1** · Small coding exercise

## Advanced Mathematics

These optional topics are reserved for future work.

- [ ] Differential equations · **P2** · Understanding only
- [ ] Stochastic processes · **P2** · Understanding only
- [ ] Fourier transforms · **P2** · Understanding only
- [ ] Variational inference · **P2** · Understanding only
- [ ] Optimal transport · **P2** · Understanding only
