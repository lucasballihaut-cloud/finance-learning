"""Module: Risk management (credit, counterparty, liquidity, banking book rates, operational, regulation)."""

MODULE = {
    "id": "gestion_risques",
    "titre": "Risk management in banking",
    "icone": "🛡️",
    "statut": "complet",
    "resume": "Overview of risks, credit risk (PD, LGD, EAD, expected loss, IFRS 9), Basel capital (IRB, RWA), "
              "counterparty and netting, liquidity (LCR, NSFR), banking book interest rate risk (ALM), operational and "
              "model risk, regulation and capital ratios.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "gr-c1",
            "titre": "1. Overview of risks and organisation",
            "contenu": r"""
A bank makes money **by taking risks**, but chosen, measured and limited ones. Risk management means
**identifying**, **measuring**, **limiting** and **covering them with capital**.

### The main families

| Risk | Definition | Typical measures |
|---|---|---|
| **Market** | Loss from price changes (equities, rates, FX, commodities, volatility) | Sensitivities, VaR, Expected Shortfall, stress tests |
| **Credit** | Default or downgrade of a borrower | PD, LGD, EAD, expected loss, capital |
| **Counterparty** | Default of a derivatives counterparty while it owes us money | Exposure, PFE, CVA |
| **Liquidity** | Being unable to meet cash outflows, or to sell without a large discount | LCR, NSFR, liquidity gaps |
| **Banking book rates (ALM)** | Rate and maturity mismatch between assets and liabilities | Repricing gap, sensitivity of net interest income and economic value |
| **Operational** | Losses from failed processes, people or systems, or from external events | Loss database, scenarios, operational capital |
| **Model** | Error in a model's design, calibration or use | Independent validation, inventory, reserves |
| **Concentration** | Too much exposure to one name, sector or country | Limits, Herfindahl index |
| **Others** | Reputational, strategic, legal, climate | Qualitative monitoring, scenarios |

### Organisation: three lines of defence

1. **The front office** takes the risks and is primarily responsible for them.
2. **Control functions** (risk, compliance), independent, set limits and monitor them.
3. **Internal audit** checks that the whole system works.

The **chief risk officer** (CRO) reports to senior management and the board. The board sets the **risk
appetite**: how much the bank is prepared to lose, and in which scenarios. It is broken down into operational
**limits** (VaR per desk, exposure per counterparty, rate sensitivity…).

### Expected, unexpected and extreme loss

- **Expected loss** is a normal cost of doing business: it is **provisioned** and built into prices.
- **Unexpected loss** (beyond the average, up to a high quantile) is covered by **capital**.
- **Extreme losses** beyond that are explored with **stress tests**.
""",
            "points_cles": [
                "Market, credit, counterparty, liquidity, ALM, operational, model, concentration.",
                "Three lines of defence: front office, risk control, audit.",
                "Expected loss → provisions and pricing; unexpected loss → capital; extreme → stress tests.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "gr-c2",
            "titre": "2. Credit risk: PD, LGD, EAD and expected loss",
            "widget": "perte_attendue",
            "contenu": r"""
### The three parameters

| Parameter | Meaning | Example |
|---|---|---|
| **PD** (*probability of default*) | Probability that the borrower defaults within a year | 2% for a BB-rated company |
| **LGD** (*loss given default*) | Share of the exposure lost on default $= 1 - \text{recovery rate}$ | 45% for senior unsecured debt |
| **EAD** (*exposure at default*) | Amount exposed at the time of default | Loan balance, or drawn credit line |

$$
\text{Expected loss (EL)} = PD \times LGD \times EAD
$$

Example: €$1$m loan, $PD = 2\%$, $LGD = 45\%$: $EL = 0.02 \times 0.45 \times 1{,}000{,}000 = €9{,}000$.
This cost must be covered by the loan's **margin**, on top of the cost of capital and expenses.

### EAD of a credit line

A company often draws on its lines **just before** defaulting. A **credit conversion factor** (CCF) is applied to the
undrawn part:

$$
EAD = \text{drawn amount} + CCF \times \text{undrawn amount}
$$

A line of $100$, $60$ drawn, $CCF = 50\%$: $EAD = 60 + 0.5 \times 40 = 80$.

### Where do PD and LGD come from?

- External **ratings** (agencies) or internal ones (the bank's models); each rating maps to an average PD.
- **Statistical models**: logistic regression, scores (see the Machine learning module).
- **Market**: from the credit spread or CDS, $\lambda \approx s / (1 - R)$ (a *risk-neutral* probability, higher than the
  historical one because it includes a risk premium).
- LGD depends on the debt's **seniority** (senior, subordinated), **collateral** and the sector.

### Transition matrix

It gives the probability of moving from one rating to another within a year. A downgrade widens the spread and lowers
the price of the debt, even without default: this is **migration risk**.

### Accounting provisions (IFRS 9)

| Stage | Situation | Provision |
|---|---|---|
| **1** | No significant deterioration | **12-month** expected losses |
| **2** | Significant increase in credit risk | **Lifetime** expected losses |
| **3** | Credit-impaired (default) | Lifetime losses, interest computed on the net amount |

Moving from stage 1 to stage 2 can make provisions jump: this is why banks provision heavily at the start of a
recession.

### From one loan to a portfolio

For a portfolio, expected losses add up: $1{,}000$ loans of €$1$m with $PD = 1\%$ and $LGD = 40\%$ give
$EL = €4$m. But the **dispersion** around this average depends on **default correlation**: that is the subject of the
next chapter.
""",
            "points_cles": [
                "EL = PD × LGD × EAD; LGD = 1 − recovery rate.",
                "EAD of a line = drawn + CCF × undrawn.",
                "IFRS 9: 12 months (stage 1), lifetime (stages 2 and 3).",
                "Risk-neutral PD (market) > historical PD (risk premium).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "gr-c3",
            "titre": "3. Unexpected loss and regulatory capital",
            "widget": "capital_irb",
            "contenu": r"""
### Why correlation matters

If defaults were independent, the losses of a large portfolio would almost always be close to the average. In reality,
defaults come **in clusters** during recessions: the loss distribution has a **fat tail**. The **unexpected loss** is
the gap between a high quantile of losses and the expected loss:

$$
UL = \text{quantile}_{99.9\%}(\text{losses}) - EL
$$

### The Vasicek model (the basis of Basel)

Each borrower depends on a **common factor** (the economy) with a correlation $R$. In a "bad" 99.9% scenario, the
conditional probability of default is:

$$
PD_{99.9\%} = N\!\left(\frac{N^{-1}(PD) + \sqrt{R}\, N^{-1}(0.999)}{\sqrt{1 - R}}\right)
$$

### The Basel IRB formula (corporates)

$$
K = LGD \times \big(PD_{99.9\%} - PD\big) \times \text{maturity adjustment}
\qquad
RWA = 12.5 \times K \times EAD
$$

- $K$ is the capital to hold per euro of exposure (the expected loss is removed: it is provisioned);
- the correlation $R$ ranges from $24\%$ (good credits) to $12\%$ (high PDs);
- the factor $12.5 = 1 / 8\%$ turns capital into **risk-weighted assets** (RWA).

Reference example: $PD = 1\%$, $LGD = 45\%$, 2.5-year maturity: $K \approx 7.4\%$, risk weight $\approx 92\%$.
For €$10$m lent: RWA $\approx €9.2$m.

### The standardised approach

Banks without approved internal models apply **fixed risk weights** set by regulation according to the type of
exposure and the external rating (e.g. $20\%$ for an AAA to AA− corporate, $100\%$ for an unrated corporate, lower
weights for well-secured mortgages).

### The cost of capital in a loan's price

$$
\text{minimum margin} \approx \text{expected loss} + \text{funding cost} + \text{expenses} + \text{capital} \times (\text{required return} - \text{risk-free rate})
$$

This is the logic of **RAROC** (*risk-adjusted return on capital*): a loan creates value if its risk-adjusted return
exceeds the cost of capital.
""",
            "points_cles": [
                "UL = 99.9% quantile of losses − EL; covered by capital.",
                "Vasicek: conditional PD = N((N⁻¹(PD) + √R·N⁻¹(0.999)) / √(1 − R)).",
                "RWA = 12.5 × K × EAD; PD 1%, LGD 45% → risk weight ≈ 92%.",
                "RAROC: risk-adjusted return versus the cost of capital.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "gr-c4",
            "titre": "4. Counterparty risk: exposure, netting, collateral",
            "contenu": r"""
On a derivative, the exposure is not a fixed amount as with a loan: it depends on the contract's **market value**,
which changes every day and can change sign.

### Exposure and netting

The exposure to a counterparty is the **positive** value of what it owes us. With an **ISDA** master agreement,
contracts with the same counterparty can be **netted** on default:

$$
\text{without netting: } \sum_i \max(V_i, 0)
\qquad
\text{with netting: } \max\Big(\sum_i V_i,\ 0\Big)
$$

Example: three contracts worth $+10$, $-6$ and $+3$. Without netting, exposure $13$; with netting, $\max(7, 0) = 7$.

### Collateral

Under a **CSA**, the losing party posts collateral (variation margin). The residual exposure comes from the delay
between the last margin call and replacing the contract after a default (the **margin period of risk**, often
10 days), hence **initial margin**.

### Future exposure

- **EE** (*expected exposure*): average exposure on each future date;
- **PFE** (*potential future exposure*): a high quantile (95% or 99%) of future exposure, used for counterparty limits;
- typical profile: an interest rate swap has a "hump" exposure (it grows with uncertainty then shrinks as the
  remaining cash flows run off); a cross-currency swap has a rising exposure (final exchange of notionals).

### CVA

$$
CVA \approx LGD \times \sum_i EE(t_i) \times PD(t_{i-1}, t_i) \times DF(t_i)
$$

CVA is the cost of the counterparty's default risk, built into derivative prices. It moves with counterparties'
credit spreads: since Basel III, these moves also consume capital.

### Wrong-way risk

Exposure rises as the counterparty weakens: for example, buying CDS protection on a country from a bank in that same
country. It is one of the most dangerous risks, because exposure and default arrive together.

### Cases to know

- **Lehman Brothers (2008)**: thousands of derivative contracts to unwind, which led to widespread central clearing.
- **Archegos (2021)**: a family office built huge leveraged positions through total return swaps at several banks;
  when it defaulted, the banks that sold slowly lost billions (Credit Suisse, about USD 5.5 billion). Lesson:
  concentration and no global view of a client.
""",
            "points_cles": [
                "Exposure = positive value; netting: max(ΣV, 0) instead of Σmax(V, 0).",
                "Collateral: variation margin + initial margin (margin period of risk).",
                "EE, PFE (limits), CVA; wrong-way risk.",
                "Archegos 2021: leverage, concentration, fragmented view of a client.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "gr-c5",
            "titre": "5. Liquidity risk: LCR, NSFR and crises",
            "widget": "lcr",
            "contenu": r"""
A bank turns **short-term** deposits (withdrawable at any time) into **long-term** loans: this is **maturity
transformation**, useful to the economy but a source of fragility. If too many depositors withdraw at once, the bank
can fail even if it is solvent.

### The two Basel III ratios

$$
LCR = \frac{\text{high-quality liquid assets (HQLA)}}{\text{net cash outflows over 30 days of stress}} \ge 100\%
$$

- **HQLA**: central bank reserves, highly rated government bonds (level 1, no haircut), then other securities with
  haircuts (levels 2A and 2B).
- **Outflows**: each liability gets a run-off rate according to its stability (insured retail deposits: low;
  corporate or interbank deposits: high).
- **Inflows** are capped at $75\%$ of outflows.

Example: HQLA $120$, outflows $150$, inflows $60$: net outflows $= 150 - 60 = 90$, $LCR = 133\%$.

$$
NSFR = \frac{\text{available stable funding (ASF)}}{\text{required stable funding (RSF)}} \ge 100\%
$$

The NSFR checks, over one year, that long-term assets are funded by stable resources (capital, stable deposits,
long-term debt).

### Other tools

- **Liquidity gaps**: the difference between inflows and outflows by maturity bucket.
- **Liquidity stress tests** and a **contingency funding plan**.
- **Funds transfer pricing** (FTP): each business pays for the liquidity it consumes.

### Market liquidity

Exit cost of a position $\approx \tfrac12 \times \text{spread} \times \text{size}$, much more under stress. Positions
that are too large relative to traded volumes are illiquid.

### Crises to know

- **Northern Rock (2007)**: the first bank run in the UK in more than a century; the bank depended on market funding.
- **Silicon Valley Bank (March 2023)**: highly concentrated, uninsured deposits invested in long-dated bonds; rising
  rates create unrealised losses, and depositors withdraw tens of billions of dollars within hours.
""",
            "points_cles": [
                "LCR = HQLA / net outflows over 30 days ≥ 100% (inflows capped at 75%).",
                "NSFR = available / required stable funding ≥ 100%, 1-year horizon.",
                "Maturity transformation: useful but fragile (bank run).",
                "Northern Rock 2007, SVB 2023.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "gr-c6",
            "titre": "6. Banking book interest rate risk (ALM)",
            "widget": "duration_gap",
            "contenu": r"""
**Asset-liability management** (ALM) measures how a change in rates affects the bank, outside trading activities
(the *banking book*: loans, deposits, issued debt).

### The repricing gap and net interest income

Assets and liabilities are sorted by their **repricing** date (maturity for a fixed rate, next fixing for a floating
rate). Over a given horizon:

$$
\text{gap} = \text{repricing assets} - \text{repricing liabilities}
\qquad
\Delta \text{net interest income} \approx \text{gap} \times \Delta r
$$

Example: over one year, $400$ of assets and $500$ of liabilities reprice: gap $= -100$. A $1\%$ rise in rates cuts net
interest income by about $1$ (liabilities get more expensive before assets earn more).

### Economic value of equity: the duration gap

$$
\text{duration gap} = D_A - \frac{L}{A}\, D_L
\qquad
\Delta E \approx -\,\text{duration gap} \times A \times \frac{\Delta y}{1 + y}
$$

Example: assets of $100$ with duration $5$, liabilities of $90$ with duration $2$: gap $= 5 - 0.9 \times 2 = 3.2$. A
$1\%$ rise loses about $3.2$ of economic value, i.e. **a third** of equity ($10$). A bank that lends long and borrows
short **loses when rates rise** (the SVB case).

### Features of a bank balance sheet

- **Demand deposits**: contractually immediate, in practice stable; they are modelled with a behavioural maturity.
- **Prepayments** on mortgages when rates fall: an option sold to clients (negative convexity).
- **Hedging**: interest rate swaps (pay or receive fixed depending on the gap), caps and floors.

### Regulation

**Interest rate risk in the banking book** (IRRBB) is measured with regulatory shocks (parallel, slope, short rates).
A loss of economic value above $15\%$ of Tier 1 in one of these scenarios makes the bank an "outlier" that supervisors
watch closely.
""",
            "points_cles": [
                "Δ net interest income ≈ repricing gap × Δr.",
                "Duration gap = D_A − (L/A)·D_L; ΔE ≈ −gap × A × Δy/(1 + y).",
                "Lending long and borrowing short: a loss when rates rise.",
                "Demand deposits and prepayments: hidden options in the balance sheet.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "gr-c7",
            "titre": "7. Operational risk and model risk",
            "contenu": r"""
### Operational risk

Basel definition: the risk of loss resulting from **inadequate or failed internal processes, people and systems, or
from external events**. It includes legal risk. Seven event types: internal fraud, external fraud, employment practices,
clients and products (mis-selling, fines), damage to assets, business disruption and system failures, execution and
process management (booking errors).

### Measuring: frequency × severity

The **number** of incidents per year (frequency $\lambda$) and the **size** of each loss (severity, fat-tailed) are
modelled separately. The expected loss is:

$$
EL_{op} = \lambda \times \mathbb{E}[\text{severity}]
$$

Example: $20$ incidents a year with an average loss of €$50{,}000$: $EL = €1$m. But a few rare events (major fraud, a
fine) dominate the risk: hence **scenarios** and capital.

Regulatory operational capital is now computed with a **standardised approach** based on the size of the business (a
revenue indicator) and the bank's loss history.

### Famous cases

| Case | What happened | Lesson |
|---|---|---|
| **Barings (1995)** | A trader in Singapore hides losses on Japanese futures (about £827 million); the bank collapses | Separation of front and back office |
| **Société Générale (2008)** | Massive fraudulent positions on index futures, a loss of about €4.9 billion | Controls on positions and trade cancellations |
| **JPMorgan "London Whale" (2012)** | Huge positions on CDS indices, more than USD 6 billion of losses | Model risk (a modified VaR), limits bypassed |
| **Knight Capital (2012)** | Badly deployed trading software sends millions of orders: USD 440 million lost in 45 minutes | Control of software releases |

### Model risk

The risk of loss from a model that is **badly designed, badly calibrated or misused** (outside its domain of validity).
Good practice: an inventory of all models, **independent validation** before use, performance monitoring, pricing
reserves for model uncertainty, documentation. US regulators made it a standard back in 2011 (the "SR 11-7" guidance).

### Concentration

The **Herfindahl index** measures a portfolio's concentration: $HHI = \sum_i w_i^2$. With four exposures weighted
$40\%$, $30\%$, $20\%$, $10\%$: $HHI = 0.30$, the equivalent of $1 / 0.30 \approx 3.3$ equal exposures.
""",
            "points_cles": [
                "Operational risk: processes, people, systems, external events.",
                "Operational EL = frequency × average severity; the tail dominates.",
                "Barings, Société Générale, London Whale, Knight Capital.",
                "Model risk: independent validation; HHI = Σ wᵢ².",
            ],
        },
        # ------------------------------------------------------------------ 8
        {
            "id": "gr-c8",
            "titre": "8. Regulation and capital ratios",
            "widget": "ratios_capital",
            "contenu": r"""
### The Basel accords

| Accord | Date | Main contribution |
|---|---|---|
| **Basel I** | 1988 | Capital of at least 8% of risk-weighted assets (simple weights) |
| **Basel II** | 2004 | Three pillars: minimum requirements (credit, market, operational), supervisory review, market discipline (disclosure); internal models |
| **Basel III** | 2010 | More and better-quality capital, buffers, leverage ratio, liquidity ratios (LCR, NSFR) |
| **Basel III finalisation** ("Basel IV") | 2017, phased in | Limits on internal models (*output floor* at 72.5% of the standardised approach), new market risk framework (FRTB) |

### Solvency ratios

$$
\text{CET1 ratio} = \frac{\text{common equity tier 1 (CET1)}}{\text{risk-weighted assets (RWA)}}
\qquad
\text{RWA} = \text{credit RWA} + \text{market RWA} + \text{operational RWA}
$$

| Requirement | Minimum |
|---|---|
| CET1 (shares, reserves) | 4.5% of RWA |
| Tier 1 (CET1 + hybrids) | 6% |
| Total capital | 8% |
| Capital conservation buffer (in CET1) | + 2.5% |
| Countercyclical buffer | 0 to 2.5% depending on the country |
| Systemic buffer (large banks) | 1% to 3.5% |

With the conservation buffer, a bank must therefore aim for at least $7\%$ of CET1, and in practice much more (large
European banks often report 12 to 16%). Below its buffers, it must restrict dividends and bonuses.

Example: CET1 of €$12$bn for €$100$bn of RWA: a $12\%$ ratio.

### The leverage ratio

$$
\text{leverage ratio} = \frac{\text{Tier 1}}{\text{total exposure (unweighted)}} \ge 3\%
$$

It acts as a **backstop** when risk weights are too low (optimistic internal models).

### Stress tests

The **EBA** (Europe) and the **Fed** (United States) regularly run large banks through severe macro scenarios
(recession, market crash): the bank must keep a sufficient capital ratio after the shock.

### Bank resolution

Since the crisis, large banks must be able to be **resolved** without public money: debt that can absorb losses
(*bail-in*), resolution plans, MREL / TLAC buffers.
""",
            "points_cles": [
                "Basel I (8%), II (three pillars), III (capital quality, leverage, liquidity).",
                "CET1 ≥ 4.5% + 2.5% conservation + buffers.",
                "Leverage ratio = Tier 1 / exposure ≥ 3%.",
                "Output floor: 72.5% of the standardised approach.",
            ],
        },
    ],
    "quiz": [
        {"id": "gr-q01", "type": "nombre",
         "question": r"€$1$m loan, $PD = 2\%$, $LGD = 45\%$. Expected loss in euros?",
         "reponse": 9000, "tolerance": 1,
         "explication": r"$0.02 \times 0.45 \times 1{,}000{,}000 = €9{,}000$."},
        {"id": "gr-q02", "type": "nombre",
         "question": r"Recovery rate $35\%$. What is the LGD in %?",
         "reponse": 65, "tolerance": 0.01,
         "explication": "LGD = 1 − recovery = 65%."},
        {"id": "gr-q03", "type": "nombre",
         "question": r"Credit line of $100$, $60$ drawn, conversion factor $50\%$. EAD?",
         "reponse": 80, "tolerance": 0.001,
         "explication": r"$60 + 0.5 \times 40 = 80$."},
        {"id": "gr-q04", "type": "nombre",
         "question": r"$1{,}000$ loans of €$1$m, $PD = 1\%$, $LGD = 40\%$. Portfolio expected loss in €m?",
         "reponse": 4, "tolerance": 0.001,
         "explication": r"$1{,}000 \times 1 \times 0.01 \times 0.40 = €4$m."},
        {"id": "gr-q05", "type": "qcm",
         "question": "Which item is covered by capital (rather than by provisions)?",
         "choix": ["Expected loss", "Unexpected loss", "Operating expenses", "Funding cost"],
         "reponse": 1,
         "explication": "Expected loss is provisioned and priced in; capital absorbs the gap beyond the average."},
        {"id": "gr-q06", "type": "qcm",
         "question": "Under IFRS 9, a loan whose credit risk has increased significantly moves to stage 2. Its provision covers…",
         "choix": ["12-month expected losses", "lifetime expected losses", "nothing", "interest only"],
         "reponse": 1,
         "explication": "Stage 1: 12 months; stages 2 and 3: lifetime."},
        {"id": "gr-q07", "type": "qcm",
         "question": "Why is the PD implied by a CDS spread usually higher than the historical PD?",
         "choix": ["CDS are badly quoted", "It is risk-neutral: it includes a risk and liquidity premium",
                   "Rating agencies are wrong", "The CDS ignores recovery"],
         "reponse": 1,
         "explication": "Investors demand compensation beyond the expected loss."},
        {"id": "gr-q08", "type": "nombre",
         "question": r"IRB: $K = 7.4\%$ for an exposure of €$10$m. RWA in €m?",
         "reponse": 9.25, "tolerance": 0.01,
         "explication": r"$RWA = 12.5 \times 0.074 \times 10 = €9.25$m."},
        {"id": "gr-q09", "type": "qcm",
         "question": "In the Basel IRB formula, at which quantile is the \"bad scenario\" set?",
         "choix": ["95%", "99%", "99.9%", "99.99%"],
         "reponse": 2,
         "explication": r"$N^{-1}(0.999)$ in the Vasicek formula."},
        {"id": "gr-q10", "type": "nombre",
         "question": r"Three derivatives with the same counterparty are worth $+10$, $-6$ and $+3$. Exposure with netting?",
         "reponse": 7, "tolerance": 0.001,
         "explication": r"$\max(10 - 6 + 3, 0) = 7$; without netting it would be $13$."},
        {"id": "gr-q11", "type": "nombre",
         "question": r"HQLA $120$, 30-day outflows $150$, inflows $60$. LCR in % (rounded)?",
         "reponse": 133, "tolerance": 0.5,
         "explication": r"$120 / (150 - 60) \approx 133\%$."},
        {"id": "gr-q12", "type": "nombre",
         "question": r"HQLA $100$, outflows $100$, inflows $90$. LCR in % (inflows capped at 75% of outflows)?",
         "reponse": 400, "tolerance": 0.5,
         "explication": r"Inflows counted $= 75$; net outflows $= 25$; $100 / 25 = 400\%$."},
        {"id": "gr-q13", "type": "nombre",
         "question": r"One-year repricing gap of $-100$. Rates rise by $1\%$. Change in net interest income?",
         "reponse": -1, "tolerance": 0.001,
         "explication": r"$-100 \times 1\% = -1$: more liabilities than assets get more expensive."},
        {"id": "gr-q14", "type": "nombre",
         "question": r"Assets $100$ (duration $5$), liabilities $90$ (duration $2$). Duration gap?",
         "reponse": 3.2, "tolerance": 0.001,
         "explication": r"$5 - 0.9 \times 2 = 3.2$."},
        {"id": "gr-q15", "type": "nombre",
         "question": r"Same bank, a $+1\%$ shock (ignore $1 + y$). Change in the economic value of equity?",
         "reponse": -3.2, "tolerance": 0.001,
         "explication": r"$-3.2 \times 100 \times 1\% = -3.2$, a third of the equity of $10$."},
        {"id": "gr-q16", "type": "nombre",
         "question": r"$20$ operational incidents a year, average loss €$50{,}000$. Expected operational loss in euros?",
         "reponse": 1000000, "tolerance": 1,
         "explication": r"$20 \times 50{,}000 = €1{,}000{,}000$."},
        {"id": "gr-q17", "type": "nombre",
         "question": r"Exposures weighted $40\%$, $30\%$, $20\%$, $10\%$. Herfindahl index (2 decimals)?",
         "reponse": 0.30, "tolerance": 0.001,
         "explication": r"$0.16 + 0.09 + 0.04 + 0.01 = 0.30$."},
        {"id": "gr-q18", "type": "nombre",
         "question": r"CET1 of €$12$bn, RWA of €$100$bn. CET1 ratio in %?",
         "reponse": 12, "tolerance": 0.001,
         "explication": r"$12 / 100 = 12\%$."},
        {"id": "gr-q19", "type": "nombre",
         "question": "Basel III minimum CET1 including the conservation buffer, in % of RWA?",
         "reponse": 7, "tolerance": 0.001,
         "explication": "4.5% + 2.5% = 7%, before the countercyclical and systemic buffers."},
        {"id": "gr-q20", "type": "qcm",
         "question": "What is the Basel III leverage ratio for?",
         "choix": ["Measuring liquidity", "An unweighted backstop in case risk weights are too low",
                   "Computing CVA", "Limiting dividends"],
         "reponse": 1,
         "explication": "Tier 1 / total exposure ≥ 3%, independently of models."},
        {"id": "gr-q21", "type": "qcm",
         "question": "Which case illustrates a failure to separate front and back office?",
         "choix": ["Knight Capital (2012)", "Barings (1995)", "SVB (2023)", "Northern Rock (2007)"],
         "reponse": 1,
         "explication": "The trader also controlled the back office and was able to hide his losses."},
        {"id": "gr-q22", "type": "qcm",
         "question": "What does the failure of Silicon Valley Bank in 2023 illustrate?",
         "choix": ["Pure operational risk", "Banking book interest rate risk combined with liquidity risk",
                   "FX risk", "Fraud"],
         "reponse": 1,
         "explication": "Long-dated bonds losing value after rates rose, then a massive deposit run."},
    ],
    "flashcards": [
        {"id": "gr-f01", "recto": "Expected loss (credit)", "verso": "EL = PD × LGD × EAD."},
        {"id": "gr-f02", "recto": "LGD", "verso": "Loss given default = 1 − recovery rate."},
        {"id": "gr-f03", "recto": "EAD of a credit line", "verso": "Drawn amount + CCF × undrawn amount."},
        {"id": "gr-f04", "recto": "IFRS 9: the three stages", "verso": "1: 12-month expected losses. 2: lifetime (significant deterioration). 3: lifetime, credit-impaired."},
        {"id": "gr-f05", "recto": "Unexpected loss", "verso": "High quantile of losses (99.9%) − expected loss; covered by capital."},
        {"id": "gr-f06", "recto": "Vasicek formula", "verso": r"$PD_{99.9} = N\big((N^{-1}(PD) + \sqrt R\,N^{-1}(0.999))/\sqrt{1-R}\big)$"},
        {"id": "gr-f07", "recto": "RWA", "verso": "12.5 × K × EAD (12.5 = 1/8%)."},
        {"id": "gr-f08", "recto": "Netting", "verso": "Exposure = max(Σ values, 0) instead of Σ max(value, 0)."},
        {"id": "gr-f09", "recto": "LCR", "verso": "HQLA / net outflows over 30 days of stress ≥ 100% (inflows capped at 75%)."},
        {"id": "gr-f10", "recto": "NSFR", "verso": "Available stable funding / required stable funding ≥ 100%, 1-year horizon."},
        {"id": "gr-f11", "recto": "Duration gap", "verso": r"$D_A - (L/A) D_L$; $\Delta E \approx -\text{gap} \times A \times \Delta y$."},
        {"id": "gr-f12", "recto": "Operational risk (Basel)", "verso": "Losses from failed processes, people or systems, or from external events."},
        {"id": "gr-f13", "recto": "Three lines of defence", "verso": "Front office, control functions (risk, compliance), internal audit."},
        {"id": "gr-f14", "recto": "Basel III minimums", "verso": "CET1 4.5%, Tier 1 6%, total 8%, + 2.5% conservation buffer; leverage ≥ 3%."},
        {"id": "gr-f15", "recto": "Output floor", "verso": "Internal-model RWA cannot fall below 72.5% of the standardised approach."},
        {"id": "gr-f16", "recto": "Herfindahl index", "verso": r"$HHI = \sum w_i^2$; equivalent number of equal exposures = 1/HHI."},
    ],
}
