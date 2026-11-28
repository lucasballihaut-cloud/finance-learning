"""Module: Derivatives — overview, pricing, futures, swaps, risks and case studies."""

MODULE = {
    "id": "derives",
    "titre": "Derivatives",
    "icone": "🔀",
    "statut": "complet",
    "resume": "The four families of derivatives, no-arbitrage and cost of carry, futures and margins, "
              "optimal hedging, swaps (IRS, cross-currency, OIS, CDS), regulation, xVA and hedging case studies.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "der-c1",
            "titre": "1. An overview of derivatives",
            "contenu": r"""
A **derivative** is a contract whose value **depends on** (derives from) the price of another asset, the
**underlying**: a stock, an index, a rate, a currency, a commodity, credit, volatility…

### The four main families

| Family | How it works | Profile | Examples |
|---|---|---|---|
| **Forwards and futures** | Firm commitment to buy / sell at a future date at a fixed price | **Linear** | Index future, FX forward |
| **Swaps** | Exchange of future cash flows | Linear | Interest rate swap, cross-currency swap, TRS |
| **Options** | A **right** (not an obligation) to buy / sell | **Non-linear** (asymmetric) | Calls, puts, exotic options |
| **Credit derivatives** | Transfer of default risk | Non-linear (jump at default) | CDS, iTraxx / CDX indices |

**Firm vs optional commitment**: a forward binds both parties; an option only binds the seller. That is
why an option costs money (a **premium**), whereas a forward or a swap costs nothing at inception (if
struck at the market price).

### Exchange-traded or OTC

- **Exchanges** (Eurex, CME, Euronext): standardised contracts, a clearing house, daily margin calls.
- **Over the counter (OTC)**: contracts negotiated between two parties, tailor-made. The vast majority of
  global **notional** is OTC, and it is mostly **interest rate derivatives**.

Careful: the **notional** (the reference amount, often huge) does not measure risk. The market value of a
swap is a small fraction of its notional.

### The three uses

1. **Hedging**: reducing an existing risk (an exporter sells dollars forward).
2. **Speculation**: taking a position with **leverage**, since a derivative needs little capital.
3. **Arbitrage**: exploiting a price gap between a derivative and its replication.

### Who uses derivatives?

Corporates (FX, rates, commodities), banks (asset-liability management, market making), insurers and
pension funds (hedging long-dated rates, LDI), asset managers (hedging, quick exposure), hedge funds
(speculation, arbitrage), governments and central banks (debt and FX management).
""",
            "points_cles": [
                "Four families: forwards/futures, swaps, options, credit derivatives.",
                "Firm (linear, free at inception) vs optional (asymmetric, premium).",
                "Notional ≠ risk; most notional is OTC and in rates.",
                "Uses: hedging, speculation, arbitrage.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "der-c2",
            "titre": "2. Pricing principles",
            "contenu": r"""
### No arbitrage

Two strategies that give the **same cash flows in every scenario** must have the **same price today**.
This is the foundation of all derivatives valuation.

### Replication

You value a derivative by building a **portfolio of simple assets** (the underlying, borrowing, lending)
that exactly reproduces its cash flows. Examples:
- a forward is replicated by buying the underlying with borrowed money (cash-and-carry);
- an interest rate swap is replicated by a fixed-rate bond and a floating-rate bond;
- an option is replicated **dynamically** with the underlying (delta hedging).

### Risk-neutral probability

Since the derivative can be replicated, investors' preferences do not matter: you can value it **as if**
everyone were risk-neutral, i.e. by discounting at the risk-free rate the expectation of its cash flows
under a probability $\mathbb{Q}$ in which every asset earns the risk-free rate on average:

$$
V_0 = e^{-rT}\, \mathbb{E}^{\mathbb{Q}}\left[\text{payoff}\right]
$$

### Cost of carry

The forward price equals the spot plus what it costs, minus what it earns, to hold the asset until maturity:

| Underlying | Forward price | What goes into the carry |
|---|---|---|
| Stock / index | $S\, e^{(r - q)T}$ | Funding $r$, dividends $q$ |
| Currency | $S\, e^{(r_{quote} - r_{base})T}$ | Rate differential |
| Commodity | $S\, e^{(r + u - y)T}$ | Funding, storage $u$, *convenience yield* $y$ |
| Bond | (price + accrued coupon) − PV of coupons, compounded at rate $r$ | Funding against coupons |

A **forward** was worth zero at inception. Later, its value to the buyer becomes:

$$
V_t = (F_t - K)\, e^{-r(T - t)}
$$

where $K$ is the price set at the start and $F_t$ the current forward price.

### Forward and future: the same price?

With deterministic rates, yes. With random rates correlated with the underlying, the daily settlement of
futures creates a small gap: the **convexity adjustment**, which matters for long-dated interest rate futures.
""",
            "points_cles": [
                "No arbitrage: same cash flows ⇒ same price.",
                "Static (forward, swap) or dynamic (option) replication.",
                "Risk-neutral valuation: V = e^(−rT)·E^Q[payoff].",
                "Forward = spot + cost of carry; later value (F_t − K)e^(−r(T−t)).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "der-c3",
            "titre": "3. Futures in practice: margins and hedging",
            "contenu": r"""
### How margining works

When opening a position, you post an **initial margin**. Every day, the clearing house credits or debits
the account with the gain or loss (**variation margin**). If the account falls below the **maintenance
margin**, you receive a **margin call** to bring it back to the initial margin.

Example: index future at $5{,}000$ points, multiplier €$10$ per point, i.e. a notional of €$50{,}000$.
Initial margin €$3{,}000$, maintenance €$2{,}500$.

| Day | Index | Gain / loss | Account balance | Action |
|---|---|---|---|---|
| 0 | 5,000 | — | €3,000 | Opening |
| 1 | 4,960 | −€400 | €2,600 | Nothing (above 2,500) |
| 2 | 4,900 | −€600 | €2,000 | Margin call of **€1,000** to get back to €3,000 |

**Leverage** is significant: €$3{,}000$ of margin gives exposure to €$50{,}000$ of notional. A $6\%$ fall
in the index wipes out the equivalent of the whole initial margin.

### Hedging with futures: the optimal ratio

When the future is not on exactly the asset being hedged (e.g. hedging jet fuel with an oil future),
**basis risk** remains. The **minimum-variance hedge ratio**:

$$
h^* = \rho\, \frac{\sigma_S}{\sigma_F}
\qquad
N^* = h^* \times \frac{\text{quantity to hedge}}{\text{contract size}}
$$

with $\rho$ the correlation between changes in the price being hedged ($\sigma_S$) and the future ($\sigma_F$).

Example: an airline will buy $2$ million gallons of jet fuel; $\rho = 0.9$, $\sigma_S = 3\%$,
$\sigma_F = 4\%$; contract of $42{,}000$ gallons:
$h^* = 0.9 \times 3/4 = 0.675$, $N^* = 0.675 \times 2{,}000{,}000 / 42{,}000 \approx 32$ contracts.

### Hedging an equity portfolio

To bring a portfolio's beta from $\beta$ to $\beta^*$:
$N = (\beta^* - \beta)\, \dfrac{V}{\text{contract value}}$ (negative = sell futures).

### Rolling

Futures expire: to keep a long-term hedge, you **roll** (close the expiring contract and open the next one),
paying or receiving the difference between the two maturities.
""",
            "points_cles": [
                "Initial margin, daily variation margin, margin call back to the initial level.",
                "Leverage: little margin for a large notional.",
                "h* = ρ·σ_S/σ_F; N* = h* × quantity / contract size.",
                "Imperfect hedge: basis risk.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "der-c4",
            "titre": "4. Swaps: rates, currencies, credit, total return",
            "contenu": r"""
### Valuing an interest rate swap after inception

A **receive-fixed** swap is worth: (value of the fixed leg) − (value of the floating leg).
- The **fixed leg** is valued like a fixed-rate bond (coupons + notional, notionally exchanged).
- The **floating leg**, right after a fixing date, is worth **par** (the notional), because its coupons
  will always be at the market rate.

Example: €$100$m swap, you receive $4\%$ a year, 3 years left, right after a fixing. Market zero-coupon
rate at $3\%$ for all maturities:

$$
V_{fixed} = 4\left(\frac{1}{1.03} + \frac{1}{1.03^2} + \frac{1}{1.03^3}\right) + \frac{100}{1.03^3} \approx 102.83
$$

The floating leg is worth $100$: the swap is worth about **€$+2.83$m** to the fixed receiver (they receive
$4\%$ while the market now only offers $3\%$).

### Other swaps to know

| Swap | What is exchanged | Use |
|---|---|---|
| **OIS** | Fixed against a compounded overnight rate (€STR, SOFR) | Reference risk-free discounting for collateralised derivatives |
| **Basis swap** | Two floating rates (e.g. 3-month Euribor against €STR) | Managing the spread between rate indices |
| **Cross-currency swap** | Interest **and notional** in two currencies, exchanged at the start and at the end | An issuer raises dollars and turns them into euros |
| **Total return swap** | An asset's total return against a funding rate | Exposure without holding the asset, financing |
| **CDS** | Periodic premium against compensation on default | Hedging or taking credit risk |
| **Variance swap** | Realised variance against a fixed variance | Pure exposure to volatility |
| **Inflation swap** | Fixed against realised inflation | Hedging indexed liabilities (pensions) |

### Cross-currency swap example

A European company issues USD $110$m of fixed-rate dollar bonds. With a cross-currency swap at an exchange
rate of $1.10$: it hands the USD $110$m to the bank and receives €$100$m at the start; during the swap's life,
the bank pays it dollar coupons (used to pay the bondholders) and it pays euro coupons; at maturity, it
returns €$100$m and gets USD $110$m back to repay the bond. Result: synthetic **euro** debt, with no FX risk.
""",
            "points_cles": [
                "Receiver swap = fixed leg (bond) − floating leg (≈ par at the fixing).",
                "OIS: the discounting reference for collateralised derivatives.",
                "Cross-currency swap: notionals exchanged at the start and the end.",
                "TRS, CDS, variance swap, inflation swap: one swap per risk.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "der-c5",
            "titre": "5. Options within the derivatives family",
            "contenu": r"""
Options have their own full module (**🧮 Options and Black-Scholes**), and so do the products built from
them (**🧩 Structured products**). This chapter connects them and gives the overall map.

### What sets an option apart

- **Asymmetry**: the buyer has a right; the loss is limited to the premium.
- **Convexity**: the gain accelerates when the market moves the right way (positive gamma).
- **Volatility exposure**: it is the only product in the family that gives a direct position on
  volatility (vega).

### The map of options

| Family | Examples | Where you find them |
|---|---|---|
| Vanilla | European and American calls and puts | Hedging, strategies (spreads, straddles…) |
| Path-dependent | Barriers, Asians, lookbacks | Structured products, commodities |
| Digital | Cash-or-nothing, range accrual | Autocall coupons |
| Multi-asset | Worst-of, best-of, basket, spread options | Worst-of autocalls, energy (spark spread) |
| Rates | Caps, floors, swaptions | Debt hedging, life insurance |
| Volatility | VIX options, variance swaps | Volatility trading |

### Listed or OTC options

Standard options on indices and large stocks trade on exchanges; rates, FX and exotic options trade
mostly over the counter.

### The same Greeks everywhere

Delta, gamma, vega, theta and rho apply to all options. For hedging, you always think in terms of the
portfolio's **aggregate sensitivities**, whatever the family of derivative.
""",
            "points_cles": [
                "Option = asymmetry + convexity + volatility exposure.",
                "Vanilla, path-dependent, digital, multi-asset, rates, volatility.",
                "Details: Options and Structured products modules.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "der-c6",
            "titre": "6. Risks, regulation and xVA",
            "contenu": r"""
### The risks of a derivatives book

- **Market**: sensitivities (delta, vega, DV01…).
- **Counterparty**: on an OTC derivative, the counterparty may default while it owes us money.
- **Liquidity and funding**: margin calls to pay, sometimes suddenly.
- **Model**: an ill-suited or badly calibrated model gives a wrong price and a wrong hedge.
- **Operational**: booking, settlement and confirmation errors.

### The post-2008 reform

At the Pittsburgh G20 (2009), the major countries committed to:
1. **clear** standardised OTC derivatives through **central counterparties** (CCPs);
2. **report** all trades to *trade repositories*;
3. require more **capital** and **margin** on non-cleared derivatives.

Implementation: **Dodd-Frank** in the United States (2010), **EMIR** in Europe (2012), then the initial
margin rules for non-cleared derivatives (*UMR*), phased in from 2016 to 2022.

### The CSA and collateral

A **CSA** (an annex to the ISDA master agreement) governs the exchange of **collateral** between two
banks: the losing party posts the change in value every day. Collateral remunerated at the overnight rate
explains why collateralised derivatives are discounted on the **OIS** curve.

### xVA: valuation adjustments

The "risk-free" price of a derivative is corrected by several adjustments:

| Adjustment | What it measures |
|---|---|
| **CVA** | Cost of the **counterparty's** default risk |
| **DVA** | Accounting benefit from **our own** default risk |
| **FVA** | **Funding** cost of uncollateralised positions |
| **MVA** | Funding cost of **initial margin** |
| **KVA** | Cost of the regulatory **capital** tied up |

Banks' xVA desks manage these risks centrally. They are roles in high demand for quantitative profiles.
""",
            "points_cles": [
                "G20 2009: central clearing, reporting, margin and capital.",
                "EMIR (Europe), Dodd-Frank (United States).",
                "CSA: daily collateral ⇒ OIS discounting.",
                "xVA: CVA, DVA, FVA, MVA, KVA.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "der-c7",
            "titre": "7. Case studies: which derivative for which need?",
            "contenu": r"""
The typical interview question: "A client has this risk, what would you suggest?" Method: identify the
**risk**, choose between **firm** (lock in the price) and **optional** (get protection while keeping the
upside, against a premium), then quantify the scenarios.

### 1. A company with floating-rate debt

€$50$m of debt at €STR + $1\%$. It fears rising rates.
- **Firm**: a **pay-fixed** swap at, say, $2.5\%$. Total cost locked at $3.5\%$.
- **Optional**: buy a **cap** at $3\%$: cost capped at $4\%$ (plus the premium), but it benefits if rates fall.
- **In between**: a **collar** (buying the cap financed by selling a floor).

| €STR | Unhedged | With swap | With 3% cap (excl. premium) |
|---|---|---|---|
| 1% | 2% | 3.5% | 2% |
| 3% | 4% | 3.5% | 4% |
| 5% | 6% | 3.5% | 4% |

### 2. An airline and fuel prices

- **Firm**: buy oil futures or swaps (price locked, with basis risk).
- **Optional**: buy calls (price ceiling, premium to pay).
- **Collar**: buy a USD $90$ call financed by selling a USD $70$ put: the price paid stays between USD $70$ and
  USD $90$ a barrel, for a net premium close to zero.

### 3. An exporter who will receive dollars

- **Forward**: sell the dollars forward, euro amount locked in.
- **Option**: buy a USD put / EUR call: protection against a fall in the dollar, upside kept if it rises.

### 4. A portfolio manager who wants to protect an equity portfolio

- **Index puts** (insurance), or a **put spread** to reduce the premium (protection only between two levels).
- **Sell futures** if the goal is to cut exposure quickly without selling the stocks.
- **Index collar**: protection financed by giving up the upside beyond a certain level.

### 5. An insurer or pension fund with long-dated liabilities

Pension liabilities at $30$ years, sensitive to falling rates: long **receive-fixed swaps** or **receiver
swaptions** to increase asset duration (LDI strategy); inflation swaps if the liabilities are indexed.

### 6. An investor who wants exposure without buying

- Index **futures** (leverage, liquidity).
- A **TRS** on a stock or a basket (no capital tied up).
- A **call** to limit the loss to the premium.

### The three questions to always ask

1. Does the client want to **lock in** the price or keep the favourable **upside**?
2. Can they pay a **premium**? Will they give up part of the upside to finance it?
3. What **accounting treatment** and what **margin calls** can they live with?
""",
            "points_cles": [
                "Firm: price locked, free at inception. Optional: protection + upside, against a premium.",
                "Floating-rate debt: payer swap, cap or collar.",
                "Collar: protection financed by giving up part of the upside.",
                "LDI: long receiver swaps to hedge pension liabilities.",
            ],
        },
    ],
    "quiz": [
        {"id": "der-q01", "type": "qcm",
         "question": "Which of these products is non-linear?",
         "choix": ["An index future", "An interest rate swap", "A call option", "An FX forward"],
         "reponse": 2,
         "explication": "An option's payoff is asymmetric; forwards, futures and swaps are linear."},
        {"id": "der-q02", "type": "qcm",
         "question": "Why does a forward struck at the market price cost nothing at inception, while an option costs a premium?",
         "choix": ["Because forwards are always listed", "The forward binds both parties symmetrically; the option gives a right to only one",
                   "Because the option has a longer maturity", "It is an accounting convention"],
         "reponse": 1,
         "explication": "The option's asymmetric right has a value: the premium."},
        {"id": "der-q03", "type": "nombre",
         "question": r"Oil spot $80$, rate $4\%$, storage cost $2\%$, convenience yield $1\%$ (continuous), 1 year. Forward price? (2 decimals)",
         "reponse": 84.10, "tolerance": 0.02,
         "explication": r"$80\, e^{(0.04 + 0.02 - 0.01)} = 80\, e^{0.05} \approx 84.10$."},
        {"id": "der-q04", "type": "nombre",
         "question": r"You bought a forward at $K = 100$. Today the forward with the same maturity is at $106$, "
                     r"zero rates. Value of your position?",
         "reponse": 6, "tolerance": 0.001,
         "explication": r"$(F_t - K)\,e^{-r(T-t)} = 106 - 100 = 6$."},
        {"id": "der-q05", "type": "nombre",
         "question": r"Future: initial margin €$3{,}000$, maintenance €$2{,}500$. After losses, the account is at €$2{,}000$. "
                     r"Amount of the margin call?",
         "reponse": 1000, "tolerance": 0.001,
         "explication": "You go back to the initial margin: 3,000 − 2,000 = €1,000."},
        {"id": "der-q06", "type": "nombre",
         "question": r"Optimal hedge ratio: $\rho = 0.9$, $\sigma_S = 3\%$, $\sigma_F = 4\%$. Value of $h^*$? (3 decimals)",
         "reponse": 0.675, "tolerance": 0.001,
         "explication": r"$0.9 \times 3 / 4 = 0.675$."},
        {"id": "der-q07", "type": "nombre",
         "question": r"With $h^* = 0.675$, $2{,}000{,}000$ gallons to hedge, contract of $42{,}000$ gallons. Number of contracts (rounded)?",
         "reponse": 32, "tolerance": 0.5,
         "explication": r"$0.675 \times 2{,}000{,}000 / 42{,}000 \approx 32.1$."},
        {"id": "der-q08", "type": "nombre",
         "question": r"€$100$m swap, you receive $4\%$ fixed, 3 years left, right after a fixing; zero-coupon rates "
                     r"at $3\%$ everywhere (annual). Swap value in €m (2 decimals)?",
         "reponse": 2.83, "tolerance": 0.02,
         "explication": r"Fixed leg $\approx 102.83$, floating leg $= 100$: €$+2.83$m."},
        {"id": "der-q09", "type": "qcm",
         "question": "What distinguishes a cross-currency swap from a standard interest rate swap?",
         "choix": ["It has no fixed leg", "The notionals, in two currencies, are exchanged at the start and at the end",
                   "It is always listed", "It does not depend on rates"],
         "reponse": 1,
         "explication": "It turns debt in one currency into synthetic debt in another."},
        {"id": "der-q10", "type": "qcm",
         "question": "Why are collateralised derivatives discounted on the OIS curve?",
         "choix": ["Historical convention", "Because the collateral earns the overnight rate",
                   "Because OIS is the highest rate", "To reduce CVA"],
         "reponse": 1,
         "explication": "The funding cost of a collateralised position is the rate paid on the collateral."},
        {"id": "der-q11", "type": "qcm",
         "question": "What does CVA measure?",
         "choix": ["The cost of regulatory capital", "The cost of the counterparty's default risk",
                   "The funding cost of initial margin", "Model risk"],
         "reponse": 1,
         "explication": "KVA = capital, MVA = initial margin, FVA = funding."},
        {"id": "der-q12", "type": "qcm",
         "question": "Which European regulation requires central clearing of standardised OTC derivatives?",
         "choix": ["MiFID", "EMIR", "Basel III", "Solvency II"],
         "reponse": 1,
         "explication": "EMIR (2012) in Europe, Dodd-Frank (2010) in the United States."},
        {"id": "der-q13", "type": "qcm",
         "question": "A company with floating-rate debt wants protection against rising rates while benefiting if they fall. What should you suggest?",
         "choix": ["A pay-fixed swap", "Buying a cap", "Selling a floor", "A receive-fixed swap"],
         "reponse": 1,
         "explication": "The cap limits the rate paid against a premium; the swap locks the rate and removes the gain if rates fall."},
        {"id": "der-q14", "type": "nombre",
         "question": r"Debt at €STR $+ 1\%$, hedged with a pay-fixed swap at $2.5\%$. If €STR rises to $5\%$, "
                     r"what is the total cost of the debt in %?",
         "reponse": 3.5, "tolerance": 0.001,
         "explication": r"The swap turns €STR into $2.5\%$: cost $2.5 + 1 = 3.5\%$ whatever €STR does."},
        {"id": "der-q15", "type": "qcm",
         "question": "An airline buys a 90 USD call and sells a 70 USD put on oil. What happens if oil falls to 50 USD?",
         "choix": ["It pays 50 USD", "It pays 70 USD: the put it sold forces it to buy at that level",
                   "It pays 90 USD", "It pays nothing"],
         "reponse": 1,
         "explication": "The collar sets a range: ceiling at 90 USD (call bought), floor at 70 USD (put sold)."},
        {"id": "der-q16", "type": "qcm",
         "question": "The notional of an interest rate swap measures…",
         "choix": ["its market value", "the reference amount used to compute the cash flows, not the risk",
                   "the maximum loss", "the margin to post"],
         "reponse": 1,
         "explication": "A swap's market value is only a small fraction of its notional."},
    ],
    "flashcards": [
        {"id": "der-f01", "recto": "The four families of derivatives", "verso": "Forwards/futures, swaps, options, credit derivatives."},
        {"id": "der-f02", "recto": "The three uses of derivatives", "verso": "Hedging, speculation (leverage), arbitrage."},
        {"id": "der-f03", "recto": "Risk-neutral valuation", "verso": r"$V_0 = e^{-rT}\,\mathbb{E}^{\mathbb{Q}}[\text{payoff}]$"},
        {"id": "der-f04", "recto": "Commodity forward", "verso": r"$F = S\,e^{(r + u - y)T}$ (storage $u$, convenience yield $y$)"},
        {"id": "der-f05", "recto": "Value of an existing forward", "verso": r"$(F_t - K)\,e^{-r(T - t)}$ for the buyer"},
        {"id": "der-f06", "recto": "Margin call", "verso": "Below the maintenance margin, you top up back to the initial margin."},
        {"id": "der-f07", "recto": "Minimum-variance hedge ratio", "verso": r"$h^* = \rho\,\sigma_S / \sigma_F$"},
        {"id": "der-f08", "recto": "Value of a receiver swap", "verso": "Fixed leg (bond) − floating leg (≈ par just after a fixing)."},
        {"id": "der-f09", "recto": "Cross-currency swap", "verso": "Exchange of interest and notionals in two currencies (at the start and the end)."},
        {"id": "der-f10", "recto": "Post-2008 reform (G20 2009)", "verso": "Central clearing, trade reporting, margin and capital: EMIR, Dodd-Frank."},
        {"id": "der-f11", "recto": "xVA", "verso": "CVA (counterparty), DVA (own default), FVA (funding), MVA (initial margin), KVA (capital)."},
        {"id": "der-f12", "recto": "Firm or optional?", "verso": "Firm: price locked, free at inception. Optional: protection + upside, against a premium."},
    ],
}
