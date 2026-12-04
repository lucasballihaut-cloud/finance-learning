"""Interview questions with model answers (technical and behavioural).

The model answers give a structure: adapt them to your own background.
"""

METIERS = ["All", "Sales", "Trading", "Structuring", "Quant", "Asset management"]  # the 1st = all roles
TYPES = ["Technical", "Behavioural"]

QUESTIONS = [
    # ---------- Behavioural ----------
    {"id": "ent-b01", "type": "Behavioural", "metiers": ["All"],
     "question": "Tell me about yourself.",
     "corrige": r"""
Aim for **1 min 30 to 2 min**, a chronological structure with a common thread:
1. **Who I am**: current studies, in one sentence.
2. **What brought me to capital markets**: a concrete trigger (a course, a project, something you read, an experience).
3. **What I did to dig deeper**: personal projects (e.g. a pricing dashboard in Python), societies, internships.
4. **Why this role here**: link your skills to the job and the team.

Common mistakes: reciting your CV line by line, going on for 5 minutes, not finishing on the role.
"""},
    {"id": "ent-b02", "type": "Behavioural", "metiers": ["All"],
     "question": "Why capital markets?",
     "corrige": r"""
Give **2 or 3 personal, verifiable reasons**, not "because it pays well":
- you enjoy a fast-paced environment where information immediately turns into prices;
- interest in applied maths / programming used to make concrete decisions;
- a wish to understand economic news and how it affects assets.

Back each reason with **evidence**: a project, following markets regularly, a course you went deeper into.
"""},
    {"id": "ent-b03", "type": "Behavioural", "metiers": ["All"],
     "question": "What is the difference between sales, trading and structuring, and why this role for you?",
     "corrige": r"""
Show that you know what the job is like **day to day**:
- **sales**: client relationships, market ideas, understanding needs;
- **trader**: taking and managing risk, quoting prices, hedging;
- **structurer**: designing products that meet a client constraint (protection, yield, market view).

Then link **your strengths** to the role you chose (e.g. "I like persuading people and explaining things
simply → sales") and explain why the other role suits you less, without running it down.
"""},
    {"id": "ent-b04", "type": "Behavioural", "metiers": ["All"],
     "question": "Tell me about a failure or a mistake.",
     "corrige": r"""
**STAR** method (Situation, Task, Action, Result) + **what you learned**.
Pick a real failure, but not a disqualifying one (a badly planned project, an exam failed then retaken).
Spend 20% of the time on the failure and 80% on your reaction and the lesson, with an example of when you
applied it afterwards.
"""},
    {"id": "ent-b05", "type": "Behavioural", "metiers": ["All"],
     "question": "Tell me about a recent market event that caught your attention.",
     "corrige": r"""
Prepare **2 topics** you have followed for several weeks (central banks, inflation, a sector, a currency…).
Structure: **the fact** → **why it matters** (economic mechanism) → **the effect on assets**
(rates, equities, FX, volatility) → **your view** and what would change it.
Expect follow-ups ("what if inflation surprises on the upside?"): know the key figures and dates.
"""},
    {"id": "ent-b06", "type": "Behavioural", "metiers": ["Sales", "Trading", "Asset management"],
     "question": "Pitch me a stock (or a trade idea).",
     "corrige": r"""
A **4-step** structure, 2 minutes:
1. **The recommendation** up front (buy / sell, horizon).
2. **The thesis**: 2 or 3 arguments (growth, relative valuation, upcoming catalyst).
3. **The risks** and what would invalidate the thesis.
4. **How to implement it**: the stock, an option (e.g. a call spread to limit the premium), an exit level.

Knowing a few figures (sector, competitors, valuation multiple) makes the pitch credible.
"""},
    {"id": "ent-b07", "type": "Behavioural", "metiers": ["All"],
     "question": "How do you handle pressure and a heavy workload?",
     "corrige": r"""
A **concrete example** (exam period + project, a job alongside your studies) with the method you used:
prioritising, breaking work down, communicating when a deadline is at risk. Show that you stay accurate
under pressure: on a trading floor, a booking error costs money.
"""},

    # ---------- Technical: products and pricing ----------
    {"id": "ent-t01", "type": "Technical", "metiers": ["Trading", "Structuring", "Sales"],
     "question": "How do you price a forward on a stock?",
     "corrige": r"""
By **cash-and-carry**: buying the stock today with $S_0$ of borrowed money and holding it until $T$
replicates the forward. With no dividends, $F_0 = S_0 e^{rT}$; with a dividend yield $q$,
$F_0 = S_0 e^{(r - q)T}$. If the quoted forward deviates from this price, there is an arbitrage.
Bonus point: the forward does **not** depend on expectations about the future price.
"""},
    {"id": "ent-t02", "type": "Technical", "metiers": ["Trading", "Structuring", "Quant"],
     "question": "Why is a call worth more when volatility rises?",
     "corrige": r"""
The payoff $(S_T - K)^+$ is **convex**: large up-move scenarios pay more and more, while down-move scenarios
are floored at zero loss for the holder. More volatility widens the distribution in both directions, but only
the favourable side counts: the expected payoff increases. Formally, vega $S\,n(d_1)\sqrt T$ is positive.
"""},
    {"id": "ent-t03", "type": "Technical", "metiers": ["Trading", "Quant"],
     "question": "Explain delta hedging. What is the link between gamma and theta?",
     "corrige": r"""
A trader who has sold an option buys $\Delta$ units of the underlying to neutralise small moves. Delta changes
with the spot (gamma): the hedge must be rebalanced. An option seller is **short gamma**: they buy back after
rises and sell after falls, which costs them when the market moves a lot; in exchange they collect **theta**.
Over $\Delta t$: $\text{PnL} \approx \tfrac12 \Gamma (\Delta S)^2 + \Theta \Delta t$. The result depends on
realised volatility versus implied volatility.
"""},
    {"id": "ent-t04", "type": "Technical", "metiers": ["All"],
     "question": "State and prove put-call parity.",
     "corrige": r"""
$C - P = S_0 - K e^{-rT}$ (European options, no dividends). Proof: the portfolio "call + zero-coupon bond with
notional $K$" and the portfolio "put + share" are both worth $\max(S_T, K)$ at maturity, so they have the same
value today by no arbitrage.
"""},
    {"id": "ent-t05", "type": "Technical", "metiers": ["Structuring", "Sales"],
     "question": "How would you build a 5-year, 100% capital-guaranteed product linked to an equity index?",
     "corrige": r"""
Two building blocks: a **zero-coupon bond** that guarantees repayment of the notional in 5 years, and
**calls** on the index bought with the rest. Example: with a 5-year rate of $3\%$, the zero-coupon costs about
$100 / 1.03^5 \approx 86$; about $14$ is left (minus the margin) to buy calls.
**Participation rate** = option budget / ATM call price. It rises when rates rise (cheaper zero-coupon) and
when volatility falls (cheaper calls). Levers to improve it: cap the upside (call spread), average the
underlying (Asian option), lengthen the maturity.
"""},
    {"id": "ent-t06", "type": "Technical", "metiers": ["Structuring", "Sales"],
     "question": "What is an autocall and what risks does the investor bear?",
     "corrige": r"""
A structured product that is **automatically redeemed early** with a coupon if the index is above a trigger
(often its initial level) on an observation date. Otherwise it continues. At maturity, if the index is below a
**protection barrier** (e.g. $-40\%$), the investor bears the capital loss. The investor is in fact **short a
barrier put**: they earn a high coupon in exchange for the risk of capital loss in large falls. Risks: market,
issuer (credit), uncertain term.
"""},
    {"id": "ent-t07", "type": "Technical", "metiers": ["Trading", "Asset management", "Sales"],
     "question": "What is duration? What happens to a bond if rates rise by 1%?",
     "corrige": r"""
Macaulay duration is the average maturity of the cash flows weighted by their present value. Modified duration
gives the sensitivity: $\Delta P / P \approx -D_{mod}\,\Delta y$. With $D_{mod} = 7$, a $1\%$ rise loses about
$7\%$, a little less thanks to positive convexity.
"""},
    {"id": "ent-t08", "type": "Technical", "metiers": ["Trading", "Quant", "Asset management"],
     "question": "What is VaR? What are its limitations?",
     "corrige": r"""
1-day 99% **Value at Risk** is the loss that will only be exceeded with a probability of $1\%$.
For a Gaussian position with daily volatility $\sigma$ and value $V$: $VaR_{99} \approx 2.33\,\sigma V$.
Limitations: it says **nothing about the size** of losses beyond the threshold, it depends on assumptions
(history, normality), and it is not always sub-additive (a portfolio's VaR can exceed the sum of the VaRs).
**Expected Shortfall** (the average loss beyond the VaR) fixes this flaw and is used by current regulation.
"""},
    {"id": "ent-t09", "type": "Technical", "metiers": ["Asset management"],
     "question": "What are the Sharpe ratio and a stock's beta?",
     "corrige": r"""
**Sharpe** $= \dfrac{\mathbb{E}[R_p] - r_f}{\sigma_p}$: excess return per unit of total risk.
**Beta** $= \dfrac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)}$: sensitivity to the market. In the CAPM,
$\mathbb{E}[R_i] = r_f + \beta_i (\mathbb{E}[R_m] - r_f)$: only non-diversifiable risk is rewarded.
"""},
    {"id": "ent-t10", "type": "Technical", "metiers": ["Asset management", "Sales"],
     "question": "How does diversification reduce a portfolio's risk?",
     "corrige": r"""
For two assets, $\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2 w_1 w_2 \rho\, \sigma_1 \sigma_2$.
As soon as $\rho < 1$, the portfolio's volatility is below the weighted average of the volatilities.
With many assets, specific risk disappears and only market (systematic) risk remains.
"""},

    # ---------- Technical: macro ----------
    {"id": "ent-m01", "type": "Technical", "metiers": ["All"],
     "question": "The central bank raises rates more than expected. What happens in markets?",
     "corrige": r"""
Walk through the mechanism, asset class by asset class:
- **short-term rates** up (they reflect expected monetary policy); the **curve** often flattens;
- the **currency** appreciates (more attractive yield);
- **equities** fall (heavier discounting, lower expected growth), especially growth stocks;
- **credit**: spreads widen; implied **volatility** rises.

Finish with the nuance: everything depends on what was **already priced in** and on the message about what
comes next (*forward guidance*).
"""},
    {"id": "ent-m02", "type": "Technical", "metiers": ["Trading", "Asset management", "Sales"],
     "question": "What is breakeven inflation and what is it used for?",
     "corrige": r"""
It is the gap between the yield of a nominal government bond and that of an inflation-linked bond of the same
maturity: $\text{breakeven} \approx y_{nominal} - y_{real}$. It is the average inflation that would make the two
investments equivalent, so a measure of the **market's inflation expectations** (with risk and liquidity
premia). An investor who thinks realised inflation will exceed the breakeven buys the inflation-linked bond
rather than the nominal one.
"""},
    {"id": "ent-r01", "type": "Technical", "metiers": ["Trading", "Quant"],
     "question": "How do you backtest a VaR model?",
     "corrige": r"""
Compare each day's VaR from the day before with the realised P&L and count the **exceptions**. For a 99% VaR
over 250 days, you expect $2.5$. The Basel framework: green (0 to 4), amber (5 to 9), red (10 and more).
Also check that the exceptions are **independent** (not clustered during crises); otherwise the model reacts
too slowly to changes in volatility.
"""},

    # ---------- Technical: quant ----------
    {"id": "ent-q01", "type": "Technical", "metiers": ["Quant"],
     "question": "How do you check that a trading strategy is not overfitted?",
     "corrige": r"""
- Separate **in-sample / out-of-sample** (or rolling validation, *walk-forward*) and only look at the test set once.
- Limit the number of parameters and variants tested; the more you test, the more a good result may be luck.
- Include **transaction costs**, slippage and liquidity constraints.
- Test **robustness**: small parameter changes, other periods, other markets.
- Be wary of a very high Sharpe ratio with no economic explanation.
"""},
    {"id": "ent-q02", "type": "Technical", "metiers": ["Quant"],
     "question": "What is a Brownian motion? What is E[W_t²]?",
     "corrige": r"""
A process $W$ with $W_0 = 0$, continuous paths, **independent** and **Gaussian** increments:
$W_t - W_s \sim \mathcal{N}(0, t - s)$. So $\mathbb{E}[W_t] = 0$ and
$\mathbb{E}[W_t^2] = \mathrm{Var}(W_t) = t$. By Itô's lemma, $d(W_t^2) = 2W_t\,dW_t + dt$:
the $dt$ term comes from the quadratic variation $(dW_t)^2 = dt$.
"""},
    {"id": "ent-q03", "type": "Technical", "metiers": ["Quant"],
     "question": "How do you price an option by Monte Carlo, and how do you reduce the estimator's variance?",
     "corrige": r"""
Simulate $N$ paths of the underlying under the **risk-neutral** probability
(e.g. $S_T = S_0 \exp\big((r - \tfrac12\sigma^2)T + \sigma\sqrt T\, Z\big)$), compute each payoff, average and
discount. The standard error decreases as $1/\sqrt N$. Variance reduction: **antithetic variables** ($Z$ and
$-Z$), a **control variate** (a similar product with a known price, e.g. the underlying or a European option),
importance sampling.
"""},
    {"id": "ent-t11", "type": "Technical", "metiers": ["Structuring", "Trading", "Quant"],
     "question": "With a worst-of call, are you long or short correlation?",
     "corrige": r"""
**Short answer: the buyer of a worst-of call is long correlation.**

**The product.** A worst-of call is written on the **worst performer** of a basket:
$\text{payoff} = \max\big(\min_i \tfrac{S_T^i}{S_0^i} - K,\ 0\big)$. To make money, **every** stock has to rise.

**The reasoning.**
- **High correlation**: the stocks move together and the worst one stays close to the others. The worst-of call looks
  like a call on a single stock: it is expensive.
- **Low correlation**: the stocks disperse and there is almost always a laggard dragging the payoff down. The call is
  worth less.
- The price **rises with correlation**: the buyer is **long correlation**, the seller (often the bank) is short.

**Orders of magnitude.** At correlation 1 (and equal volatilities), it is worth the vanilla call on one stock. That is
its maximum value. The lower the correlation, the cheaper it gets: this is why these calls fund high-participation
products.

**Compare (often the follow-up question):**

| Option | Correlation exposure |
|---|---|
| Worst-of call | **Long** |
| Worst-of put | **Short**: a single stock falling is enough, which is more likely when correlation is low |
| Best-of call | **Short**: the more the stocks disperse, the higher the best one goes |
| Basket call | **Long**: correlation increases the basket's volatility |

**Link with worst-of autocalls.** There the investor is **short a worst-of put**. So the investor is **long
correlation** and the bank is **short correlation**: this is why equity exotics desks carry significant correlation risk.

**To stand out in the interview:** point out that a fall in correlation rarely happens on its own. In a crash,
correlations **rise**, which helps the worst-of call holder but pushes the stocks down.
"""},
]


# ---------------------------------------------------------------- Thèmes et questions supplémentaires
THEMES = ['Behavioural', 'Derivatives and linear products', 'Options and pricing', 'Option strategies', 'Volatility and Greeks', 'Rates and bonds', 'Structured products', 'Markets, macro and news', 'Risk and regulation', 'Asset management', 'Quant and programming']
_THEME_EXISTANTES = {'ent-b01': 0, 'ent-b02': 0, 'ent-b03': 0, 'ent-b04': 0, 'ent-b05': 0, 'ent-b06': 0, 'ent-b07': 0, 'ent-t01': 1, 'ent-t02': 2, 'ent-t03': 4, 'ent-t04': 2, 'ent-t05': 6, 'ent-t06': 6, 'ent-t07': 5, 'ent-t08': 8, 'ent-t09': 9, 'ent-t10': 9, 'ent-m01': 7, 'ent-m02': 5, 'ent-r01': 8, 'ent-q01': 10, 'ent-q02': 10, 'ent-q03': 10, 'ent-t11': 6}
for _q in QUESTIONS:
    _q["theme"] = THEMES[_THEME_EXISTANTES[_q["id"]]]

from contenu.en.entretiens_suite import QUESTIONS_SUITE as _SUITE  # noqa: E402  (questions tirées du document d'entretiens)

for _q in _SUITE:
    QUESTIONS.append(dict(_q, theme=THEMES[_q["theme"]]))
