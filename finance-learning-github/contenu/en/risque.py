"""Module: Market risk."""

MODULE = {
    "id": "risque",
    "titre": "Market risk",
    "icone": "📉",
    "statut": "complet",
    "resume": "Volatility (historical, EWMA, GARCH), VaR, Expected Shortfall, diversification, "
              "backtesting and stress tests.",
    "chapitres": [
        {
            "id": "risk-c1",
            "titre": "1. Measuring volatility",
            "contenu": r"""
We work with **returns** rather than prices. The log return on day $t$ is $r_t = \ln(P_t / P_{t-1})$; for
small moves it is very close to the simple return $P_t / P_{t-1} - 1$.

**Historical volatility**: the standard deviation of returns over a window (e.g. 60 days). It is
**annualised** with the square root of the number of trading days (about 252), because variances add up
when returns are independent:

$$
\sigma_{ann} = \sigma_{day} \times \sqrt{252}
$$

Order of magnitude: $1\%$ a day corresponds to about $16\%$ a year.

**Volatility is not constant**: turbulent days come in clusters (*volatility clustering*). Two classic
models take this into account.

**EWMA** (exponentially weighted moving average, popularised by RiskMetrics with $\lambda = 0.94$ on daily
data): recent observations weigh more.

$$
\sigma_t^2 = \lambda\, \sigma_{t-1}^2 + (1 - \lambda)\, r_{t-1}^2
$$

**GARCH(1,1)**: adds a long-term variance towards which volatility reverts.

$$
\sigma_t^2 = \omega + \alpha\, r_{t-1}^2 + \beta\, \sigma_{t-1}^2
\qquad
\sigma^2_{LT} = \frac{\omega}{1 - \alpha - \beta} \quad (\alpha + \beta < 1)
$$

$\alpha$ measures the reaction to shocks, $\beta$ the persistence. EWMA is a special GARCH with
$\omega = 0$ and $\alpha + \beta = 1$: it has no mean reversion.
""",
            "points_cles": [
                "Annual σ = daily σ × √252.",
                "EWMA: σ²ₜ = λσ²ₜ₋₁ + (1 − λ)r²ₜ₋₁.",
                "GARCH: reversion towards the long-term variance ω/(1 − α − β).",
            ],
        },
        {
            "id": "risk-c2",
            "titre": "2. Value at Risk (VaR)",
            "widget": "var",
            "contenu": r"""
**VaR** at confidence level $\alpha$ (e.g. $99\%$) over a horizon $h$ is the loss that will **only be
exceeded with probability** $1 - \alpha$ over that horizon. With $L$ the loss:

$$
P(L > VaR_\alpha) = 1 - \alpha
$$

Example: "1-day 99% VaR of €1m" means you expect to lose more than €1m roughly one day in a hundred.

**Three calculation methods**

1. **Parametric (variance-covariance)**: assume Gaussian returns with zero mean. For a position of value
   $V$ and volatility $\sigma$ over the horizon:
   $$
   VaR_\alpha = z_\alpha\, \sigma\, V
   \qquad z_{95\%} \approx 1.645, \quad z_{99\%} \approx 2.326
   $$
2. **Historical**: replay the returns of the last $N$ days on the current portfolio, sort the resulting
   P&Ls and read off the quantile (with 500 scenarios, the 99% VaR is around the 5th worst loss). No
   distributional assumption, but you assume the recent past is representative.
3. **Monte Carlo**: simulate a large number of scenarios with a model and **fully revalue** the portfolio.
   Essential when it contains options (non-linear losses).

**Horizon.** If returns are independent, $VaR_{h\ days} \approx VaR_{1\ day} \times \sqrt{h}$. This is an
approximation: it ignores autocorrelation and the fact that you can reduce the position along the way.

**Portfolio.** With an exposure vector $w$ and a covariance matrix $\Sigma$, the P&L variance is
$w^\top \Sigma\, w$. For two assets:

$$
\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2\, w_1 w_2\, \rho\, \sigma_1 \sigma_2
$$

As long as $\rho < 1$, the portfolio's parametric VaR is **lower** than the sum of the VaRs: this is the
diversification effect.
""",
            "points_cles": [
                "VaR = a quantile of the loss distribution.",
                "Parametric: VaR = z · σ · V (z₉₉ ≈ 2.33).",
                "Square-root-of-time rule: VaR(h) ≈ VaR(1 d) · √h.",
            ],
        },
        {
            "id": "risk-c3",
            "titre": "3. Expected Shortfall and the limits of VaR",
            "contenu": r"""
VaR answers "what loss in a bad but common case?", but **not** "how much do we lose when things go really
badly?". Two portfolios can have the same VaR and very different extreme losses (e.g. a seller of deep
out-of-the-money puts).

**Expected Shortfall** (or CVaR): the average loss **beyond** the VaR.

$$
ES_\alpha = \mathbb{E}\left[\, L \mid L \ge VaR_\alpha \,\right]
$$

For a normal distribution with zero mean and standard deviation $\sigma$ (with $n$ the normal density):

$$
ES_\alpha = \sigma\, \frac{n(z_\alpha)}{1 - \alpha}
$$

Numerically, ES at $97.5\%$ ($\approx 2.34\,\sigma$) is close to VaR at $99\%$ ($\approx 2.33\,\sigma$) in
the Gaussian case. This is the level used by current bank regulation for the trading book (FRTB), which
replaced VaR with ES.

**Coherent risk measure.** A good measure should be **sub-additive**: a portfolio's risk should not exceed
the sum of the risks of its parts (otherwise diversification would be penalised). ES always is; VaR is not
in every case (classic example: two independent bonds each with a default probability slightly below
$1 - \alpha$).

**Fat tails.** Real returns have more extreme events than the normal distribution (high kurtosis): a
Gaussian VaR often underestimates crash risk. Hence historical VaR, Student-t distributions and above all
stress tests.
""",
            "points_cles": [
                "ES = average loss beyond the VaR.",
                "ES is sub-additive, VaR not always.",
                "Normal: 97.5% ES ≈ 99% VaR.",
            ],
        },
        {
            "id": "risk-c4",
            "titre": "4. Backtesting, stress tests and option risk",
            "contenu": r"""
**Backtesting.** Every day, the VaR announced the day before is compared with the realised P&L. A breach is
an **exception**. With a 99% VaR over 250 days, you expect $250 \times 1\% = 2.5$ exceptions on average.
The Basel framework classifies the model by the number of exceptions over a year: **green** from 0 to 4,
**amber** from 5 to 9, **red** from 10. Too many exceptions means a model that underestimates risk; too
few, an overly conservative model. Exceptions should not come in clusters either.

**Stress tests.** Extreme but plausible scenarios are applied to the portfolio:
- **historical**: replay a past crisis (equity crash, rates shock, liquidity crisis);
- **hypothetical**: build a consistent scenario (e.g. equities $-30\%$, credit spreads $+200$ bp, implied
  volatility doubling).
They complement VaR, which says nothing about very rare events.

**Risk of an options portfolio.** The relationship between P&L and spot is no longer linear. For a small
move, the **delta-gamma** approximation gives:

$$
\Delta V \approx \Delta \cdot \Delta S + \tfrac{1}{2}\, \Gamma\, (\Delta S)^2 + \mathcal{V}\, \Delta\sigma
$$

A **short gamma** portfolio (option seller) loses in both directions on a large move: a purely "delta"
VaR badly underestimates it. You then use *full revaluation* and spot × volatility scenario grids.

**Risk limits.** Desks have limits on delta, vega, DV01, VaR and stress, monitored daily by **market risk**
(middle office), independent of the front office.
""",
            "points_cles": [
                "99% VaR over 250 d: ≈ 2.5 exceptions expected.",
                "Basel zones: green 0-4, amber 5-9, red ≥ 10.",
                "Options: delta-gamma approximation or full revaluation.",
            ],
        },
        {
            "id": "risk-c5",
            "titre": "5. Counterparty risk and liquidity risk",
            "contenu": r"""
### Counterparty risk

On an OTC derivative, if the counterparty defaults while the contract has a **positive** value for us, we
lose that value (minus the recovery). Key concepts:

- **Exposure**: $\max(V, 0)$, the contract's positive value for us;
- **EE** (*expected exposure*): the average future exposure, date by date;
- **PFE** (*potential future exposure*): a high quantile of future exposure (e.g. 95%);
- **Collateral**: guarantees exchanged under an agreement (CSA). **Variation margin** offsets the market
  value every day; **initial margin** covers the risk of moves during the time needed to replace the
  contract after a default.

**CVA** (*credit valuation adjustment*): the price of the counterparty's default risk, deducted from the
derivative's value. Approximation:

$$
CVA \approx LGD \times \sum_i EE(t_i)\; PD(t_{i-1}, t_i)\; DF(t_i)
$$

Simplified example: average exposure €$2$m over 5 years, $LGD = 60\%$, default probability $1\%$ a year,
ignoring discounting: $CVA \approx 0.6 \times 2 \times 5\% = €60{,}000$.

**Wrong-way risk**: exposure rises precisely when the counterparty becomes weaker (e.g. buying CDS
protection on a bank from another bank closely linked to it).

### Liquidity risk

Two forms:
- **market liquidity**: being unable to sell without pushing the price down sharply;
- **funding liquidity**: being unable to fund your positions or your margin calls.

Approximate liquidation cost: half the bid-ask spread times the size. For €$10$m with a $0.4\%$ spread:
$0.2\% \times$ €$10$m $= €20{,}000$. In stress periods, spreads widen and this cost can multiply: hence
"liquidity-adjusted" VaR and concentration limits.

The two risks feed each other: a loss triggers margin calls, which force selling, which pushes prices down
and triggers new margin calls (a liquidity spiral).
""",
            "points_cles": [
                "Exposure = max(V, 0); collateral: variation margin + initial margin.",
                "CVA ≈ LGD × Σ EE × PD × DF.",
                "Wrong-way risk: exposure ↑ as the counterparty weakens.",
                "Liquidation cost ≈ ½ spread × size, much more under stress.",
            ],
        },
        {
            "id": "risk-c6",
            "titre": "6. Market crises and their lessons",
            "contenu": r"""
Knowing a few crises helps you answer questions such as "What risks does a VaR model miss?" or "What do you
take away from…?". For each: what happened and the lesson.

| Crisis | What happened | Lesson for risk |
|---|---|---|
| **October 1987 crash** | The Dow Jones lost about 22.6% on 19 October, in a single session | Extreme returns are far more frequent than in a normal distribution; portfolio insurance strategies selling into the fall amplify the move. After 1987, the equity option skew became permanent |
| **LTCM (1998)** | A highly leveraged fund with convergence positions (spread arbitrage) lost massively after the Russian default; rescue organised by the New York Fed | Leverage + correlations rising in a crisis + illiquidity: "riskless" positions become deadly |
| **Financial crisis (2007-2008)** | Losses on securitised mortgages, liquidity crisis, Lehman Brothers' bankruptcy on 15 September 2008 | Counterparty risk, model risk (underestimated default correlations), funding liquidity |
| **Flash crash (6 May 2010)** | US indices plunged then rebounded within minutes | Risk from automated trading and the sudden evaporation of liquidity |
| **Swiss franc (15 January 2015)** | The SNB abandoned the 1.20 floor against the euro: the franc rose more than 15% within minutes | **Gap risk**: stop orders are not executed at the expected level; some brokers went bust |
| **Covid (March 2020)** | Very fast fall in equities, the VIX closed at a record 82.69 on 16 March; strains even in US Treasuries | Safe-haven assets can become illiquid; central banks intervene massively |
| **UK gilts (September 2022)** | After a budget announcement, long UK yields soared; pension funds using leveraged LDI strategies faced margin calls; the Bank of England intervened | Liquidity spiral: collateral, margin calls, forced selling |
| **Silicon Valley Bank (March 2023)** | Unrealised losses on a large bond portfolio after rates rose, then a massive deposit run | Interest rate risk (duration) combined with funding liquidity risk |

### Takeaways

1. **Tails are fat**: "5-standard-deviation" events happen far more often than expected.
2. **Correlations rise in a crisis**: diversification disappears when you need it.
3. **Liquidity disappears** at the worst moment: execution prices, margin calls, funding.
4. **Leverage turns a loss into a bankruptcy.**
5. Hence the importance of **stress tests**, concentration limits and Expected Shortfall alongside VaR.
""",
            "points_cles": [
                "Fat tails, rising correlations, disappearing liquidity.",
                "Gap risk: a price can jump without trading at the levels in between.",
                "Leverage + illiquidity = a forced-selling spiral.",
            ],
        },
        {
            "id": "risk-c7",
            "titre": "7. Measuring performance and steering a portfolio",
            "contenu": r"""
### Ratios

| Measure | Formula | How to read it |
|---|---|---|
| **Sharpe** | $\dfrac{R_p - r_f}{\sigma_p}$ | Excess return per unit of total risk |
| **Sortino** | $\dfrac{R_p - r_f}{\sigma_{down}}$ | Like Sharpe, but only penalises the volatility of negative returns |
| **Tracking error** | $\sigma(R_p - R_b)$ | How differently the portfolio behaves from benchmark $b$ |
| **Information ratio** | $\dfrac{R_p - R_b}{\sigma(R_p - R_b)}$ | Outperformance per unit of relative risk; measures an active manager's skill |
| **Jensen's alpha** | $R_p - \big[r_f + \beta (R_m - r_f)\big]$ | Return not explained by market exposure |

Example: portfolio $9\%$, index $7\%$, tracking error $4\%$: information ratio $= 2/4 = 0.5$.

### Maximum drawdown

The largest fall from a peak to the trough that follows. Example: a portfolio goes from $100$ to $130$,
falls back to $91$, then recovers to $120$. Maximum drawdown $= 91/130 - 1 = -30\%$. Remember the
asymmetry: after $-30\%$, you need $+42.9\%$ to get back to the peak.

### Hedging beta with futures

To neutralise the market exposure of an equity portfolio with value $V$ and beta $\beta$, sell index futures:

$$
N_{contracts} = \frac{\beta \times V}{\text{index level} \times \text{multiplier}}
$$

Example: $V = €10$m, $\beta = 1.2$, index at $4{,}000$ points, multiplier €$10$ per point (one contract is
worth €$40{,}000$): $1.2 \times 10{,}000{,}000 / 40{,}000 = 300$ contracts to sell. The **specific** risk
remains (the alpha you are after).

### Risk contribution

In a portfolio, the risk of a position depends not only on its volatility but on its correlation with the
rest. An asset's **contribution** to total risk is $w_i \dfrac{(\Sigma w)_i}{\sigma_p}$; the contributions
add up to $\sigma_p$. *Risk parity* approaches try to equalise these contributions rather than the amounts
invested.
""",
            "points_cles": [
                "Sortino: only penalises downside volatility.",
                "Information ratio = outperformance / tracking error.",
                "After −30%, you need +42.9% to get back.",
                "Beta hedge: N = β·V / (index × multiplier).",
            ],
        },
    ],
    "quiz": [
        {"id": "risk-q01", "type": "nombre",
         "question": r"Daily volatility of $1\%$. Annualised volatility in % (252 days, 1 decimal)?",
         "reponse": 15.87, "tolerance": 0.15,
         "explication": r"$1\% \times \sqrt{252} \approx 1\% \times 15.87 = 15.9\%$."},
        {"id": "risk-q02", "type": "nombre",
         "question": r"Position of €$1$m, daily volatility $2\%$, zero-mean Gaussian returns. "
                     r"1-day 99% VaR, in euros?",
         "reponse": 46527, "tolerance": 150,
         "explication": r"$2.326 \times 0.02 \times 1{,}000{,}000 \approx €46{,}500$."},
        {"id": "risk-q03", "type": "nombre",
         "question": r"1-day VaR of €$50{,}000$. 10-day VaR using the square-root-of-time rule, in euros?",
         "reponse": 158114, "tolerance": 200,
         "explication": r"$50{,}000 \times \sqrt{10} \approx €158{,}100$."},
        {"id": "risk-q04", "type": "nombre",
         "question": "99% VaR backtested over 250 days: how many exceptions do you expect on average?",
         "reponse": 2.5, "tolerance": 0.001,
         "explication": r"$250 \times 1\% = 2.5$."},
        {"id": "risk-q05", "type": "qcm",
         "question": "A 99% VaR model has 7 exceptions in a year. Which Basel zone is it in?",
         "choix": ["Green", "Amber", "Red", "None, that is the expected number"],
         "reponse": 1,
         "explication": "Amber from 5 to 9 exceptions: the model is suspect and the bank is penalised."},
        {"id": "risk-q06", "type": "qcm",
         "question": "What does Expected Shortfall measure that VaR does not?",
         "choix": ["The probability of a loss", "The average loss beyond the VaR",
                   "Implied volatility", "The maximum gain"],
         "reponse": 1,
         "explication": "ES looks at the tail of the distribution, whereas VaR only gives its threshold."},
        {"id": "risk-q07", "type": "qcm",
         "question": "Which of these measures is always sub-additive?",
         "choix": ["Historical VaR", "Parametric VaR", "Expected Shortfall", "None"],
         "reponse": 2,
         "explication": "ES is a coherent risk measure; VaR may fail to reward diversification."},
        {"id": "risk-q08", "type": "nombre",
         "question": r"Two assets with $20\%$ volatility each, weighted 50/50, zero correlation. "
                     r"Portfolio volatility in % (2 decimals)?",
         "reponse": 14.14, "tolerance": 0.05,
         "explication": r"$\sigma_p^2 = 2 \times 0.25 \times 0.04 = 0.02$, so $\sigma_p = \sqrt{0.02} \approx 14.14\%$."},
        {"id": "risk-q09", "type": "nombre",
         "question": r"EWMA with $\lambda = 0.94$: yesterday's volatility $1\%$, yesterday's return $2\%$. "
                     r"Today's volatility in % (2 decimals)?",
         "reponse": 1.09, "tolerance": 0.01,
         "explication": r"$\sigma^2 = 0.94 \times 0.0001 + 0.06 \times 0.0004 = 0.000118$, "
                        r"so $\sigma \approx 1.09\%$."},
        {"id": "risk-q10", "type": "nombre",
         "question": r"GARCH(1,1) with $\omega = 0.000002$, $\alpha = 0.08$, $\beta = 0.90$. "
                     r"Long-term daily volatility in %?",
         "reponse": 1, "tolerance": 0.01,
         "explication": r"$\sigma^2_{LT} = 0.000002 / (1 - 0.98) = 0.0001$, so $\sigma_{LT} = 1\%$."},
        {"id": "risk-q11", "type": "qcm",
         "question": "Why is a VaR computed with delta only dangerous for an option seller?",
         "choix": ["Because delta is always zero",
                   "Because they are short gamma: they lose more than expected on large moves, in both directions",
                   "Because VaR does not apply to derivatives",
                   "Because theta is positive"],
         "reponse": 1,
         "explication": r"The term $\tfrac12 \Gamma (\Delta S)^2$ is negative for a short gamma position and grows with the move."},
        {"id": "risk-q12", "type": "nombre",
         "question": r"Average exposure €$2$m for 5 years, LGD $60\%$, default probability $1\%$ a year, "
                     r"ignoring discounting. Approximate CVA in euros?",
         "reponse": 60000, "tolerance": 100,
         "explication": r"$0.6 \times 2{,}000{,}000 \times 5 \times 1\% = €60{,}000$."},
        {"id": "risk-q13", "type": "nombre",
         "question": r"Position of €$10$m, bid-ask spread of $0.4\%$. Approximate liquidation cost in euros?",
         "reponse": 20000, "tolerance": 1,
         "explication": r"Half the spread: $0.2\% \times$ €$10$m $= €20{,}000$."},
        {"id": "risk-q14", "type": "nombre",
         "question": r"Portfolio value: $100 \to 130 \to 91 \to 120$. Maximum drawdown in %?",
         "reponse": -30, "tolerance": 0.05,
         "explication": r"$91 / 130 - 1 = -30\%$."},
        {"id": "risk-q15", "type": "nombre",
         "question": r"Portfolio $9\%$, index $7\%$, tracking error $4\%$. Information ratio?",
         "reponse": 0.5, "tolerance": 0.001,
         "explication": r"$(9 - 7) / 4 = 0.5$."},
        {"id": "risk-q16", "type": "nombre",
         "question": r"Portfolio of €$10$m, beta $1.2$. Index future at $4{,}000$ points, €$10$ per point. "
                     r"How many contracts must you sell to neutralise beta?",
         "reponse": 300, "tolerance": 0.5,
         "explication": r"$1.2 \times 10{,}000{,}000 / 40{,}000 = 300$."},
        {"id": "risk-q17", "type": "qcm",
         "question": "How does the Sortino ratio differ from the Sharpe ratio?",
         "choix": ["It uses the index return", "It only penalises the volatility of negative returns",
                   "It ignores the risk-free rate", "It uses VaR in the denominator"],
         "reponse": 1,
         "explication": "Upside volatility is not a risk for the investor: Sortino excludes it."},
        {"id": "risk-q18", "type": "qcm",
         "question": "What is wrong-way risk?",
         "choix": ["A trader's booking error", "An exposure that increases as the counterparty becomes weaker",
                   "A badly calibrated VaR model", "The interest rate risk of a callable bond"],
         "reponse": 1,
         "explication": "Exposure and default probability are positively correlated: the worst scenario combines both."},
        {"id": "risk-q19", "type": "qcm",
         "question": "What lesson can be drawn from the removal of the Swiss franc floor in January 2015?",
         "choix": ["VaR is always conservative", "Gap risk: a price can jump without stop orders being executed at the expected level",
                   "Safe-haven currencies fall in a crisis", "FX options are useless"],
         "reponse": 1,
         "explication": "The rate jumped several big figures within minutes: stop-loss protection did not work."},
        {"id": "risk-q20", "type": "qcm",
         "question": "What combination caused Silicon Valley Bank's problems in March 2023?",
         "choix": ["FX risk and commodity risk",
                   "Rate losses on a bond portfolio and a massive deposit run",
                   "Accounting fraud", "A default on CDS"],
         "reponse": 1,
         "explication": "Interest rate risk (duration) plus funding liquidity risk."},
    ],
    "flashcards": [
        {"id": "risk-f01", "recto": "Annualising a daily volatility",
         "verso": r"$\sigma_{ann} = \sigma_{day} \sqrt{252}$"},
        {"id": "risk-f02", "recto": "EWMA formula",
         "verso": r"$\sigma_t^2 = \lambda \sigma_{t-1}^2 + (1-\lambda) r_{t-1}^2$, $\lambda \approx 0.94$"},
        {"id": "risk-f03", "recto": "Long-term variance of a GARCH(1,1)",
         "verso": r"$\omega / (1 - \alpha - \beta)$"},
        {"id": "risk-f04", "recto": "Gaussian parametric VaR",
         "verso": r"$VaR_\alpha = z_\alpha\, \sigma\, V$ with $z_{95} \approx 1.645$, $z_{99} \approx 2.326$"},
        {"id": "risk-f05", "recto": "Definition of Expected Shortfall",
         "verso": r"$ES_\alpha = \mathbb{E}[L \mid L \ge VaR_\alpha]$: the average loss beyond the VaR."},
        {"id": "risk-f06", "recto": "Basel backtesting zones (99% VaR, 250 days)",
         "verso": "Green: 0 to 4 exceptions; amber: 5 to 9; red: 10 or more."},
        {"id": "risk-f07", "recto": "Delta-gamma approximation of P&L",
         "verso": r"$\Delta V \approx \Delta\,\Delta S + \tfrac12 \Gamma (\Delta S)^2$"},
        {"id": "risk-f08", "recto": "Volatility of a two-asset portfolio",
         "verso": r"$\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2 w_1 w_2 \rho \sigma_1 \sigma_2$"},
        {"id": "risk-f09", "recto": "CVA", "verso": r"The price of counterparty default risk: $\approx LGD \times \sum EE \times PD \times DF$."},
        {"id": "risk-f10", "recto": "Variation margin / initial margin", "verso": "Variation: offsets the market value every day. Initial: covers the risk while replacing the trade after a default."},
        {"id": "risk-f11", "recto": "Wrong-way risk", "verso": "Exposure rises as the counterparty weakens."},
        {"id": "risk-f12", "recto": "Gap risk", "verso": "The price jumps without trading at the levels in between: stops and dynamic hedges fail."},
        {"id": "risk-f13", "recto": "Information ratio", "verso": r"$(R_p - R_b) / \text{tracking error}$"},
        {"id": "risk-f14", "recto": "Maximum drawdown", "verso": "The largest fall from a peak to the next trough. After −30%, you need +42.9% to get back."},
        {"id": "risk-f15", "recto": "Number of futures to hedge beta", "verso": r"$\beta V / (\text{index} \times \text{multiplier})$"},
        {"id": "risk-f16", "recto": "Lessons from crises", "verso": "Fat tails, rising correlations, disappearing liquidity, fatal leverage."},
    ],
}
