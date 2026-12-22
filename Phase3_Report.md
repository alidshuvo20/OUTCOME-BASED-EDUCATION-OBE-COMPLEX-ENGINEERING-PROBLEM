# Phase 3 Report — Random Variables and Probability Distributions

## 1. Discrete Random Variable and Distribution
### Bernoulli trial
A single customer is either a smoker or not:
- p = P(smoker) = 0.2048
- Expectation = p = 0.2048
- Variance = p(1-p) = 0.1628

### Binomial distribution
Let X = number of smokers in a random sample of 10 customers.
- X ~ Binomial(n = 10, p = 0.2048)
- E(X) = n*p = 2.0478
- Var(X) = n*p*(1-p) = 1.6285
- SD(X) = 1.2761
- P(X = 0) = 0.1011
- P(X = 1) = 0.2604
- P(X = 2) = 0.3018
- P(X >= 3) = 0.3367

### Geometric distribution (extra context)
Let T = number of customers checked until the first smoker appears.
- P(success) = 0.2048
- Mean = 1/p = 4.8832
- Variance = (1-p)/p^2 = 18.9625
- P(first smoker on 3rd trial) = 0.1295

Chart saved: `phase3_binomial_pmf.png`

## 2. Continuous Random Variable and Distribution
### Exponential distribution for Charges
Insurance charges are continuous, positive, and right-skewed, so Exponential is used as a simple continuous model.
- Sample mean = 13270.42
- Rate lambda = 1/mean = 0.00007536
- Expectation = 1/lambda = 13270.42
- Variance = 1/lambda^2 = 176104107.10
- P(Y <= 10000) approx = 0.5293
- P(Y > 20000) approx = 0.2215

### Normal distribution for BMI
BMI is symmetric and can be modeled as Normal.
- Mean = 30.66
- Variance = 37.19
- Standard Deviation = 6.10
- Model: W ~ Normal(mu = 30.66, sigma = 6.10)

## 3. Standard Normal Distribution
For BMI = 35:
- z = (35 - 30.66) / 6.10 = 0.7111
- P(BMI > 35) from Normal model = 0.2385
- Empirical P(BMI > 35) in data = 0.2362
- Standard normal check: P(-1.96 < Z < 1.96) = 0.9500

## 4. Central Limit Theorem (CLT) Demonstration
- Raw charges are strongly right-skewed.
- We drew 1000 repeated random samples, each of size n = 30.
- Population mean = 13270.42, Population SD = 12110.01
- Observed mean of sample means = 13316.16
- Observed SD of sample means = 2249.24
- Theoretical standard error = sigma / sqrt(n) = 2210.98

Chart saved: `phase3_clt_demonstration.png`

**Explanation:** Even though raw charges are skewed, the distribution of sample means becomes approximately normal and centered around the population mean. This confirms the Central Limit Theorem for sample size n = 30.

## 5. Summary Table
| Random Variable | Distribution | Expectation | Variance | Probability Example |
|---|---|---|---|---|
| Smoker (Bernoulli) | Bernoulli | 0.2048 | 0.1628 | P(Smoker)=0.2048 |
| Smokers in 10 (X) | Binomial(n=10, p=0.2048) | 2.0478 | 1.6285 | P(X>=3)=0.3367 |
| Trials to first smoker | Geometric | 4.8832 | 18.9625 | P(T=3)=0.1295 |
| Charges (Y) | Exponential(lambda=0.000075) | 13270.42 | 176104107.1 | P(Y>20000)=0.2215 |
| BMI (W) | Normal(mu=30.66, sigma=6.10) | 30.66 | 37.19 | P(W>35)=0.2385 |
