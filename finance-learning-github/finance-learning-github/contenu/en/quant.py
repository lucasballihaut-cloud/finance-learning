"""Module: Quantitative finance (stochastic calculus, simulation, time series, GARCH)."""

MODULE = {
    "id": "quant",
    "titre": "Quantitative finance: stochastic calculus and econometrics",
    "icone": "📐",
    "statut": "complet",
    "resume": "Brownian motion, Itô calculus, geometric Brownian motion, Ornstein-Uhlenbeck, Vasicek, CIR, Heston, change "
              "of measure, Monte Carlo, time series (AR, stationarity, cointegration) and GARCH models.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "qt-c1",
            "titre": "1. Probability refresher for finance",
            "contenu": r"""
### The basic tools

- **Expectation and variance**: $\mathbb{E}[aX + b] = a\,\mathbb{E}[X] + b$, $\mathrm{Var}(aX + b) = a^2\,\mathrm{Var}(X)$.
- **Covariance**: $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)$.
- **Normal distribution** $\mathcal N(\mu, \sigma^2)$: central moments $\mathbb{E}[(X-\mu)^3] = 0$,
  $\mathbb{E}[(X-\mu)^4] = 3\sigma^4$ (kurtosis of 3). Financial returns have a kurtosis **above 3**: fat tails.
- **Log-normal distribution**: if $X \sim \mathcal N(m, s^2)$, then $e^X$ is log-normal and
  $$
  \mathbb{E}[e^X] = e^{m + s^2/2}
  $$
  This is the formula to know by heart: the **convexity term** $s^2/2$ comes from Jensen's inequality
  ($\mathbb{E}[e^X] \ge e^{\mathbb{E}[X]}$ because the exponential is convex).

### Limit theorems

- **Law of large numbers**: the sample mean converges to the expectation (the basis of Monte Carlo).
- **Central limit theorem**: $\sqrt N (\bar X_N - \mu) / \sigma \to \mathcal N(0, 1)$; the error of a mean decreases as
  $\sigma / \sqrt N$.

### Conditional probability and martingales

- **Conditional expectation** $\mathbb{E}[X \mid \mathcal F_t]$: the best forecast of $X$ given the information available
  at $t$. Tower property: $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal F_t]\big] = \mathbb{E}[X]$.
- **Martingale**: a process whose best forecast of the future is its current value, $\mathbb{E}[M_t \mid \mathcal F_s] = M_s$
  for $s \le t$. A fair game.
- **The central idea of pricing**: under the risk-neutral probability, **discounted** prices are martingales.

### Correlating normal variables

To simulate two normals with correlation $\rho$ from two independent normals $Z_1, Z_2$:

$$
X_1 = Z_1, \qquad X_2 = \rho\, Z_1 + \sqrt{1 - \rho^2}\, Z_2
$$

In dimension $n$, use the **Cholesky decomposition** of the correlation matrix: $\Sigma = L L^\top$, then $X = L Z$.
""",
            "points_cles": [
                "E[e^X] = e^(m + s²/2) for normal X: the convexity term.",
                "CLT: the error of a mean is σ/√N.",
                "Martingale: E[M_t | F_s] = M_s; discounted prices are martingales under Q.",
                "Correlation: X₂ = ρZ₁ + √(1 − ρ²)Z₂; Cholesky in dimension n.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "qt-c2",
            "titre": "2. Brownian motion",
            "widget": "brownien",
            "contenu": r"""
### From random walk to Brownian motion

A random walk takes steps of $\pm\sqrt{\Delta t}$ every $\Delta t$. As $\Delta t \to 0$, it converges (Donsker's theorem)
to **standard Brownian motion** $W_t$, defined by:

1. $W_0 = 0$;
2. **continuous** paths;
3. **independent** increments: $W_t - W_s$ is independent of everything that happened before $s$;
4. **Gaussian** increments: $W_t - W_s \sim \mathcal N(0,\ t - s)$.

### Properties to know

| Property | Formula |
|---|---|
| Mean and variance | $\mathbb{E}[W_t] = 0$, $\mathrm{Var}(W_t) = t$ (standard deviation $\sqrt t$) |
| Covariance | $\mathrm{Cov}(W_s, W_t) = \min(s, t)$ |
| Moments | $\mathbb{E}[W_t^2] = t$, $\mathbb{E}[W_t^4] = 3t^2$ |
| Martingales | $W_t$, $W_t^2 - t$ and $e^{\sigma W_t - \sigma^2 t/2}$ are martingales |
| Scaling | $c^{-1/2} W_{ct}$ is again a Brownian motion |
| Quadratic variation | $\sum (W_{t_{i+1}} - W_{t_i})^2 \to t$, hence the rule $(dW_t)^2 = dt$ |

Example: $\mathrm{Cov}(W_2, W_5) = 2$; correlation $= 2 / \sqrt{2 \times 5} \approx 0.63$.

### Very irregular paths

A Brownian path is continuous but **nowhere differentiable**; its total variation is infinite. That is why ordinary
calculus does not apply and **Itô calculus** is needed (next chapter).

### The reflection principle

For $a > 0$, the probability that the Brownian motion exceeds $a$ before $T$ is **twice** the probability of ending above it:

$$
P\Big(\max_{t \le T} W_t \ge a\Big) = 2\,P(W_T \ge a) = 2\Big(1 - N\big(a / \sqrt T\big)\Big)
$$

Example: $T = 1$, $a = 1$: $2(1 - N(1)) \approx 31.7\%$. This is the basis for pricing **barrier options**: a barrier
"observed continuously" is hit far more often than you would think by looking only at the final price.

### Classic interview questions

- What is the distribution of $W_1 + W_2$? $W_1 + W_2 = 2W_1 + (W_2 - W_1) \sim \mathcal N(0,\ 4 + 1) = \mathcal N(0, 5)$.
- $P(W_1 > 0 \text{ and } W_2 > 0)$? With correlation $\rho = 1/\sqrt2$: $\tfrac14 + \tfrac{\arcsin \rho}{2\pi} = \tfrac38$.
""",
            "points_cles": [
                "W₀ = 0, continuous paths, independent increments N(0, t − s).",
                "Var(W_t) = t; Cov(W_s, W_t) = min(s, t); E[W_t⁴] = 3t².",
                "Quadratic variation: (dW)² = dt; nowhere differentiable.",
                "Reflection principle: P(max ≥ a) = 2P(W_T ≥ a).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "qt-c3",
            "titre": "3. Itô calculus",
            "contenu": r"""
### The Itô integral

For a **non-anticipating** process $H_t$ (one that only depends on the past), $\int_0^T H_t\, dW_t$ is the limit of the
sums $\sum H_{t_i}\,(W_{t_{i+1}} - W_{t_i})$, where $H$ is evaluated **at the start** of each interval (like a trading
strategy decided before the next move is known).

Properties:
- a **martingale** with zero expectation: $\mathbb{E}\big[\int_0^T H_t\, dW_t\big] = 0$;
- **Itô isometry**: $\mathbb{E}\Big[\big(\int_0^T H_t\, dW_t\big)^2\Big] = \mathbb{E}\Big[\int_0^T H_t^2\, dt\Big]$.

### Itô's lemma

For an Itô process $dX_t = \mu_t\, dt + \sigma_t\, dW_t$ and a smooth function $f(t, x)$:

$$
df(t, X_t) = \Big(\partial_t f + \mu_t\, \partial_x f + \tfrac12 \sigma_t^2\, \partial_{xx} f\Big)\, dt + \sigma_t\, \partial_x f\, dW_t
$$

**Calculation rules**: $(dt)^2 = 0$, $dt\, dW_t = 0$, $(dW_t)^2 = dt$. The $\tfrac12 \sigma^2 f''$ term is the difference
from ordinary calculus.

### Examples you should be able to redo

1. $f(x) = x^2$ applied to $W_t$: $d(W_t^2) = 2W_t\, dW_t + dt$. Integrating and taking expectations: $\mathbb{E}[W_t^2] = t$.
   It also follows that
   $$
   \int_0^T W_t\, dW_t = \frac{W_T^2 - T}{2}
   $$
   (and not $W_T^2/2$ as in ordinary calculus).
2. Geometric Brownian motion $dS = \mu S\, dt + \sigma S\, dW$ with $f = \ln S$:
   $$
   d\ln S_t = \big(\mu - \tfrac12 \sigma^2\big)\, dt + \sigma\, dW_t
   \quad\Rightarrow\quad
   S_T = S_0 \exp\Big(\big(\mu - \tfrac12 \sigma^2\big)T + \sigma W_T\Big)
   $$
3. Product of two processes: $d(XY) = X\, dY + Y\, dX + dX\, dY$ (the last term comes from the covariation).

### The link with Black-Scholes

Apply Itô to an option price $V(t, S_t)$ and build the portfolio $V - \Delta S$ with $\Delta = \partial_S V$: the $dW$
term disappears, the portfolio is **riskless** and must earn $r$. This gives the PDE:

$$
\partial_t V + r S\, \partial_S V + \tfrac12 \sigma^2 S^2\, \partial_{SS} V = r V
$$

The expected return $\mu$ has **disappeared**: this is the basis of risk-neutral valuation.
""",
            "points_cles": [
                "Itô integral: integrand evaluated at the start of the interval; zero expectation.",
                "Isometry: E[(∫H dW)²] = E[∫H² dt].",
                "Itô: df = (∂ₜf + μ∂ₓf + ½σ²∂ₓₓf)dt + σ∂ₓf dW; (dW)² = dt.",
                "∫W dW = (W_T² − T)/2; d ln S = (μ − σ²/2)dt + σ dW.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "qt-c4",
            "titre": "4. Diffusion models and change of measure",
            "contenu": r"""
### Geometric Brownian motion (equities)

$$
dS_t = \mu S_t\, dt + \sigma S_t\, dW_t
\qquad
\mathbb{E}[S_T] = S_0 e^{\mu T},
\qquad
\text{median}(S_T) = S_0 e^{(\mu - \sigma^2/2) T}
$$

Example: $S_0 = 100$, $\mu = 10\%$, $\sigma = 20\%$, $T = 1$: expectation $\approx 110.52$, median $\approx 108.33$.
The mean is **above** the median: the log-normal distribution is skewed (a few very large gains).

### Ornstein-Uhlenbeck and Vasicek (mean reversion)

$$
dr_t = a\,(b - r_t)\, dt + \sigma\, dW_t
$$

- $b$: long-term level; $a$: **speed** of reversion; **half-life** of a deviation $= \ln 2 / a$.
- Stationary distribution: $\mathcal N\big(b,\ \sigma^2 / (2a)\big)$.
- Example: $a = 0.5$ → half-life $\approx 1.39$ years.
- Weakness of the Vasicek model for rates: they can become **negative** (which did in fact happen).

The same process models a **spread** between two cointegrated assets (pair trading).

### CIR (Cox-Ingersoll-Ross)

$$
dr_t = a\,(b - r_t)\, dt + \sigma \sqrt{r_t}\, dW_t
$$

Volatility shrinks as $r$ approaches zero: rates stay **positive** if $2ab \ge \sigma^2$ (the Feller condition).

### Heston (stochastic volatility)

$$
dS_t = \mu S_t\, dt + \sqrt{v_t}\, S_t\, dW_t^S, \qquad dv_t = \kappa(\theta - v_t)\, dt + \xi \sqrt{v_t}\, dW_t^v,
\qquad d\langle W^S, W^v \rangle_t = \rho\, dt
$$

A correlation $\rho < 0$ (vol rises when the stock falls) produces the equity **skew**. The model has a semi-closed
formula via the Fourier transform.

### Jumps (Merton)

Adding Poisson jumps to the Brownian motion creates fat tails and a pronounced **short-dated** smile, which diffusion
alone cannot produce.

### Change of measure (Girsanov) and valuation

**Girsanov's** theorem lets you change a Brownian motion's drift by changing the probability. Under the **risk-neutral**
probability $\mathbb{Q}$:

$$
dS_t = r S_t\, dt + \sigma S_t\, dW_t^{\mathbb{Q}}
\qquad
V_0 = e^{-rT}\, \mathbb{E}^{\mathbb{Q}}\big[\text{payoff}(S_T)\big]
$$

The **Feynman-Kac theorem** makes the link: this expectation solves the Black-Scholes PDE. Two ways of computing the
same price: solve the PDE (finite differences) or compute the expectation (Monte Carlo).
""",
            "points_cles": [
                "GBM: E[S_T] = S₀e^(μT), median S₀e^((μ − σ²/2)T).",
                "Ornstein-Uhlenbeck: half-life ln 2 / a; stationary distribution N(b, σ²/(2a)).",
                "CIR: positive rates if 2ab ≥ σ²; Heston: stochastic vol, ρ < 0 → skew.",
                "Girsanov: under Q, the drift becomes r; Feynman-Kac links expectation and PDE.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "qt-c5",
            "titre": "5. Monte Carlo and numerical schemes",
            "widget": "monte_carlo",
            "contenu": r"""
### The principle

$$
V_0 \approx e^{-rT}\, \frac{1}{N} \sum_{i=1}^{N} \text{payoff}\big(S_T^{(i)}\big)
$$

Simulate $N$ scenarios under $\mathbb{Q}$, compute each payoff, average and discount.

### Simulating paths

- **Exact scheme** for geometric Brownian motion:
  $S_{t+\Delta t} = S_t \exp\big((r - \tfrac12\sigma^2)\Delta t + \sigma\sqrt{\Delta t}\, Z\big)$, $Z \sim \mathcal N(0,1)$.
- **Euler-Maruyama** for a general diffusion: $X_{t+\Delta t} = X_t + \mu(X_t)\,\Delta t + \sigma(X_t)\sqrt{\Delta t}\, Z$.
  Simple, but with a discretisation bias that shrinks with $\Delta t$.
- **Normals**: generated with the Box-Muller method or by inverting the distribution function.
- **Several correlated assets**: Cholesky decomposition (chapter 1).

### Accuracy

The standard error is $\hat\sigma_{payoff} / \sqrt N$; 95% confidence interval: $\hat V \pm 1.96\, \hat\sigma / \sqrt N$.
To **halve the error**, you need **four times** as many simulations. Example: payoff standard deviation $20$,
$N = 10{,}000$: standard error $0.2$.

### Variance reduction

| Technique | Principle |
|---|---|
| **Antithetic variables** | Use $Z$ and $-Z$: errors partly cancel out |
| **Control variate** | Correct with a similar product whose price is known: $\hat V + c\,(\text{exact price} - \hat V_{control})$ |
| **Importance sampling** | Simulate the useful scenarios more often (deep out-of-the-money options) |
| **Quasi-Monte Carlo** | Low-discrepancy sequences (Sobol) instead of random numbers |

### Greeks by Monte Carlo

**Finite differences**: $\Delta \approx \big(V(S_0 + h) - V(S_0 - h)\big) / 2h$, with the **same random numbers** for both
prices (otherwise noise dominates). More advanced methods: pathwise, likelihood ratio, automatic differentiation (AAD),
widely used in banks for xVA.

### When to use it?

Path-dependent and multi-asset options, complex models (stochastic volatility, jumps), risk calculations (VaR, xVA).
For American options: Longstaff-Schwartz regression.
""",
            "points_cles": [
                "V₀ ≈ e^(−rT) × the average of simulated payoffs under Q.",
                "Standard error σ/√N: 4 times more simulations to halve the error.",
                "Antithetics, control variate, importance sampling, quasi-MC.",
                "Greeks: finite differences with the same random numbers.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "qt-c6",
            "titre": "6. Time series: stationarity, AR, cointegration",
            "contenu": r"""
### Stationarity

A series is (weakly) **stationary** if its mean, variance and autocovariances do not depend on time. **Returns** are
roughly stationary; **prices** are not (random walk, unit root). Regressing two non-stationary series on each other
gives **spurious correlations**.

### The AR(1) process

$$
x_t = c + \phi\, x_{t-1} + \varepsilon_t, \qquad \varepsilon_t \sim \text{white noise}(0, \sigma^2)
$$

- stationary if $|\phi| < 1$; mean $c / (1 - \phi)$; variance $\sigma^2 / (1 - \phi^2)$;
- lag-$k$ autocorrelation: $\phi^k$;
- half-life of a shock: $\ln 0.5 / \ln \phi$;
- $\phi = 1$: a **random walk** (unit root), non-stationary.

Example: $\phi = 0.8$, $\sigma = 1$: variance $= 1 / 0.36 \approx 2.78$; half-life $\approx 3.1$ periods.

**MA** models (a moving average of past shocks) and **ARMA** models combine both; orders are chosen using
autocorrelations (ACF, PACF) and information criteria (AIC, BIC).

### Testing for a unit root

The **augmented Dickey-Fuller** (ADF) test regresses $\Delta x_t$ on $x_{t-1}$: the null hypothesis is "unit root"
(non-stationary). Rejecting it means concluding the series is stationary.

### Cointegration and pair trading

Two non-stationary prices are **cointegrated** if a combination $x_t - \beta y_t$ is **stationary**: they can drift, but
their spread reverts to its mean. Engle-Granger method: regress $x$ on $y$, then test the residuals for stationarity (ADF).

**Pair trading**: when the spread moves away from its mean (e.g. beyond 2 standard deviations), sell the expensive asset
and buy the cheap one, betting on mean reversion (its speed measured by the half-life of an Ornstein-Uhlenbeck process
fitted to the spread). Risk: the relationship breaks down (regime change).

### Stylised facts of returns

1. Almost no autocorrelation in **returns** (markets roughly efficient).
2. Strong autocorrelation in **squared** or absolute returns: volatility is **persistent** (clustering).
3. **Fat tails** (kurtosis > 3) and negative skewness in equities.
4. **Leverage effect**: volatility rises more after a fall than after a rise.

These facts motivate GARCH models (next chapter).
""",
            "points_cles": [
                "Prices non-stationary (unit root), returns ≈ stationary.",
                "AR(1): variance σ²/(1 − φ²), autocorrelation φᵏ, half-life ln 0.5 / ln φ.",
                "ADF test: H₀ = unit root; cointegration = a stationary combination.",
                "Stylised facts: little autocorrelation in returns, persistent volatility, fat tails, leverage effect.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "qt-c7",
            "titre": "7. Modelling volatility: ARCH, GARCH and extensions",
            "widget": "garch",
            "contenu": r"""
### The GARCH(1,1) model

The return is written $r_t = \sigma_t\, z_t$ with $z_t \sim \mathcal N(0, 1)$, and the conditional variance evolves as:

$$
\sigma_t^2 = \omega + \alpha\, r_{t-1}^2 + \beta\, \sigma_{t-1}^2, \qquad \omega > 0,\ \alpha, \beta \ge 0,\ \alpha + \beta < 1
$$

- $\alpha$: **reaction** to recent shocks; $\beta$: **persistence** of past volatility;
- $\alpha + \beta$: total persistence, often between $0.95$ and $0.99$ on daily data;
- **long-run** variance: $\bar\sigma^2 = \omega / (1 - \alpha - \beta)$.

Example: $\omega = 0.000002$, $\alpha = 0.10$, $\beta = 0.85$: $\bar\sigma^2 = 0.000002 / 0.05 = 0.00004$, i.e. a daily
volatility of $0.63\%$ and an annual one of about $10\%$.

**ARCH** (Engle, 1982) only keeps the $r_{t-1}^2$ term; **GARCH** (Bollerslev, 1986) adds $\beta\sigma_{t-1}^2$, which
summarises the whole past with few parameters.

### Forecasting volatility

$$
\mathbb{E}_t\big[\sigma_{t+h}^2\big] = \bar\sigma^2 + (\alpha + \beta)^{h}\,\big(\sigma_t^2 - \bar\sigma^2\big)
$$

The forecast **reverts to the long-run variance** at speed $\alpha + \beta$; half-life $= \ln 0.5 / \ln(\alpha + \beta)$
($\approx 13.5$ days for $0.95$). Consequence: in times of stress, the long-horizon forecast volatility is lower than
current volatility (an **inverted** term structure), just as in the options market.

### Estimating the parameters: maximum likelihood

With Gaussian shocks, maximise:

$$
\ln L = -\frac12 \sum_t \left( \ln(2\pi) + \ln \sigma_t^2 + \frac{r_t^2}{\sigma_t^2} \right)
$$

computing $\sigma_t^2$ recursively. Then check that the standardised returns $r_t / \sigma_t$ no longer show squared
autocorrelation. With **fat tails**, replace the normal with a Student's t distribution.

### Extensions

| Model | What it adds |
|---|---|
| **EWMA** (RiskMetrics) | $\omega = 0$, $\alpha + \beta = 1$ ($\lambda = 0.94$): no mean reversion ("IGARCH") |
| **GJR-GARCH** | An extra term for **negative** shocks: the leverage effect |
| **EGARCH** | Models $\ln \sigma_t^2$: no sign constraint, asymmetric effect |
| **Multivariate GARCH** (DCC) | Dynamic correlations between assets |
| **Realised volatility** (HAR) | Uses intraday data; a model on daily, weekly and monthly averages |

### Uses

Conditional VaR and Expected Shortfall, volatility forecasts for pricing and volatility trading, position sizing
(*volatility targeting*), stress tests.
""",
            "points_cles": [
                "GARCH(1,1): σ²ₜ = ω + αr²ₜ₋₁ + βσ²ₜ₋₁, with α + β < 1.",
                "Long-run variance ω/(1 − α − β).",
                "Forecast: σ̄² + (α + β)ʰ(σ²ₜ − σ̄²); half-life ln 0.5 / ln(α + β).",
                "Maximum likelihood estimation; GJR/EGARCH for the leverage effect.",
            ],
        },
    ],
    "quiz": [
        {"id": "qt-q01", "type": "nombre", "question": r"$W$ standard Brownian motion. Standard deviation of $W_4$?",
         "reponse": 2, "tolerance": 0.001, "explication": r"$\mathrm{Var}(W_4) = 4$, standard deviation $= 2$."},
        {"id": "qt-q02", "type": "nombre", "question": r"$\mathrm{Cov}(W_2, W_5)$?",
         "reponse": 2, "tolerance": 0.001, "explication": r"$\mathrm{Cov}(W_s, W_t) = \min(s, t) = 2$."},
        {"id": "qt-q03", "type": "nombre", "question": r"$\mathbb{E}[W_2^4]$?",
         "reponse": 12, "tolerance": 0.001, "explication": r"$\mathbb{E}[W_t^4] = 3t^2 = 12$."},
        {"id": "qt-q04", "type": "nombre", "question": r"Variance of $W_1 + W_2$?",
         "reponse": 5, "tolerance": 0.001,
         "explication": r"$W_1 + W_2 = 2W_1 + (W_2 - W_1)$: variance $4 + 1 = 5$."},
        {"id": "qt-q05", "type": "nombre",
         "question": r"Probability (in %, 1 decimal) that $\max_{t \le 1} W_t$ exceeds $1$? ($N(1) \approx 0.8413$)",
         "reponse": 31.7, "tolerance": 0.1,
         "explication": r"Reflection principle: $2(1 - 0.8413) \approx 31.7\%$."},
        {"id": "qt-q06", "type": "qcm", "question": r"What is $\int_0^T W_t\, dW_t$?",
         "choix": [r"$W_T^2 / 2$", r"$(W_T^2 - T)/2$", r"$T/2$", r"$0$"], "reponse": 1,
         "explication": r"By Itô, $d(W^2) = 2W\,dW + dt$, so $\int W\,dW = (W_T^2 - T)/2$."},
        {"id": "qt-q07", "type": "qcm", "question": "In Itô calculus, what is (dW)² equal to?",
         "choix": ["0", "dt", "dW", "1"], "reponse": 1,
         "explication": "It is the quadratic variation of Brownian motion; dt·dW and (dt)² are 0."},
        {"id": "qt-q08", "type": "nombre",
         "question": r"GBM with $\mu = 8\%$ and $\sigma = 20\%$. Drift of $\ln S_t$, in %?",
         "reponse": 6, "tolerance": 0.001, "explication": r"$\mu - \sigma^2/2 = 8 - 2 = 6\%$."},
        {"id": "qt-q09", "type": "nombre",
         "question": r"GBM: $S_0 = 100$, $\mu = 10\%$, $\sigma = 20\%$, $T = 1$. Expectation of $S_T$ (2 decimals)?",
         "reponse": 110.52, "tolerance": 0.02, "explication": r"$100\, e^{0.1} \approx 110.52$."},
        {"id": "qt-q10", "type": "nombre", "question": r"Same GBM. Median of $S_T$ (2 decimals)?",
         "reponse": 108.33, "tolerance": 0.02, "explication": r"$100\, e^{0.1 - 0.02} = 100\, e^{0.08} \approx 108.33$."},
        {"id": "qt-q11", "type": "nombre",
         "question": r"Ornstein-Uhlenbeck with reversion speed $a = 0.5$ per year. Half-life in years (2 decimals)?",
         "reponse": 1.39, "tolerance": 0.01, "explication": r"$\ln 2 / 0.5 \approx 1.39$ years."},
        {"id": "qt-q12", "type": "qcm", "question": "What is the main weakness of the Vasicek model for rates?",
         "choix": ["It has no mean reversion", "Rates can become negative",
                   "It has no closed-form formula", "Volatility is zero"], "reponse": 1,
         "explication": "Gaussian noise allows negative rates; the CIR model (square root of r) avoids them."},
        {"id": "qt-q13", "type": "qcm", "question": "Under the risk-neutral probability, what is the drift of a non-dividend-paying stock?",
         "choix": ["Its expected return μ", "The risk-free rate r", "Zero", "The volatility σ"], "reponse": 1,
         "explication": "By Girsanov, the drift μ is replaced by r: discounted prices become martingales."},
        {"id": "qt-q14", "type": "nombre",
         "question": r"Monte Carlo: payoff standard deviation $20$, $N = 10{,}000$ simulations. Standard error?",
         "reponse": 0.2, "tolerance": 0.001, "explication": r"$20 / \sqrt{10{,}000} = 0.2$."},
        {"id": "qt-q15", "type": "nombre",
         "question": "By how much must you multiply the number of simulations to halve the Monte Carlo error?",
         "reponse": 4, "tolerance": 0.001, "explication": r"Error in $1/\sqrt N$: $\sqrt 4 = 2$."},
        {"id": "qt-q16", "type": "nombre",
         "question": r"To correlate $X_2$ with $Z_1$ at $\rho = 0.6$: $X_2 = 0.6\,Z_1 + c\,Z_2$. What is $c$?",
         "reponse": 0.8, "tolerance": 0.001, "explication": r"$c = \sqrt{1 - 0.36} = 0.8$."},
        {"id": "qt-q17", "type": "nombre",
         "question": r"AR(1) with $\phi = 0.8$ and noise variance $1$. Stationary variance (2 decimals)?",
         "reponse": 2.78, "tolerance": 0.01, "explication": r"$1 / (1 - 0.64) \approx 2.78$."},
        {"id": "qt-q18", "type": "qcm", "question": "In the augmented Dickey-Fuller test, the null hypothesis is…",
         "choix": ["the series is stationary", "the series has a unit root (non-stationary)",
                   "the residuals are normal", "there is no autocorrelation"], "reponse": 1,
         "explication": "Rejecting H₀ means concluding the series is stationary."},
        {"id": "qt-q19", "type": "qcm", "question": "Two prices are cointegrated if…",
         "choix": ["their correlation exceeds 0.9", "a linear combination of the two is stationary",
                   "their returns are equal", "they have the same volatility"], "reponse": 1,
         "explication": "Their spread reverts to its mean: this is the basis of pair trading."},
        {"id": "qt-q20", "type": "nombre",
         "question": r"GARCH(1,1): $\omega = 0.000002$, $\alpha = 0.10$, $\beta = 0.85$. Long-run daily volatility in % (2 decimals)?",
         "reponse": 0.63, "tolerance": 0.01,
         "explication": r"$\bar\sigma^2 = 0.000002 / 0.05 = 0.00004$, $\bar\sigma \approx 0.63\%$."},
        {"id": "qt-q21", "type": "nombre",
         "question": r"GARCH with $\alpha + \beta = 0.95$. Half-life of a volatility shock, in days (1 decimal)?",
         "reponse": 13.5, "tolerance": 0.1, "explication": r"$\ln 0.5 / \ln 0.95 \approx 13.5$ days."},
        {"id": "qt-q22", "type": "nombre",
         "question": r"GARCH: $\bar\sigma^2 = 0.0001$, $\sigma_t^2 = 0.0004$, $\alpha + \beta = 0.9$. Forecast variance in 2 days (in $10^{-4}$, 2 decimals)?",
         "reponse": 3.43, "tolerance": 0.01,
         "explication": r"$0.0001 + 0.9^2 \times 0.0003 = 0.000343$."},
        {"id": "qt-q23", "type": "qcm", "question": "Which stylised fact justifies GARCH models?",
         "choix": ["Returns are highly autocorrelated", "Squared returns are autocorrelated (volatility clustering)",
                   "Prices are stationary", "Volatility is constant"], "reponse": 1,
         "explication": "Turbulent days follow each other: the conditional variance depends on the past."},
        {"id": "qt-q24", "type": "qcm", "question": "RiskMetrics EWMA is a special GARCH(1,1) with…",
         "choix": ["ω > 0 and α + β < 1", "ω = 0 and α + β = 1", "β = 0", "α = 0"], "reponse": 1,
         "explication": "No long-run variance: volatility does not revert to a mean."},
    ],
    "flashcards": [
        {"id": "qt-f01", "recto": "Definition of Brownian motion", "verso": "W₀ = 0, continuous paths, independent Gaussian increments N(0, t − s)."},
        {"id": "qt-f02", "recto": "Brownian covariance", "verso": r"$\mathrm{Cov}(W_s, W_t) = \min(s, t)$"},
        {"id": "qt-f03", "recto": "Reflection principle", "verso": r"$P(\max_{t\le T} W_t \ge a) = 2P(W_T \ge a)$"},
        {"id": "qt-f04", "recto": "Expectation of a log-normal", "verso": r"$\mathbb{E}[e^X] = e^{m + s^2/2}$ if $X \sim \mathcal N(m, s^2)$"},
        {"id": "qt-f05", "recto": "Itô's lemma", "verso": r"$df = (\partial_t f + \mu\partial_x f + \tfrac12\sigma^2\partial_{xx}f)dt + \sigma\partial_x f\,dW$"},
        {"id": "qt-f06", "recto": "Itô isometry", "verso": r"$\mathbb{E}[(\int H\,dW)^2] = \mathbb{E}[\int H^2\,dt]$"},
        {"id": "qt-f07", "recto": r"$\int_0^T W\,dW$", "verso": r"$(W_T^2 - T)/2$"},
        {"id": "qt-f08", "recto": "Solution of the GBM", "verso": r"$S_T = S_0\exp((\mu - \sigma^2/2)T + \sigma W_T)$"},
        {"id": "qt-f09", "recto": "Ornstein-Uhlenbeck / Vasicek", "verso": r"$dr = a(b - r)dt + \sigma dW$; half-life $\ln 2/a$; stationary distribution $\mathcal N(b, \sigma^2/2a)$"},
        {"id": "qt-f10", "recto": "Feller condition (CIR)", "verso": r"$2ab \ge \sigma^2$: the rate stays strictly positive."},
        {"id": "qt-f11", "recto": "Girsanov", "verso": "Changing the probability changes the drift: under Q, a stock earns r on average."},
        {"id": "qt-f12", "recto": "Monte Carlo error", "verso": r"$\hat\sigma/\sqrt N$; 95% CI: $\pm 1.96\,\hat\sigma/\sqrt N$."},
        {"id": "qt-f13", "recto": "AR(1)", "verso": r"$x_t = c + \phi x_{t-1} + \varepsilon_t$; variance $\sigma^2/(1-\phi^2)$; autocorrelation $\phi^k$."},
        {"id": "qt-f14", "recto": "Cointegration", "verso": "Two non-stationary series with a stationary linear combination."},
        {"id": "qt-f15", "recto": "GARCH(1,1)", "verso": r"$\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta\sigma_{t-1}^2$; long run $\omega/(1-\alpha-\beta)$."},
        {"id": "qt-f16", "recto": "GARCH forecast", "verso": r"$\mathbb{E}_t[\sigma_{t+h}^2] = \bar\sigma^2 + (\alpha+\beta)^h(\sigma_t^2 - \bar\sigma^2)$"},
    ],
}
