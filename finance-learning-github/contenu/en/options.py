"""Full module: Options and Black-Scholes."""

MODULE = {
    "id": "options",
    "titre": "Options and Black-Scholes",
    "icone": "🧮",
    "statut": "complet",
    "resume": "Payoffs, put-call parity, binomial tree, the Black-Scholes formula, Greeks, "
              "implied volatility and classic strategies.",
    "chapitres": [
        {
            "id": "opt-c1",
            "titre": "1. Definitions and payoffs",
            "contenu": r"""
An **option** is a contract that gives its buyer a **right** (not an obligation) to buy or sell an
underlying asset at a price set in advance, the **strike** $K$, on a given date or up to that date (the
**maturity** $T$). In exchange for this right, the buyer pays a **premium** to the seller at inception.

- **Call**: the right to **buy** the underlying at price $K$.
- **Put**: the right to **sell** the underlying at price $K$.
- **European**: can only be exercised on date $T$.
- **American**: can be exercised at any time up to $T$.

At maturity, with $S_T$ the price of the underlying, the option's value (its **payoff**) is:

$$
\text{Call: } (S_T - K)^+ = \max(S_T - K,\ 0)
\qquad
\text{Put: } (K - S_T)^+ = \max(K - S_T,\ 0)
$$

The buyer's **P&L** is the payoff minus the premium paid (ignoring discounting of the premium here).
The seller has exactly the opposite P&L: they collect the premium but carry a risk that can be very large
(unlimited for a "naked" short call).

**Moneyness** (where the spot $S$ sits relative to the strike):

| | Call | Put |
|---|---|---|
| In the money (ITM) | $S > K$ | $S < K$ |
| At the money (ATM) | $S \approx K$ | $S \approx K$ |
| Out of the money (OTM) | $S < K$ | $S > K$ |

An option's price breaks down into **intrinsic value** (what immediate exercise would pay: $(S-K)^+$ for a
call) and **time value** (the rest). Time value pays for the chance that the underlying moves favourably
before maturity; it is largest around the money and tends to 0 at expiry.
""",
            "points_cles": [
                "Option buyer: maximum loss = the premium.",
                "Price = intrinsic value + time value.",
                "A naked short call has a potentially unlimited loss.",
            ],
        },
        {
            "id": "opt-c2",
            "titre": "2. Arbitrage and put-call parity",
            "contenu": r"""
Derivatives pricing rests on **no arbitrage**: it is impossible to build a portfolio that costs nothing,
can never lose and might gain. Two portfolios that always have the same value at $T$ must therefore have
the same value today.

**Put-call parity** (European options, same strike and maturity, non-dividend-paying underlying,
continuous risk-free rate $r$):

- portfolio A: a call + a zero-coupon bond paying $K$ at $T$;
- portfolio B: a put + one share.

At maturity, A is worth $\max(S_T, K)$ and so is B. By no arbitrage:

$$
C - P = S_0 - K e^{-rT}
$$

With a continuous dividend yield $q$: $C - P = S_0 e^{-qT} - K e^{-rT}$.

**Arbitrage bounds** (no dividends):

$$
\max\left(S_0 - K e^{-rT},\ 0\right) \le C \le S_0
\qquad
\max\left(K e^{-rT} - S_0,\ 0\right) \le P \le K e^{-rT}
$$

**Important consequence**: for an American call on a stock *with no dividends*,
$C \ge S_0 - K e^{-rT} > S_0 - K$ as soon as $r > 0$. The option is worth more "alive" than dead: early
exercise is never optimal, so American call = European call. This is no longer true for an American put
(it can be optimal to exercise early when it is deep in the money), nor for a call if the stock pays a
large dividend.
""",
            "points_cles": [
                "Parity: C − P = S₀ − K·e^(−rT) (no dividends).",
                "American call with no dividends: never exercised before T.",
                "If parity is violated, buy the cheap side and sell the expensive side.",
            ],
        },
        {
            "id": "opt-c3",
            "titre": "3. Binomial tree and risk-neutral probability",
            "widget": "binomial",
            "contenu": r"""
The simplest model: over one period $\Delta t$, the underlying moves from $S_0$ to $S_0 u$ (up) or
$S_0 d$ (down), with $d < e^{r\Delta t} < u$ (otherwise there would be an arbitrage). The option is worth
$V_u$ or $V_d$ depending on the scenario.

**Replication.** We look for a portfolio of $\Delta$ shares and an amount $B$ invested at the risk-free
rate that is worth the same as the option in both states:

$$
\Delta = \frac{V_u - V_d}{S_0 (u - d)}
$$

By no arbitrage, the option price is the cost of this portfolio. Rearranging gives:

$$
V_0 = e^{-r\Delta t}\left[\, p\, V_u + (1-p)\, V_d \,\right]
\qquad \text{with} \qquad
p = \frac{e^{r\Delta t} - d}{u - d}
$$

$p$ is the **risk-neutral probability**: it is not the real probability of an up move, it is the
weighting under which the underlying grows at the risk-free rate on average. A key point often asked in
interviews: **the real probability of an up move does not appear** in the price. The risk is neutralised
by the hedge, so investors' preferences play no role.

**Example.** $S_0 = 100$, $u = 1.2$, $d = 0.8$, $r = 0$, call with strike $100$:
$V_u = 20$, $V_d = 0$, $p = 0.5$, so $V_0 = 10$ and $\Delta = 20/40 = 0.5$.

By adding periods (an $n$-step tree with $u = e^{\sigma\sqrt{\Delta t}}$, $d = 1/u$), the price converges
to the Black-Scholes price. The tree can also price American options: at each node, compare the
continuation value with the exercise value.
""",
            "points_cles": [
                "p = (e^(rΔt) − d)/(u − d): risk-neutral probability.",
                "The price does not depend on the real probability of an up move.",
                "Δ = (V_u − V_d)/(S₀(u − d)): number of shares needed to replicate.",
            ],
        },
        {
            "id": "opt-c4",
            "titre": "4. The Black-Scholes formula",
            "widget": "black_scholes",
            "contenu": r"""
**Assumptions**: the underlying follows a geometric Brownian motion with constant volatility $\sigma$,
constant risk-free rate $r$, no transaction costs, continuous trading, short selling allowed, no arbitrage.

For a European call and put (continuous dividend yield $q$, often $q = 0$):

$$
C = S_0 e^{-qT} N(d_1) - K e^{-rT} N(d_2)
\qquad
P = K e^{-rT} N(-d_2) - S_0 e^{-qT} N(-d_1)
$$

$$
d_1 = \frac{\ln(S_0/K) + (r - q + \tfrac{1}{2}\sigma^2)\,T}{\sigma\sqrt{T}}
\qquad
d_2 = d_1 - \sigma\sqrt{T}
$$

where $N$ is the cumulative distribution function of the standard normal distribution.

**Interpretation** (with $q = 0$):
- $N(d_2)$ is the **risk-neutral** probability that the call finishes in the money;
- $N(d_1)$ is the call's delta;
- $K e^{-rT} N(d_2)$ is the present value of the strike paid "if exercised".

**At-the-money approximation** (very useful in interviews, $S_0 = K$, $r \approx 0$):

$$
C \approx P \approx \frac{1}{\sqrt{2\pi}}\, S_0\, \sigma \sqrt{T} \approx 0.4\, S_0\, \sigma\sqrt{T}
$$

Example: $S_0 = 100$, $\sigma = 20\%$, $T = 1$ year gives $C \approx 8$ (exact value with $r = 0$:
about $7.97$).

**Limitations**: volatility is not constant (smile), returns have fatter tails than the normal
distribution, and jumps exist. The model remains the market standard: it is mainly used as a "language"
to quote options in implied volatility.
""",
            "points_cles": [
                "The only unobservable input: volatility σ.",
                "N(d₂) = risk-neutral probability that the call is exercised.",
                "ATM: C ≈ 0.4 · S · σ · √T.",
            ],
        },
        {
            "id": "opt-c5",
            "titre": "5. The Greeks and hedging",
            "contenu": r"""
The **Greeks** measure the sensitivity of the option price $V$ to each input. Black-Scholes formulas with
$q = 0$, where $n(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ is the normal density:

| Greek | Definition | Call | Put |
|---|---|---|---|
| Delta $\Delta$ | $\partial V / \partial S$ | $N(d_1) \in [0,1]$ | $N(d_1) - 1 \in [-1,0]$ |
| Gamma $\Gamma$ | $\partial^2 V / \partial S^2$ | $\dfrac{n(d_1)}{S\sigma\sqrt T}$ | same |
| Vega $\mathcal{V}$ | $\partial V / \partial \sigma$ | $S\, n(d_1) \sqrt T$ | same |
| Theta $\Theta$ | $\partial V / \partial t$ | usually $< 0$ | often $< 0$ |
| Rho $\rho$ | $\partial V / \partial r$ | $K T e^{-rT} N(d_2) > 0$ | $-K T e^{-rT} N(-d_2) < 0$ |

**Shapes to remember**:
- gamma and vega of a long vanilla option are **positive**;
- gamma is highest **at the money and close to expiry**;
- vega is highest at the money and **increases with maturity**.

**Delta hedging.** A trader who has sold a call buys $\Delta$ shares per option to be insensitive to small
moves in the spot. Since delta changes when the spot moves (that is gamma), the hedge has to be adjusted
regularly.

**Gamma versus theta.** Over a short period $\Delta t$, a **delta-neutral** position earns approximately:

$$
\text{PnL} \approx \tfrac{1}{2}\,\Gamma\,(\Delta S)^2 + \Theta\,\Delta t
$$

Being long gamma means making money when the market moves a lot and paying theta (the passage of time)
when it does not. In Black-Scholes, these two terms balance exactly when the underlying realises the
volatility $\sigma$ used for pricing:

$$
\Theta + r S \Delta + \tfrac{1}{2}\sigma^2 S^2 \Gamma = r V
$$

This is the Black-Scholes partial differential equation. In practice, a long-gamma trader makes money if
**realised volatility** exceeds the **implied volatility** paid.
""",
            "points_cles": [
                "Long option: gamma > 0, vega > 0, theta < 0 (usually).",
                "Gamma peaks at the money close to expiry.",
                "Delta-neutral long gamma: profits if realised vol > implied vol.",
            ],
        },
        {
            "id": "opt-c6",
            "titre": "6. Implied volatility and strategies",
            "contenu": r"""
**Implied volatility.** The value of $\sigma$ which, plugged into Black-Scholes, gives back the price
observed in the market. Since a call price increases with $\sigma$, this value is unique. Traders often
quote options directly in volatility.

**Smile and skew.** If Black-Scholes were perfect, implied volatility would be the same for all strikes.
In reality, it varies:
- on **equity indices**, implied vol is higher for low strikes (negative **skew**): protective puts are in
  high demand and large falls are more frequent than the normal distribution predicts;
- in **FX**, you tend to see a more symmetric **smile**.

The **volatility surface** is implied vol as a function of strike and maturity.

**Classic strategies** (all with European options of the same maturity):

| Strategy | Construction | Market view |
|---|---|---|
| Bull call spread | long call $K_1$, short call $K_2 > K_1$ | moderate rise, lower premium |
| Bear put spread | long put $K_2$, short put $K_1 < K_2$ | moderate fall |
| Straddle (long) | long call $K$ + long put $K$ | big move, unknown direction; long vega |
| Strangle (long) | long put $K_1$ + long call $K_2 > K_1$ | same, cheaper, needs a bigger move |
| Butterfly (long) | long $K_1$, short 2 × $K_2$, long $K_3$ (calls) | stable market around $K_2$ |
| Risk reversal | long OTM call + short OTM put | bullish; measures the skew |
| Covered call | long stock + short call | premium income, capped upside |

**Straddle breakevens**: at maturity, a straddle is profitable if $|S_T - K| >$ the sum of the two premiums.
""",
            "points_cles": [
                "Implied vol = the σ that gives back the market price.",
                "Equity skew: OTM puts are more expensive in vol than OTM calls.",
                "Straddle = a bet on the size of the move, not its direction.",
            ],
        },
        {
            "id": "opt-c7",
            "titre": "7. Strategies in detail: payoffs and scenarios",
            "widget": "strategies",
            "contenu": r"""
For each strategy, a trader or salesperson must be able to state in a few seconds: **the market view**,
**the maximum gain**, **the maximum loss**, **the breakevens** and **the sign of the Greeks**. Examples with
spot at $100$, zero rates and these premiums (consistent with put-call parity):

| Option | Call | Put |
|---|---|---|
| Strike 90 | $12$ | $2$ |
| Strike 100 | $6$ | $6$ |
| Strike 110 | $2.5$ | $12.5$ |

### Directional spreads

**Bull call spread 100/110**: buy the 100 call, sell the 110 call. Cost $6 - 2.5 = 3.5$. Maximum gain
$10 - 3.5 = 6.5$ above 110, maximum loss $3.5$ below 100, breakeven $103.5$. You give up the upside beyond
110 to pay less.

**Bear put spread 100/90**: buy the 100 put, sell the 90 put. Cost $6 - 2 = 4$, maximum gain $6$ below 90,
breakeven $96$.

### Volatility strategies

**Long straddle 100**: 100 call + 100 put, cost $12$. Breakevens $88$ and $112$. Maximum loss $12$ if the
spot finishes exactly at 100. Long gamma, long vega, negative theta.

**Long strangle 90/110**: 90 put + 110 call, cost $4.5$. Breakevens $85.5$ and $114.5$. Cheaper, but needs
a bigger move.

**Short straddle / short strangle**: the opposite positions. Gain limited to the premium, potentially
unlimited loss: this is **selling volatility**.

**Long butterfly 90/100/110 (calls)**: buy the 90 call, sell 2 calls at 100, buy the 110 call.
Cost $12 - 2 \times 6 + 2.5 = 2.5$. Maximum gain $10 - 2.5 = 7.5$ if the spot finishes at 100, breakevens
$92.5$ and $107.5$. A bet on a **quiet** market, with limited loss. Short vega near the centre.

**Iron condor**: sell a strangle and buy a wider strangle to limit the loss. A bet on a range-bound market.

### Strategies with the underlying

**Protective put**: stock + 90 put (cost 2). Maximum loss $10 + 2 = 12$, breakeven $102$, unlimited upside.
It is **insurance**.

**Covered call**: stock + sell the 110 call (premium 2.5). Breakeven $97.5$, maximum gain $10 + 2.5 = 12.5$.
You collect income by giving up the strong upside.

**Collar**: stock + buy the 90 put + sell the 110 call. Here you collect $2.5 - 2 = 0.5$: the protection is
paid for by giving up the upside beyond 110. Result between $-9.5$ and $+10.5$. A *zero-cost collar* picks
the strikes so that the premiums offset each other.

**Risk reversal**: buy an OTM call financed by selling an OTM put. "Cheap" bullish exposure, but downside risk.

### Strategies across time

**Calendar spread**: sell a short-dated option and buy a long-dated option with the same strike. Makes
money if the spot stays near the strike at the short expiry (the short option loses its time value fast)
and if long-dated implied volatility rises: **long vega, short gamma**.

### Summary table

| Strategy | View | Delta | Gamma | Vega | Theta |
|---|---|---|---|---|---|
| Long call | Up | + | + | + | − |
| Long put | Down | − | + | + | − |
| Bull call spread | Moderately up | + | small | small | small |
| Long straddle | Big move | ≈ 0 | + | + | − |
| Short strangle | Quiet market | ≈ 0 | − | − | + |
| Long butterfly | Spot at the centre | ≈ 0 | − (at centre) | − (at centre) | + (at centre) |
| Covered call | Flat / slightly up | + | − | − | + |
| Calendar | Stable spot, long-dated vol rising | ≈ 0 | − | + | + |
""",
            "points_cles": [
                "Always give: view, max gain, max loss, breakevens, Greeks.",
                "Long straddles/strangles: long gamma and long vega.",
                "Collar: protection financed by selling the upside.",
                "Butterfly and condor: bets on a quiet market, limited loss.",
            ],
        },
        {
            "id": "opt-c8",
            "titre": "8. Running an options book: arbitrage, dividends, exercise",
            "contenu": r"""
### Parity arbitrage: conversion and reversal

If parity $C - P = S_0 - K e^{-rT}$ does not hold, you can lock in a riskless profit.

Example: $S_0 = 100$, $K = 100$, $T = 1$ year, $r = 5\%$. Then $K e^{-rT} \approx 95.12$ and parity
requires $C - P \approx 4.88$. If the market quotes $C = 10$ and $P = 4$ (so $C - P = 6$), the call is too
expensive:

- **conversion**: sell the call ($+10$), buy the put ($-4$), buy the stock ($-100$), borrow $95.12$;
- at maturity, whatever happens, you deliver the stock at price $K = 100$ (through exercise of the call sold
  or the put bought), which exactly repays the loan;
- profit locked in today: $10 - 4 - 100 + 95.12 = 1.12$.

The **reversal** is the opposite trade (when the put is too expensive). In practice these gaps are tiny
and often reflect stock borrow costs or misestimated dividends.

### Dividends

On the ex-dividend date, the share price drops by roughly the dividend amount. Expected dividends **lower
the forward**, so they **reduce call prices and increase put prices**. An equity options trader is
therefore exposed to future dividends and can hedge them with **dividend futures**.

### Early exercise of American options

- **American call**: with no dividends, never exercised early. With dividends, it can be optimal to
  exercise **just before the ex-date** if the call is deep in the money and the dividend exceeds the
  remaining time value.
- **American put**: early exercise can be optimal when it is deep in the money and rates are high (you
  receive the strike sooner and invest it).

### Pin risk

At expiry, if the spot is **very close to the strike**, the seller does not know whether the option will be
exercised, so does not know what position they will have the next day. Gamma becomes huge and hedging tricky.

### One-day P&L scenarios

| Position (delta-neutral) | Market moves 3% | Market does not move | Implied vol up 5 points |
|---|---|---|---|
| Long straddle (long gamma, long vega) | Gain (gamma) | Loss (theta) | Gain (vega) |
| Short strangle (short gamma, short vega) | Loss | Gain (theta) | Loss |
| Long calendar (short gamma, long vega) | Loss | Moderate gain | Gain |

### Aggregating a book's risks

A trader does not look option by option: they track **total delta** (hedged with the underlying or
futures), **total gamma**, **vega by maturity** (vols at different maturities do not move together),
theta and **skew** exposure. **P&L explain** breaks down the daily result: delta, gamma, vega, theta and an
unexplained residual.
""",
            "points_cles": [
                "Conversion: short call + long put + long stock when C − P is too high.",
                "Dividends ↑ ⇒ calls ↓, puts ↑.",
                "American call: early exercise possible just before a large dividend.",
                "P&L explain: delta, gamma, vega, theta, residual.",
            ],
        },
        {
            "id": "opt-c9",
            "titre": "9. Trading volatility",
            "contenu": r"""
### Implied versus realised volatility

Buying an option and delta hedging it means **buying volatility** at the implied level $\sigma_{imp}$ and
"earning" the realised volatility $\sigma_{real}$. Over each short period:

$$
\text{PnL} \approx \tfrac{1}{2}\, \Gamma\, S^2 \left( \sigma_{real}^2 - \sigma_{imp}^2 \right) \Delta t
$$

- realised vol **above** implied: the long-gamma position makes money;
- realised vol **below**: the theta paid wins, and it loses money.

The result also depends on the **path**: the gain is larger when the spot moves near the strike (where gamma
is large).

### The variance swap

A contract that directly exchanges **realised variance** against a variance fixed in advance:

$$
\text{Payoff} = N_{var} \left( \sigma_{real}^2 - K_{var}^2 \right)
\qquad
N_{var} = \frac{N_{vega}}{2\, K_{var}}
$$

(volatilities in points, e.g. 20 for 20%). The *vega notional* $N_{vega}$ gives the approximate gain per
vol point: $\text{Payoff} \approx N_{vega}\,(\sigma_{real} - K_{var})$ for small gaps.

Example: $N_{vega} = €100{,}000$, strike $20$, realised vol $25$. Then $N_{var} = 2{,}500$ and the payoff is
$2{,}500 \times (625 - 400) = €562{,}500$, more than the approximation €$500{,}000$: the variance swap is
**convex** in volatility (it gains more than it loses for the same gap). It is replicated with a strip of
options at all strikes, weighted by $1/K^2$, which explains why its strike is usually **above** ATM vol when
there is skew.

### Skew and term-structure trades

- **Buying skew** (risk reversal bought on the put side): you gain if OTM puts become more expensive
  relative to calls, typically in a sharp sell-off.
- **Vol calendar**: buy long-dated vol and sell short-dated vol when the term structure is inverted
  (stress), betting on a return to normal.
- **Dispersion**: sell index vol and buy the vol of its constituents. You gain if stocks move a lot but in
  different directions (low realised correlation).

### How vol moves with the market

On equities, implied vol **rises when the market falls** (negative spot/vol correlation): a portfolio long
equities and short vol loses twice in a crash. This is also why puts are sought after as a hedge.
""",
            "points_cles": [
                "Hedged long gamma: PnL ≈ ½ΓS²(σ²real − σ²imp)Δt.",
                "Variance swap: N_var(σ²real − K²), convex in vol.",
                "Equities: vol ↑ when spot ↓.",
                "Dispersion: short index vol, long constituent vol (a bet on low correlation).",
            ],
        },
    ],
    "quiz": [
        {
            "id": "opt-q01", "type": "nombre",
            "question": r"You buy a put with strike $K = 50$ for a premium of $3$. "
                        r"At maturity, $S_T = 42$. What is your P&L?",
            "reponse": 5, "tolerance": 0.001,
            "explication": r"Payoff $= \max(50 - 42, 0) = 8$, minus the $3$ premium: P&L $= 5$.",
        },
        {
            "id": "opt-q02", "type": "nombre",
            "question": r"$S_0 = 100$, $K = 105$, $T = 1$ year, $r = 5\%$ (continuous), no dividends. "
                        r"The European call is worth $8$. What is the European put worth? (2 decimals)",
            "reponse": 7.88, "tolerance": 0.05,
            "explication": r"Parity: $P = C - S_0 + K e^{-rT} = 8 - 100 + 105\,e^{-0.05} "
                           r"\approx 8 - 100 + 99.88 = 7.88$.",
        },
        {
            "id": "opt-q03", "type": "qcm",
            "question": "In what range does the delta of a long European call lie (no dividends)?",
            "choix": ["Between −1 and 0", "Between 0 and 1", "Between −1 and 1", "It can exceed 1"],
            "reponse": 1,
            "explication": r"$\Delta_{call} = N(d_1)$, a normal probability, so between 0 and 1.",
        },
        {
            "id": "opt-q04", "type": "qcm",
            "question": "Where is the gamma of a vanilla option highest?",
            "choix": ["Deep in the money, long maturity", "At the money, close to expiry",
                      "Far out of the money, close to expiry", "At the money, long maturity"],
            "reponse": 1,
            "explication": r"$\Gamma = n(d_1)/(S\sigma\sqrt T)$: $n(d_1)$ peaks at the money and "
                           r"$\sqrt T$ in the denominator makes ATM gamma explode as $T \to 0$.",
        },
        {
            "id": "opt-q05", "type": "qcm",
            "question": "Why is an American call on a non-dividend-paying stock never exercised early?",
            "choix": ["Because the premium is lost on exercise",
                      "Because C ≥ S₀ − K·e^(−rT) > S₀ − K: the option is worth more than its exercise value",
                      "Because delta is below 1",
                      "That is wrong, you exercise as soon as it is in the money"],
            "reponse": 1,
            "explication": "Keeping (or selling) the option always pays more than exercising it: you keep "
                           "the time value and pay the strike later.",
        },
        {
            "id": "opt-q06", "type": "nombre",
            "question": r"One-period tree: $S_0 = 100$, $u = 1.1$, $d = 0.9$, $r = 0$. "
                        r"What is the price of the call with strike $100$?",
            "reponse": 5, "tolerance": 0.01,
            "explication": r"$p = (1 - 0.9)/(1.1 - 0.9) = 0.5$, $V_u = 10$, $V_d = 0$, "
                           r"so $V_0 = 0.5 \times 10 = 5$.",
        },
        {
            "id": "opt-q07", "type": "nombre",
            "question": r"Same tree ($S_0 = 100$, $u = 1.1$, $d = 0.9$, call $K = 100$): "
                        r"how many shares must you hold per option to replicate it?",
            "reponse": 0.5, "tolerance": 0.001,
            "explication": r"$\Delta = (V_u - V_d)/(S_0(u - d)) = 10 / 20 = 0.5$.",
        },
        {
            "id": "opt-q08", "type": "qcm",
            "question": r"In Black-Scholes, what does $N(d_2)$ represent?",
            "choix": ["The call's delta", "The real probability that the call finishes in the money",
                      "The risk-neutral probability that the call finishes in the money",
                      "The call's gamma"],
            "reponse": 2,
            "explication": r"$N(d_2) = \mathbb{Q}(S_T > K)$ under the risk-neutral probability. "
                           r"Delta is $N(d_1)$.",
        },
        {
            "id": "opt-q09", "type": "nombre",
            "question": r"Quick approximation: at-the-money call, $S_0 = 200$, $\sigma = 25\%$, "
                        r"$T = 3$ months, zero rates. Approximate price?",
            "reponse": 10, "tolerance": 0.3,
            "explication": r"$C \approx 0.4 \times 200 \times 0.25 \times \sqrt{0.25} = 10$ "
                           r"(exact value $\approx 9.97$).",
        },
        {
            "id": "opt-q10", "type": "qcm",
            "question": "Implied volatility rises by 2 points, all else equal. The price of a long put…",
            "choix": ["falls", "rises", "does not change", "depends on the sign of delta"],
            "reponse": 1,
            "explication": "A put's vega is positive, like a call's: more uncertainty makes the option "
                           "right more valuable.",
        },
        {
            "id": "opt-q11", "type": "nombre",
            "question": r"Delta-neutral position with $\Gamma = 0.05$ (per share). The spot rises by $2$. "
                        r"Ignoring theta, what is the approximate P&L per share?",
            "reponse": 0.1, "tolerance": 0.001,
            "explication": r"$\tfrac12 \Gamma (\Delta S)^2 = 0.5 \times 0.05 \times 4 = 0.10$.",
        },
        {
            "id": "opt-q12", "type": "nombre",
            "question": r"You are long 10 calls (each contract covers 100 shares) with delta $0.6$. "
                        r"How many shares must you sell to be delta-neutral?",
            "reponse": 600, "tolerance": 0.001,
            "explication": r"Total delta $= 10 \times 100 \times 0.6 = 600$ shares: sell 600.",
        },
        {
            "id": "opt-q13", "type": "qcm",
            "question": "Long straddle with strike 100: call paid 6 and put paid 5. What are the breakevens at maturity?",
            "choix": ["94 and 106", "95 and 105", "89 and 111", "100 only"],
            "reponse": 2,
            "explication": "|S_T − 100| must exceed the total premium of 11: S_T < 89 or S_T > 111.",
        },
        {
            "id": "opt-q14", "type": "qcm",
            "question": "On equity indices, the implied volatility skew is usually…",
            "choix": ["flat", "higher for high strikes (OTM calls)",
                      "higher for low strikes (OTM puts)", "zero in the short term"],
            "reponse": 2,
            "explication": "Strong demand for protection and crash risk: OTM puts cost more in vol.",
        },
        {
            "id": "opt-q15", "type": "nombre",
            "question": r"An option has a vega of $0.25$ (per vol point). Implied vol goes from "
                        r"$20\%$ to $23\%$. Approximate price change?",
            "reponse": 0.75, "tolerance": 0.001,
            "explication": r"$3 \text{ points} \times 0.25 = +0.75$.",
        },
        {"id": "opt-q16", "type": "nombre",
         "question": r"Bull call spread 100/110: 100 call bought at $6$, 110 call sold at $2.5$. Breakeven at maturity?",
         "reponse": 103.5, "tolerance": 0.001,
         "explication": r"Net cost $3.5$: you need $S_T = 100 + 3.5 = 103.5$."},
        {"id": "opt-q17", "type": "nombre",
         "question": r"Long straddle 100: call and put at $6$ each. Upper breakeven at maturity?",
         "reponse": 112, "tolerance": 0.001,
         "explication": r"Total premium $12$: $100 + 12 = 112$ (and $88$ on the downside)."},
        {"id": "opt-q18", "type": "nombre",
         "question": r"Call butterfly 90/100/110: 90 call at $12$, 100 call at $6$, 110 call at $2.5$. Maximum gain?",
         "reponse": 7.5, "tolerance": 0.001,
         "explication": r"Cost $12 - 12 + 2.5 = 2.5$; at $S_T = 100$ the payoff is $10$: gain $7.5$."},
        {"id": "opt-q19", "type": "nombre",
         "question": r"Stock at $100$ protected by a 90 put bought for $2$. Maximum loss at maturity?",
         "reponse": 12, "tolerance": 0.001,
         "explication": r"Fall down to 90 ($-10$) plus the premium ($-2$)."},
        {"id": "opt-q20", "type": "qcm",
         "question": "A collar (stock + long put + short call) is used to…",
         "choix": ["bet on rising volatility", "protect against a fall by financing the put with the upside given up",
                   "double the upside exposure", "arbitrage put-call parity"],
         "reponse": 1,
         "explication": "The premium of the call sold pays for all or part of the put: cheap protection, capped upside."},
        {"id": "opt-q21", "type": "nombre",
         "question": r"$S_0 = K = 100$, $T = 1$, $r = 5\%$ (continuous). The market quotes $C = 10$, $P = 4$. "
                     r"Arbitrage profit locked in today with a conversion? (2 decimals)",
         "reponse": 1.12, "tolerance": 0.02,
         "explication": r"$10 - 4 - 100 + 100\,e^{-0.05} \approx 1.12$."},
        {"id": "opt-q22", "type": "nombre",
         "question": r"Variance swap: vega notional €$100{,}000$, strike $20$, realised vol $25$. Payoff in euros?",
         "reponse": 562500, "tolerance": 100,
         "explication": r"$N_{var} = 100{,}000 / 40 = 2{,}500$; payoff $= 2{,}500 \times (25^2 - 20^2) = €562{,}500$."},
        {"id": "opt-q23", "type": "qcm",
         "question": "A trader is long a delta-hedged straddle. When do they make money over time?",
         "choix": ["If implied vol stays stable", "If realised vol exceeds the implied vol paid",
                   "If the spot does not move", "If rates rise"],
         "reponse": 1,
         "explication": "Gamma gains must exceed the theta paid, which corresponds to implied vol."},
        {"id": "opt-q24", "type": "qcm",
         "question": "When can it be optimal to exercise an American call before expiry?",
         "choix": ["Never", "Just before a large dividend goes ex, if the call is deep in the money",
                   "When volatility rises", "When rates fall"],
         "reponse": 1,
         "explication": "By exercising, you get the stock and its dividend; it pays off if the dividend exceeds the time value."},
        {"id": "opt-q25", "type": "qcm",
         "question": "Expected dividends on a stock increase. Effect on the call and the put?",
         "choix": ["Call ↑, put ↓", "Call ↓, put ↑", "Both rise", "No effect"],
         "reponse": 1,
         "explication": "The forward falls: the call is worth less and the put more."},
        {"id": "opt-q26", "type": "qcm",
         "question": "Exposure of a long calendar spread (sell the short-dated option, buy the long-dated one, same strike)?",
         "choix": ["Long gamma, short vega", "Short gamma, long vega", "Long gamma, long vega", "No Greeks"],
         "reponse": 1,
         "explication": "The short-dated option dominates gamma (sold), the long-dated option dominates vega (bought)."},
    ],
    "flashcards": [
        {"id": "opt-f01", "recto": "Payoff of a call and a put at maturity",
         "verso": r"Call: $(S_T - K)^+$; put: $(K - S_T)^+$."},
        {"id": "opt-f02", "recto": "Put-call parity (no dividends)",
         "verso": r"$C - P = S_0 - K e^{-rT}$"},
        {"id": "opt-f03", "recto": "Risk-neutral probability in the binomial tree",
         "verso": r"$p = \dfrac{e^{r\Delta t} - d}{u - d}$"},
        {"id": "opt-f04", "recto": "Black-Scholes call formula",
         "verso": r"$C = S_0 N(d_1) - K e^{-rT} N(d_2)$, $d_{1,2} = \dfrac{\ln(S_0/K) + (r \pm \sigma^2/2)T}{\sigma\sqrt T}$"},
        {"id": "opt-f05", "recto": "Approximate price of an ATM call",
         "verso": r"$C \approx 0.4\, S\, \sigma \sqrt{T}$"},
        {"id": "opt-f06", "recto": "Delta of a call and a put (BS, no dividends)",
         "verso": r"Call: $N(d_1)$; put: $N(d_1) - 1$."},
        {"id": "opt-f07", "recto": "Where is gamma highest?",
         "verso": "At the money, and all the more so as expiry approaches."},
        {"id": "opt-f08", "recto": "P&L of a delta-neutral position over Δt",
         "verso": r"$\approx \tfrac12 \Gamma (\Delta S)^2 + \Theta \Delta t$"},
        {"id": "opt-f09", "recto": "When does a (delta-hedged) long straddle make money?",
         "verso": "When realised volatility exceeds the implied volatility paid."},
        {"id": "opt-f10", "recto": "Definition of implied volatility",
         "verso": "The volatility which, in Black-Scholes, gives back the option's market price."},
        {"id": "opt-f11", "recto": "Sign of vega and gamma for a long vanilla option",
         "verso": "Both positive, for a call as well as a put."},
        {"id": "opt-f12", "recto": "Construction of a call butterfly",
         "verso": r"Long $K_1$, short $2 \times K_2$, long $K_3$ with $K_2$ in the middle: a bet on a stable market."},
        {"id": "opt-f13", "recto": "Bull call spread: cost, max gain, breakeven",
         "verso": r"Cost $C(K_1) - C(K_2)$; max gain $K_2 - K_1 - \text{cost}$; breakeven $K_1 + \text{cost}$."},
        {"id": "opt-f14", "recto": "Straddle breakevens", "verso": r"$K \pm$ (call premium + put premium)."},
        {"id": "opt-f15", "recto": "Collar", "verso": "Stock + long put + short call: protection financed by giving up the upside."},
        {"id": "opt-f16", "recto": "Conversion", "verso": "Short call + long put + long stock (+ borrowing) when C − P is too high relative to parity."},
        {"id": "opt-f17", "recto": "Effect of dividends on options", "verso": "Lower forward: cheaper calls, more expensive puts."},
        {"id": "opt-f18", "recto": "P&L of a hedged long gamma position",
         "verso": r"$\approx \tfrac12 \Gamma S^2 (\sigma_{real}^2 - \sigma_{imp}^2)\Delta t$"},
        {"id": "opt-f19", "recto": "Variance swap payoff",
         "verso": r"$N_{var}(\sigma_{real}^2 - K_{var}^2)$ with $N_{var} = N_{vega} / (2K_{var})$"},
        {"id": "opt-f20", "recto": "Pin risk", "verso": "Uncertainty about exercise when the spot finishes very close to the strike at expiry."},
        {"id": "opt-f21", "recto": "Dispersion", "verso": "Sell index vol, buy constituent vol: a bet on low realised correlation."},
    ],
}
