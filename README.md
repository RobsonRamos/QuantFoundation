<div align="center">

# 🧮 Quant Foundation

**The math behind quantitative finance, worked out in Python: calculus, linear algebra, probability and statistics.**

[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SymPy](https://img.shields.io/badge/SymPy-3B5526?logo=sympy&logoColor=white)](https://www.sympy.org/)
[![Conda](https://img.shields.io/badge/Conda-44A833?logo=anaconda&logoColor=white)](https://docs.conda.io/)
[![Status](https://img.shields.io/badge/status-in_progress-orange)](#-roadmap)

[Overview](#-overview) •
[Why it's challenging](#-why-its-challenging) •
[Roadmap](#-roadmap) •
[Structure](#-structure) •
[Getting started](#-getting-started)

</div>

---

## 🔎 Overview

This repository is my study of the **mathematical foundations of quantitative finance**. Each topic is turned into small Python scripts, using **SymPy** for symbolic math and checking results numerically, so the concepts are understood from first principles and not only applied through libraries.

| | |
|---|---|
| **Field of study** | Calculus · Linear algebra · Probability · Statistics · Stochastic calculus |
| **Tools** | Python · SymPy · Conda |
| **Format** | Short, self-contained scripts, one concept per file |

---

## 🧠 Why it's challenging

- **Theory before tools.** Pricing models, risk measures and portfolio optimization all rest on limits, derivatives, integrals, matrices and distributions. Applying them well means understanding where they come from.
- **Symbolic vs. numeric.** SymPy gives exact answers (`limit(1/x, x, oo) = 0`), while real-world finance runs on floating-point approximations. Knowing when each approach applies, and where they disagree, is part of the work.
- **From deterministic to stochastic.** Ordinary calculus is the bridge to **Itô calculus** and **stochastic differential equations**, the language of Black-Scholes and modern derivatives pricing.

```mermaid
mindmap
  root((Quant<br/>Foundation))
    Calculus
      Limits
      Derivatives
      Integrals
      Series
      Optimization
    Linear Algebra
      Vectors & Matrices
      Eigenvalues
      Decompositions
    Probability
      Random variables
      Distributions
      Expectation & variance
    Statistics
      Estimation
      Hypothesis testing
      Regression
    Stochastic Calculus
      Brownian motion
      Itô's lemma
      SDEs
```

---

## 🗺 Roadmap

```mermaid
flowchart LR
    A[📐 Calculus] --> B[🔢 Linear<br/>algebra]
    B --> C[🎲 Probability]
    C --> D[📊 Statistics]
    D --> E[🌊 Stochastic<br/>calculus]
    E --> F[💹 Quant<br/>applications]
```

| # | Module | Topics | Status |
|---|---|---|---|
| 01 | [Calculus](math/calculus) | Limits, derivatives, integrals, Taylor series, optimization | 🚧 In progress |
| 02 | Linear algebra | Matrices, eigenvalues, covariance matrices, PCA | ⏳ Planned |
| 03 | [Probability](math/probability) | Joint and conditional probability, Bayes' theorem, binomial distribution, expected value, variance and standard deviation, CDF, quantiles and VaR, Bernoulli distribution | 🚧 In progress |
| 04 | Statistics | Estimation, hypothesis testing, linear regression | ⏳ Planned |
| 05 | Stochastic calculus | Brownian motion, Itô's lemma, geometric Brownian motion | ⏳ Planned |
| 06 | Quant applications | Black-Scholes derivation, portfolio math, risk measures | ⏳ Planned |

---

## 🗂 Structure

```text
QuantFoundation/
└── math/
    ├── calculus/
    │   ├── README.md                    # Module intro + MIT OpenCourseWare study guide
    │   ├── 1_number_theory.ipynb        # Number sets: natural, whole, integer, rational, irrational
    │   ├── 2_functions.ipynb            # Functions: charting, multiple inputs
    │   ├── 3_expoentes.ipynb            # Exponent rules, exponential function graphs
    │   ├── 4_logarithms.ipynb           # Logarithm properties, change of base, log graphs
    │   ├── 5_euler_natural_log.ipynb    # Euler's number e, continuous compounding, ln
    │   ├── 6_limits.ipynb               # Limits with SymPy
    │   ├── 7_derivatives.ipynb          # Derivatives: limit definition, rules, SymPy
    │   ├── 8_partial_derivatives.ipynb  # Partial derivatives
    │   ├── 9_chain_rule.ipynb           # Chain rule
    │   └── 10_integrals.ipynb           # Integrals: area under a curve, SymPy, limits
    ├── linear_algebra/                  # planned
    ├── probability/
    │   ├── README.md                    # What probability is + quick reference
    │   ├── 1_understanding.ipynb        # Probability applied to finance, odds, likelihood
    │   ├── 2_joint_probability.ipynb    # AND, OR, independence, mutually exclusive
    │   ├── 3_conditional_probability.ipynb  # GIVEN, multiplication rule, total probability
    │   ├── 4_bayes_theorem.ipynb        # Prior, likelihood, posterior, regime detection
    │   ├── 5_binomial_distribution.ipynb  # Wins in n trades, is a backtest result luck?
    │   ├── 6_variance_and_standard_deviation.ipynb  # Spread, 68-95-99.7 rule, volatility as risk
    │   ├── 7_distributions_cdf_quantiles.ipynb  # PMF vs PDF, CDF, percentiles, Value at Risk
    │   └── 8_bernoulli_distribution.ipynb  # One trade as 0/1, E[X] = p, Var = p(1-p)
    ├── statistics/                      # planned
    └── optimization/                    # planned
```

Each notebook explains a concept, then checks it with SymPy (exact, symbolic) and with plain Python (numeric). Example from [7_derivatives.ipynb](math/calculus/7_derivatives.ipynb):

```python
from sympy import *

x, s = symbols('x s')
f = x**2

# formal definition of the derivative: slope between x and x + s, with s → 0
slope_f = (f.subs(x, x + s) - f) / s
print(limit(slope_f, s, 0))  # 2*x
```

The calculus module follows MIT OpenCourseWare **18.01SC** (Single Variable Calculus) and **18.02SC** (Multivariable Calculus). See the [study guide](math/calculus/README.md#5--study-resources-mit-opencourseware).

---

## 🚀 Getting started

```bash
git clone https://github.com/RobsonRamos/QuantFoundation.git
cd QuantFoundation

conda create -n quant-env python=3 sympy numpy pandas scipy matplotlib jupyterlab
conda activate quant-env

jupyter lab math/calculus
```

---

## 🔗 Related projects

- [**PythonForFinance**](https://github.com/RobsonRamos/PythonForFinance): notebooks from NumPy basics to portfolio optimization, CAPM and algorithmic trading.
- [**DerivativesSimulator**](https://github.com/RobsonRamos/DerivativesSimulator): option pricing with Black-Scholes, Black-76 and EWMA volatility.
- [**SensitivityAnalysis**](https://github.com/RobsonRamos/SensitivityAnalysis): regression-based stress test of a gold miner's P/E against gold and copper prices.

---

<div align="center">

Made with ☕ by [Robson Ramos](https://github.com/RobsonRamos) · Leave a ⭐ if you find it useful

</div>
