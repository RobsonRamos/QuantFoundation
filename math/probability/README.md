When you think of probability, what images come to mind? Perhaps you think of gambling-related examples, like the probability of winning the lottery or getting a pair with two dice. Maybe it is predicting stock performance, the outcome of a political election, or whether your flight will arrive on time. Our world is full of uncertainties we want to measure. Maybe that is the word we should focus on: uncertainty. How do we measure something that we are uncertain about? In the end, probability is the theoretical study of measuring certainty that an event will happen. It is a foundational discipline for statistics, hypothesis testing, machine learning, and other topics in this book. A lot of folks take probability for granted and assume they understand it. However, it is more nuanced and complicated than most people think. While the theorems and ideas of probability are mathematically sound, it gets more complex when we introduce data and venture into statistics. We will cover that in Chapter 3 on statistics and hypothesis testing. In this chapter, we will discuss what probability is. Then we will cover probability math concepts, Bayes’ Theorem, the binomial distribution, and the beta distribution.

---

## 📓 Notebooks

| # | Notebook | Topics |
|---|---|---|
| 1 | [Understanding probability](1_understanding.ipynb) | Probability in finance, probability scale, sample space and events (die), classical formula, complement rule, frequentist estimates from returns, law of large numbers, frequentist vs. Bayesian, likelihood, odds, win rate vs. expected value |
| 2 | [Joint probability](2_joint_probability.ipynb) | Intersection (AND) with a die and a Venn diagram, contingency tables, independence, union (OR), mutually exclusive events |
| 3 | [Conditional probability](3_conditional_probability.ipynb) | Conditional (GIVEN) as a smaller universe, multiplication rule, $P(A \mid B) \neq P(B \mid A)$, independence in depth, law of total probability with a probability tree, inverting a condition |
| 4 | [Bayes' Theorem](4_bayes_theorem.ipynb) | Prior, likelihood, evidence and posterior step by step (market regime); false positives and the base rate fallacy; bull market detection; trusting a trading signal (recall vs. precision); sequential updating |
| 5 | [Binomial distribution](5_binomial_distribution.ipynb) | Number of successes in $n$ independent trials, binomial coefficient, PMF and CDF, exactly / at least / at most, expected value $E(X) = np$, variance preview, is a backtest win rate just luck? |
| 6 | [Expected value, variance and standard deviation](6_variance_and_standard_deviation.ipynb) | Airline no-shows (binomial recap), variance as spread around the mean, $np(1-p)$ and why $p = 0.5$ varies most, standard deviation, the 68-95-99.7 rule, same return with different volatility |
| 7 | [Distributions, the CDF and quantiles](7_distributions_cdf_quantiles.ipynb) | Discrete vs. continuous variables, PMF vs. PDF, why $P(X = x) = 0$ for continuous variables, the CDF and its link to the PDF, quantiles as the inverse CDF, parametric Value at Risk (VaR) |
| 8 | [Bernoulli distribution](8_bernoulli_distribution.ipynb) | One trial with two outcomes (a single trade), the parameter $p$, PMF $p^x(1-p)^{1-x}$, $E[X] = p$, $\text{Var}(X) = p(1-p)$ via $X^2 = X$, win rate as the mean of 0/1 outcomes, binomial as a sum of Bernoullis, why a 0/1 outcome ignores trade size |

**Quick reference**

| Concept | Formula |
|---|---|
| Classical probability | $P(A) = \dfrac{\text{favorable outcomes}}{\text{possible outcomes}}$ (equally likely outcomes) |
| Complement | $P(A^c) = 1 - P(A)$ |
| Joint (AND) | $P(A \cap B) = P(A \mid B)\,P(B)$ |
| Conditional (GIVEN) | $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ |
| Union (OR) | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ |
| Independent events | $P(A \cap B) = P(A)\,P(B)$ |
| Mutually exclusive events | $P(A \cap B) = 0$ |
| Total probability | $P(A) = \sum_i P(A \mid B_i)\,P(B_i)$ |
| Bayes' Theorem | $P(A \mid B) = \dfrac{P(B \mid A)\,P(A)}{P(B)}$ |
| Binomial | $P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}$ |
| Binomial mean and variance | $E(X) = np$, $\text{Var}(X) = np(1-p)$ |
| Standard deviation | $\sigma = \sqrt{\text{Var}(X)}$, binomial: $\sqrt{np(1-p)}$ |
| CDF | $F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\,dt$ |
| Quantile | $Q(p) = F^{-1}(p)$, normal: $Q(p) = \mu + z_p\,\sigma$ |
| Parametric VaR (95%) | $\text{VaR} = -(\mu + z_{0.05}\,\sigma)$, $z_{0.05} \approx -1.645$ |
| Bernoulli | $P(X = x) = p^x (1-p)^{1-x}$, $E[X] = p$, $\text{Var}(X) = p(1-p)$ |
