"""Module: Equities — roles, financial analysis, valuation, portfolios, strategies, derivatives."""

MODULE = {
    "id": "actions",
    "titre": "Equities",
    "icone": "📊",
    "statut": "complet",
    "resume": "Equity roles, reading financial statements, multiples, DCF and WACC, CAPM and factors, portfolio "
              "construction, long/short and event-driven strategies, equity derivatives (delta one), pitching a stock.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "eq-c1",
            "titre": "1. The equity world: products and roles",
            "contenu": r"""
"Equity" covers everything to do with **shares**: ownership stakes in a company that entitle you to a
share of profits (dividends) and to vote at the general meeting. Shareholders are paid **after** all
creditors: they bear the highest risk, so they demand the highest return.

### Equity roles in an investment bank

| Role | What they do | Typical interview questions |
|---|---|---|
| **ECM** (*Equity Capital Markets*) | IPOs, capital increases, block trades | Why does a company go public? What is an IPO discount? |
| **Equity research** (sell-side analyst) | Analyse companies in a sector, build financial models, issue ratings (buy / hold / sell) and price targets | Value this company. Pitch me a stock. |
| **Equity sales** | Relationship with institutional investors: ideas, research summaries, flow | What is your idea right now? |
| **Cash equity trading** | Execute client orders in shares, market making, program trading (baskets) | How do you execute a large order without moving the price? |
| **Delta one** | Products with a delta of 1: index futures, total return swaps, ETFs, dividend futures | How do you price an index future? |
| **Equity derivatives (flow / exotics)** | Options on stocks and indices, structured products | Greeks, skew, autocalls |
| **Prime brokerage** | Services to hedge funds: financing, securities lending, clearing | What is short selling? |

### On the buy side

- **Equity portfolio manager** (*long only*): picks stocks to beat a benchmark index.
- **Long/short hedge fund**: buys stocks it considers undervalued and short-sells those it considers
  overvalued.
- **Quantitative investing**: systematic selection using factors (value, momentum, quality…).
- **Passive investing**: replicates an index at the lowest cost (index funds, ETFs).

### The main families of stocks

- **Growth**: fast-growing earnings, high multiples, very sensitive to interest rates.
- **Value**: low multiples, mature or discounted companies.
- **Cyclicals** (autos, industrials, materials, banks): follow the business cycle.
- **Defensives** (healthcare, consumer staples, utilities): hold up better in recessions.
""",
            "points_cles": [
                "Shareholders are paid last: highest risk and highest expected return.",
                "ECM, research, sales, cash trading, delta one, derivatives, prime brokerage.",
                "Growth vs value; cyclicals vs defensives.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "eq-c2",
            "titre": "2. Reading a company's accounts",
            "contenu": r"""
Three statements, linked together.

### The income statement (P&L)

| Line | Calculation | Key point |
|---|---|---|
| Revenue | Sales for the period | "Organic" growth = excluding acquisitions and currency effects |
| **EBITDA** | Earnings before interest, taxes, depreciation and amortisation | Proxy for "cash" operating profitability; basis of EV/EBITDA multiples |
| **EBIT** (operating profit) | EBITDA − depreciation and amortisation | Profitability of the business |
| Net income | EBIT − interest − taxes | Belongs to shareholders |
| **EPS** | Net income / number of shares | Basis of the P/E |

### The balance sheet

$$
\text{Assets} = \text{Equity} + \text{Liabilities}
$$

Assets include fixed assets, inventories, trade receivables and cash. **Net debt** = financial debt − cash.

### The cash flow statement

It separates **operating**, **investing** (including capital expenditure, or *capex*) and **financing**
cash flows (debt, dividends, share buybacks). **Free cash flow** measures the cash actually available:

$$
FCF \approx EBITDA - \text{taxes} - \text{capex} - \Delta WC
$$

where **working capital** (WC) = inventories + trade receivables − trade payables. A growing company
"consumes" working capital.

### Key ratios

- **EBITDA margin** = EBITDA / revenue.
- **ROE** (return on equity) = net income / equity. DuPont decomposition:

$$
ROE = \underbrace{\frac{\text{Net income}}{\text{Revenue}}}_{\text{margin}} \times \underbrace{\frac{\text{Revenue}}{\text{Assets}}}_{\text{turnover}} \times \underbrace{\frac{\text{Assets}}{\text{Equity}}}_{\text{leverage}}
$$

- **ROCE** = after-tax EBIT / capital employed: value is created if ROCE > cost of capital.
- **Leverage** = net debt / EBITDA: above roughly 3 to 4x, a company is seen as highly indebted
  (the threshold depends on the sector).

Example: net margin $10\%$, turnover $0.8$, leverage $2.5$: $ROE = 10\% \times 0.8 \times 2.5 = 20\%$.
""",
            "points_cles": [
                "EBITDA → EBIT → net income → EPS.",
                "Net debt = financial debt − cash.",
                "FCF ≈ EBITDA − taxes − capex − ΔWC.",
                "DuPont: ROE = margin × turnover × leverage.",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "eq-c3",
            "titre": "3. Valuation with multiples",
            "contenu": r"""
### Equity value and enterprise value

- **Market capitalisation** = share price × number of shares: the value of the **equity**.
- **Enterprise value (EV)**: the value of the whole business, for all providers of capital:

$$
EV = \text{market cap} + \text{net debt} \ (+ \text{minority interests} + \text{pension provisions}\ldots)
$$

Consistency rule: a metric **before interest** (revenue, EBITDA, EBIT) is compared with **EV**; a metric
**after interest** (net income, EPS) is compared with **market cap**.

### Common multiples

| Multiple | Formula | Use |
|---|---|---|
| **P/E** | Price / EPS | The best known; depends on capital structure |
| **EV / EBITDA** | EV / EBITDA | Compares companies with different debt levels |
| **EV / Sales** | EV / revenue | Companies not yet profitable (young tech) |
| **P / B** (price-to-book) | Market cap / equity | Banks and insurers |
| **Dividend yield** | Dividend / price | Income stocks |
| **PEG** | P/E / EPS growth (in %) | P/E adjusted for growth |

The **earnings yield** is the inverse of the P/E: a P/E of 20 corresponds to $5\%$.

### Example: valuation by comparables

Target company: EBITDA €$100$m, net debt €$150$m, $50$ million shares. Listed peers trade on average at
$9$x EBITDA.

1. Implied EV $= 9 \times 100 = 900$ €m.
2. Equity value $= 900 - 150 = 750$ €m.
3. Value per share $= 750 / 50 = 15$ €.

If the stock trades at $12$ €, it looks **undervalued** by $20\%$… provided the peers really are
comparable (growth, margins, risk, size, country).

### Limitations

- A multiple sums up many implicit assumptions (growth, risk).
- It depends on the market: if the whole sector is expensive, the target will look expensive too.
- **Precedent transactions** (prices paid in takeovers) include a **control premium** and are therefore
  usually higher than trading multiples.
""",
            "points_cles": [
                "EV = market cap + net debt (+ minorities…).",
                "Before interest ↔ EV; after interest ↔ market cap.",
                "Comparables: implied EV → − net debt → ÷ number of shares.",
                "P/E of 20 = earnings yield of 5%.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "eq-c4",
            "titre": "4. DCF and the cost of capital",
            "widget": "dcf",
            "contenu": r"""
A **DCF** (*discounted cash flow*) values a company as the present value of its future cash flows. It is
the reference "intrinsic" method and the one most often asked about in interviews.

### Step 1: project free cash flows

You usually project 5 to 10 years of **free cash flow to the firm** (before interest payments, so
belonging to all providers of capital).

### Step 2: the discount rate, WACC

The **weighted average cost of capital** combines the cost of equity $k_e$ and the after-tax cost of debt
$k_d$ (interest is tax-deductible):

$$
WACC = \frac{E}{E + D}\, k_e + \frac{D}{E + D}\, k_d\, (1 - t)
$$

The cost of equity usually comes from the **CAPM** (chapter 5): $k_e = r_f + \beta\,(\text{market risk premium})$.

Example: $E = 600$, $D = 400$, $k_e = 9\%$, $k_d = 5\%$, tax $25\%$:
$WACC = 0.6 \times 9\% + 0.4 \times 5\% \times 0.75 = 5.4\% + 1.5\% = 6.9\%$.

### Step 3: terminal value

Beyond the explicit horizon, you assume a perpetual growth rate $g$ (often 1.5 to 2.5%, no more than the
long-term nominal growth of the economy):

$$
TV_n = \frac{FCF_{n+1}}{WACC - g} = \frac{FCF_n\,(1 + g)}{WACC - g}
$$

Example: $FCF_5 = 60$, $g = 2\%$, $WACC = 8\%$: $TV_5 = 60 \times 1.02 / 0.06 = 1{,}020$.

### Step 4: discount and get to a share price

$$
EV = \sum_{t=1}^{n} \frac{FCF_t}{(1 + WACC)^t} + \frac{TV_n}{(1 + WACC)^n}
\qquad
\text{Value per share} = \frac{EV - \text{net debt}}{\text{number of shares}}
$$

Simplest case: next year's FCF $50$, perpetual growth $2\%$, WACC $7\%$:
$EV = 50 / (0.07 - 0.02) = 1{,}000$.

### Classic pitfalls

- The terminal value often accounts for **60 to 80%** of EV: the result is very sensitive to $g$ and WACC.
  Always show a **sensitivity table** (WACC in rows, $g$ in columns).
- If $g$ approaches WACC, the value blows up: an inconsistent assumption.
- Consistency: FCF to the firm ↔ WACC ↔ EV; FCF to equity ↔ $k_e$ ↔ equity value.
""",
            "points_cles": [
                "WACC = E/(E+D)·kₑ + D/(E+D)·k_d·(1 − t).",
                "TV = FCF·(1 + g)/(WACC − g).",
                "EV − net debt = equity value; ÷ shares = value per share.",
                "TV is often 60 to 80% of EV: always show a sensitivity table.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "eq-c5",
            "titre": "5. Risk and return: CAPM, beta and factors",
            "contenu": r"""
### The CAPM

Only **non-diversifiable** risk (market risk) is rewarded. A stock's expected return depends on its **beta**:

$$
\mathbb{E}[R_i] = r_f + \beta_i\,\big(\mathbb{E}[R_m] - r_f\big)
\qquad
\beta_i = \frac{\mathrm{Cov}(R_i, R_m)}{\mathrm{Var}(R_m)}
$$

Example: $r_f = 3\%$, $\beta = 1.2$, market risk premium $5\%$:
$\mathbb{E}[R] = 3\% + 1.2 \times 5\% = 9\%$.

- $\beta > 1$: the stock amplifies market moves (cyclicals, technology).
- $\beta < 1$: it dampens them (defensives).
- **Alpha** is the return above what the CAPM predicts: it is what an active manager is looking for.

### Beta and financial leverage

The more indebted a company, the riskier its shares. Hamada's formula (risk-free debt):

$$
\beta_{levered} = \beta_{unlevered} \times \left(1 + (1 - t)\frac{D}{E}\right)
$$

It is used to transfer peers' betas to a company with a different capital structure.

### Factors

The CAPM does a poor job of explaining some return differences. **Multi-factor** models add:

| Factor | Idea | Example model |
|---|---|---|
| **Size** (SMB) | Small caps have historically returned more | Fama-French 3-factor |
| **Value** (HML) | So have cheaply valued stocks (low P/B) | Fama-French 3-factor |
| **Momentum** | Stocks that have risen often keep rising in the short term | Carhart 4-factor |
| **Quality / profitability** | Profitable, low-debt companies | Fama-French 5-factor |
| **Low volatility** | Low-volatility stocks have high risk-adjusted returns | — |

Quant funds and "smart beta" ETFs exploit these factors. Factor premia vary a lot over time and can
disappear for long periods.
""",
            "points_cles": [
                "CAPM: E[R] = r_f + β(E[R_m] − r_f).",
                "β = Cov(R_i, R_m)/Var(R_m); alpha = unexplained outperformance.",
                "Hamada: debt increases equity beta.",
                "Factors: size, value, momentum, quality, low volatility.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "eq-c6",
            "titre": "6. Building an equity portfolio",
            "contenu": r"""
### Markowitz: diversifying efficiently

For a portfolio with weights $w$ and covariance matrix $\Sigma$:

$$
\mathbb{E}[R_p] = \sum_i w_i\, \mathbb{E}[R_i]
\qquad
\sigma_p^2 = w^\top \Sigma\, w
$$

The **efficient frontier** contains the portfolios offering the highest expected return for each level of
risk. Once a risk-free asset is added, the best risky portfolio is the one that maximises the **Sharpe
ratio** (the tangency portfolio).

**Minimum-variance portfolio of two uncorrelated assets**:

$$
w_1 = \frac{\sigma_2^2}{\sigma_1^2 + \sigma_2^2}
$$

Example: $\sigma_1 = 20\%$, $\sigma_2 = 10\%$: $w_1 = 0.01 / 0.05 = 20\%$ in the more volatile asset,
$80\%$ in the other.

**Practical limits**: expected returns are very poorly estimated, and optimisation amplifies the errors
(extreme portfolios). Hence weight constraints, robust approaches, *risk parity* or the
**Black-Litterman** model (which starts from market weights and blends in views).

### Active or passive management

| | Active | Passive |
|---|---|---|
| Goal | Beat the index | Replicate it |
| Fees | Higher | Very low |
| Metrics | Alpha, information ratio, tracking error | Minimal tracking error |
| Risk | Underperforming | Following the index down |

### Index weighting

- **Market cap** (S&P 500, CAC 40): the largest companies weigh the most; can be concentrated in a few names.
- **Price** (Dow Jones, Nikkei 225): a stock with a high share price weighs more, whatever its size.
- **Equal weight**: every stock has the same weight, with regular rebalancing.

### Rebalancing and biases

A portfolio drifts with the markets: it is rebalanced periodically (which means selling what has gone up).
Behavioural biases to know: overconfidence, loss aversion (holding losers too long), home bias
(overweighting your own country).
""",
            "points_cles": [
                "σ²ₚ = wᵀΣw; efficient frontier; tangency portfolio = max Sharpe.",
                "Minimum variance, 2 uncorrelated assets: w₁ = σ₂²/(σ₁² + σ₂²).",
                "Expected returns are poorly estimated: constraints, Black-Litterman.",
                "Indices weighted by market cap, price, or equally weighted.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "eq-c7",
            "titre": "7. Equity strategies",
            "contenu": r"""
### Long/short and market neutral

A **long/short** fund buys stocks it considers undervalued and short-sells stocks it considers overvalued.
It is **market neutral** if its net market exposure (in beta) is zero: it only makes money on the
performance gap between its longs and its shorts.

Example: long €$10$m of stocks with beta $1.0$, short €$8$m of stocks with beta $1.25$. Beta exposure
$= 10 \times 1.0 - 8 \times 1.25 = 0$: market neutral despite a net amount of €$+2$m.

**Pair trading**: buy one stock and sell a very close competitor (same sector, same country) when the
valuation gap between the two moves away from its average, betting that it will revert.

### Event-driven

- **Merger arbitrage**: after a cash takeover bid at $50$ € per share is announced, the target trades at
  $48$ € because the deal may fail (competition authorities, financing). Buying at $48$ earns
  $2/48 \approx 4.2\%$ if the deal completes, but the stock may fall back towards $40$ € if it fails.
  The spread reflects the perceived probability of failure and the time remaining. For a share-for-share
  deal, you buy the target and sell the acquirer according to the exchange ratio.
- **Special situations**: spin-offs, restructurings, index inclusions (index funds have to buy).

### Factor and systematic strategies

- **Value**: buy stocks that are cheap on their multiples.
- **Momentum**: buy the winners of the last 12 months (excluding the last month), sell the losers.
- **Quality**, **low volatility**, multi-factor combinations.

### Income strategies

- **Covered call** (selling calls on stocks you own): extra income in exchange for giving up the upside.
- **Dividend capture**, dividend futures strategies.

### Scenarios for a market-neutral long/short portfolio

| Scenario | Longs | Shorts | Result |
|---|---|---|---|
| Market up 10%, neutral stock picking | +10% | −10% (loss on the shorts) | ≈ 0 |
| Market down 10%, neutral stock picking | −10% | +10% | ≈ 0 |
| Longs beat shorts by 5% | | | ≈ +5% on the long leg |
| *Short squeeze*: the shorted stocks jump | | Big loss | Loss, sometimes sudden |
""",
            "points_cles": [
                "Market neutral: zero beta exposure, not necessarily zero net amount.",
                "Merger arb: spread = perceived probability of failure + time.",
                "Momentum: winners of the last 12 months excluding the last month.",
                "The risk of a short: the short squeeze.",
            ],
        },
        # ------------------------------------------------------------------ 8
        {
            "id": "eq-c8",
            "titre": "8. Equity derivatives and delta one",
            "contenu": r"""
### Index futures

A standardised, cash-settled contract on an index (Euro Stoxx 50, S&P 500, CAC 40…). Theoretical price:

$$
F = S\, e^{(r - q)T}
$$

where $q$ is the expected dividend yield. Example: index at $5{,}000$, rate $3\%$, dividend yield $2\%$,
3 months: $F \approx 5{,}000 \times e^{0.01 \times 0.25} \approx 5{,}012.5$.

The gap between the future and the spot is called the **basis**. Traders run **cash-and-carry
arbitrage** when it moves away from its theoretical value.

### Dividend futures

A contract that pays the sum of the dividends paid by an index's constituents over a given year. Banks,
which sell a lot of autocalls, end up naturally **long dividends** through their hedges and sell them
on via these futures.

### Total return swaps (TRS)

One party receives the **total return** of a stock or index (price change plus dividends) and pays a
funding rate plus a spread. The client gets the exposure without buying the stock (no capital tied up);
the bank hedges by holding the stock. Hedge funds use TRS for leverage and to short synthetically.

### ETFs

An exchange-traded fund that tracks an index. **Authorised participants** can **create** units (by
delivering the basket of shares) or **redeem** them (getting the shares back). This mechanism keeps the
ETF price very close to its net asset value: if the ETF trades above NAV, they create units and sell them;
if it trades below, they redeem. Replication is either **physical** (holding the shares) or
**synthetic** (via a swap).

### Equity options

See the Options module: index options are dominated by demand for **protective puts** (negative skew);
single-stock options are more expensive in volatility and sensitive to earnings announcements (implied vol
rises before and collapses after: the *vol crush*).

### The delta one desk

It manages delta-1 positions: futures, TRS, ETFs, securities lending and borrowing. Its main risks:
**funding**, **dividends**, **stock borrow cost** and execution. Margins are thin and volumes very large.
""",
            "points_cles": [
                "Index future: F = S·e^((r − q)T); basis = F − S.",
                "TRS: total return against funding, without buying the stock.",
                "ETF: creation/redemption by authorised participants.",
                "Vol crush: implied vol collapses after earnings.",
            ],
        },
        # ------------------------------------------------------------------ 9
        {
            "id": "eq-c9",
            "titre": "9. Pitching a stock in an interview",
            "contenu": r"""
"Pitch me a stock" is the most common equity question. Here is a 2-minute structure.

### 1. The recommendation, straight away

"I recommend **buying** company X, with a price target of $Y$ €, i.e. $+Z\%$ upside over 12 months."

### 2. One-sentence introduction

What the company does, its size, its competitive position.

### 3. The thesis: 2 or 3 arguments

- **Growth**: a buoyant market, rising market share.
- **Profitability**: improving margins, ROCE above the cost of capital.
- **Valuation**: it trades at a lower multiple than its peers or its own history, with no lasting reason.
- **Catalyst**: the event that will move the price towards your value (results, new product, share
  buyback, disposal of a business).

### 4. Valuation

One clear figure: "It trades at $8$x EBITDA against $11$x for its peers. Applying $10$x, I get $Y$ € per
share." If possible, cross-check with a DCF.

### 5. Risks

Two specific risks and what would invalidate the thesis: "If the margin falls below $X\%$, I would
revisit my recommendation."

### Preparation

- Pick a company you genuinely follow, ideally **not** one of the best known (everyone pitches the same
  tech giants).
- Know the key figures: revenue, margin, growth, net debt, multiple, share price.
- Prepare for follow-ups: "Who are its competitors?", "Why hasn't the market already seen this?",
  "If I asked you to short a stock, which one would you pick?"
- Also prepare a **short** idea: it is an excellent sign of maturity.

### Example outline

"I recommend buying a European industrial equipment maker, target $+25\%$. Its order book is growing
$15\%$ thanks to electrification, its EBIT margin is recovering from $10$ to $13\%$ as a restructuring
plan ends, and it trades at $9$x EBITDA against $12$x for its peers. The catalyst is the March investor
day, where it should present its margin targets. The risks: an industrial slowdown in Europe and
execution of the plan."
""",
            "points_cles": [
                "Recommendation and price target up front.",
                "Thesis: growth, profitability, valuation, catalyst.",
                "A quantified multiple versus peers.",
                "Two risks and what would invalidate the thesis.",
            ],
        },
    ],
    "quiz": [
        {"id": "eq-q01", "type": "nombre",
         "question": r"Market cap €$800$m, net debt €$200$m. Enterprise value in €m?",
         "reponse": 1000, "tolerance": 0.001,
         "explication": "EV = market cap + net debt = 800 + 200."},
        {"id": "eq-q02", "type": "nombre",
         "question": r"Same company (EV €$1{,}000$m), EBITDA €$125$m. EV/EBITDA multiple?",
         "reponse": 8, "tolerance": 0.001,
         "explication": "1,000 / 125 = 8x."},
        {"id": "eq-q03", "type": "nombre",
         "question": r"Share price $50$ €, earnings per share $2.5$ €. P/E?",
         "reponse": 20, "tolerance": 0.001,
         "explication": r"$50 / 2.5 = 20$ (earnings yield of $5\%$)."},
        {"id": "eq-q04", "type": "nombre",
         "question": r"Peers at $9$x EBITDA. Target: EBITDA €$100$m, net debt €$150$m, $50$ million shares. "
                     r"Value per share in €?",
         "reponse": 15, "tolerance": 0.001,
         "explication": r"EV $= 900$; equity $= 900 - 150 = 750$; $750 / 50 = 15$ €."},
        {"id": "eq-q05", "type": "qcm",
         "question": "Which metric should be compared with enterprise value (rather than market cap)?",
         "choix": ["Net income", "Earnings per share", "EBITDA", "The dividend"],
         "reponse": 2,
         "explication": "EBITDA is before interest: it belongs to all providers of capital, like EV."},
        {"id": "eq-q06", "type": "nombre",
         "question": r"$E = 600$, $D = 400$, $k_e = 9\%$, $k_d = 5\%$, tax $25\%$. WACC in % (1 decimal)?",
         "reponse": 6.9, "tolerance": 0.01,
         "explication": r"$0.6 \times 9 + 0.4 \times 5 \times 0.75 = 5.4 + 1.5 = 6.9\%$."},
        {"id": "eq-q07", "type": "nombre",
         "question": r"CAPM: $r_f = 3\%$, $\beta = 1.2$, market risk premium $5\%$. Cost of equity in %?",
         "reponse": 9, "tolerance": 0.001,
         "explication": r"$3 + 1.2 \times 5 = 9\%$."},
        {"id": "eq-q08", "type": "nombre",
         "question": r"Next year's FCF $50$, perpetual growth $2\%$, WACC $7\%$. Enterprise value?",
         "reponse": 1000, "tolerance": 0.001,
         "explication": r"$50 / (0.07 - 0.02) = 1{,}000$."},
        {"id": "eq-q09", "type": "nombre",
         "question": r"$FCF_5 = 60$, $g = 2\%$, WACC $8\%$. Terminal value in year 5?",
         "reponse": 1020, "tolerance": 0.5,
         "explication": r"$60 \times 1.02 / 0.06 = 1{,}020$."},
        {"id": "eq-q10", "type": "qcm",
         "question": "In a DCF, what happens if perpetual growth g gets close to WACC?",
         "choix": ["The value tends to zero", "The terminal value blows up: the assumption is inconsistent",
                   "Nothing, g has no effect", "WACC automatically falls"],
         "reponse": 1,
         "explication": "The denominator WACC − g tends to zero."},
        {"id": "eq-q11", "type": "nombre",
         "question": r"Net margin $10\%$, asset turnover $0.8$, leverage (assets / equity) $2.5$. ROE in %?",
         "reponse": 20, "tolerance": 0.001,
         "explication": r"DuPont: $10\% \times 0.8 \times 2.5 = 20\%$."},
        {"id": "eq-q12", "type": "qcm",
         "question": "A stock has a beta of 1.5. If the market falls 10%, on average it falls about…",
         "choix": ["5%", "10%", "15%", "1.5%"],
         "reponse": 2,
         "explication": "Beta measures how much market moves are amplified: 1.5 × 10%."},
        {"id": "eq-q13", "type": "nombre",
         "question": r"Two uncorrelated assets: $\sigma_1 = 20\%$, $\sigma_2 = 10\%$. Weight of asset 1 in the "
                     r"minimum-variance portfolio, in %?",
         "reponse": 20, "tolerance": 0.01,
         "explication": r"$w_1 = \sigma_2^2 / (\sigma_1^2 + \sigma_2^2) = 0.01 / 0.05 = 20\%$."},
        {"id": "eq-q14", "type": "nombre",
         "question": r"Long €$10$m of stocks with beta $1.0$. How many €m of stocks with beta $1.25$ must you short "
                     r"to be beta neutral?",
         "reponse": 8, "tolerance": 0.001,
         "explication": r"$10 \times 1.0 / 1.25 = 8$ €m."},
        {"id": "eq-q15", "type": "nombre",
         "question": r"Cash takeover bid at $50$ €, the target trades at $48$ €. Gain in % if the deal completes (1 decimal)?",
         "reponse": 4.2, "tolerance": 0.05,
         "explication": r"$2 / 48 \approx 4.2\%$."},
        {"id": "eq-q16", "type": "nombre",
         "question": r"Index at $5{,}000$, rate $3\%$, dividend yield $2\%$ (continuous), 3 months. Future price (1 decimal)?",
         "reponse": 5012.5, "tolerance": 0.2,
         "explication": r"$5{,}000 \times e^{(0.03 - 0.02) \times 0.25} \approx 5{,}012.5$."},
        {"id": "eq-q17", "type": "qcm",
         "question": "An ETF trades above its net asset value. What do authorised participants do?",
         "choix": ["They redeem units", "They create units by delivering the basket of shares, then sell them",
                   "They suspend trading", "Nothing"],
         "reponse": 1,
         "explication": "They buy the basket, deliver it for new units and sell those units at the higher price: the gap closes."},
        {"id": "eq-q18", "type": "qcm",
         "question": "What is a total return swap on a stock?",
         "choix": ["An exchange of two fixed rates", "You receive the stock's total return (price + dividends) against a funding rate",
                   "A dividend option", "An exchange of shares between two funds"],
         "reponse": 1,
         "explication": "It gives the economic exposure without holding the stock."},
        {"id": "eq-q19", "type": "qcm",
         "question": "As a company takes on more debt (all else equal), its equity beta…",
         "choix": ["falls", "rises", "does not change", "becomes negative"],
         "reponse": 1,
         "explication": r"Hamada: $\beta_L = \beta_U (1 + (1-t) D/E)$: leverage amplifies the shareholder's risk."},
        {"id": "eq-q20", "type": "qcm",
         "question": "Precedent transactions (takeovers) usually give multiples that are…",
         "choix": ["lower than trading multiples", "higher, because they include a control premium",
                   "identical", "unrelated to value"],
         "reponse": 1,
         "explication": "The buyer pays to take control and capture synergies."},
        {"id": "eq-q21", "type": "qcm",
         "question": "What does \"vol crush\" mean for a single-stock option?",
         "choix": ["A rise in vol before a merger", "The drop in implied vol right after earnings are released",
                   "Massive put selling", "The end of the skew"],
         "reponse": 1,
         "explication": "The uncertainty disappears with the announcement: an option buyer can lose even if the stock moves."},
    ],
    "flashcards": [
        {"id": "eq-f01", "recto": "Enterprise value", "verso": "Market cap + net debt (+ minorities, provisions…)."},
        {"id": "eq-f02", "recto": "EBITDA", "verso": "Earnings before interest, taxes, depreciation and amortisation."},
        {"id": "eq-f03", "recto": "Free cash flow", "verso": r"$\approx EBITDA - \text{taxes} - \text{capex} - \Delta WC$"},
        {"id": "eq-f04", "recto": "DuPont decomposition of ROE", "verso": "ROE = net margin × asset turnover × leverage."},
        {"id": "eq-f05", "recto": "Consistency rule for multiples", "verso": "Before-interest metric ↔ EV; after-interest ↔ market cap."},
        {"id": "eq-f06", "recto": "P/E and earnings yield", "verso": "P/E = price / EPS; earnings yield = 1 / P/E."},
        {"id": "eq-f07", "recto": "WACC", "verso": r"$\frac{E}{E+D} k_e + \frac{D}{E+D} k_d (1 - t)$"},
        {"id": "eq-f08", "recto": "Terminal value (Gordon)", "verso": r"$FCF_n (1 + g) / (WACC - g)$"},
        {"id": "eq-f09", "recto": "CAPM", "verso": r"$\mathbb{E}[R_i] = r_f + \beta_i(\mathbb{E}[R_m] - r_f)$"},
        {"id": "eq-f10", "recto": "Hamada formula", "verso": r"$\beta_L = \beta_U \left(1 + (1-t)\frac{D}{E}\right)$"},
        {"id": "eq-f11", "recto": "Fama-French factors (3)", "verso": "Market, size (SMB), value (HML)."},
        {"id": "eq-f12", "recto": "Market neutral", "verso": "Zero net beta exposure: you only earn the gap between longs and shorts."},
        {"id": "eq-f13", "recto": "Merger arbitrage", "verso": "Buy the target below the offer price; the spread reflects deal risk and time."},
        {"id": "eq-f14", "recto": "Price of an index future", "verso": r"$F = S\,e^{(r - q)T}$; basis = F − S."},
        {"id": "eq-f15", "recto": "Total return swap", "verso": "Receive a stock's price change + dividends against a funding rate."},
        {"id": "eq-f16", "recto": "Pitching a stock", "verso": "Rating + target, thesis (growth, profitability, valuation, catalyst), multiple, risks."},
    ],
}
