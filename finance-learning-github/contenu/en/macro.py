"""Module: Macroeconomics and central banks."""

MODULE = {
    "id": "macro",
    "titre": "Macroeconomics and central banks",
    "icone": "🌐",
    "statut": "complet",
    "resume": "Key indicators, inflation and real rates, monetary policy, the Taylor rule, "
              "transmission to markets and FX.",
    "chapitres": [
        {
            "id": "mac-c1",
            "titre": "1. The indicators to know",
            "contenu": r"""
In interviews, you are mainly expected to know **what** each indicator measures and **how the market
reacts** to a surprise (the gap between the published figure and economists' consensus).

| Indicator | What it measures | How to read it |
|---|---|---|
| **GDP** | The economy's output over a quarter | Real growth (excluding inflation) or nominal |
| **Inflation (CPI / HICP)** | Year-on-year change in consumer prices | **Core** inflation excludes energy and food, which are more volatile |
| **Unemployment rate** | Share of the labour force without a job | Indicator of labour market tightness |
| **Non-farm payrolls (NFP, United States)** | Jobs created in the month | A closely watched monthly release |
| **PMI** | Survey of purchasing managers | Above 50: expansion; below: contraction |
| **Wages** | Growth in pay | Risk of a wage-price spiral |

**Nominal and real.** A **nominal** quantity is measured in current euros, a **real** quantity is adjusted
for inflation. Approximately:

$$
\text{nominal growth} \approx \text{real growth} + \text{inflation}
$$

**Fisher equation**: the nominal interest rate $i$, the real rate $r$ and expected inflation $\pi$ are
linked by

$$
(1 + i) = (1 + r)(1 + \pi) \qquad \Rightarrow \qquad i \approx r + \pi
$$

A nominal rate of $4\%$ with inflation at $3\%$ only earns about $1\%$ in purchasing power.
""",
            "points_cles": [
                "The market reacts to the surprise, not to the figure itself.",
                "PMI > 50: expansion.",
                "Fisher: i ≈ r + π.",
            ],
        },
        {
            "id": "mac-c2",
            "titre": "2. Central banks",
            "contenu": r"""
**Mandates.**
- **ECB**: primary mandate of **price stability**, with an inflation target of $2\%$ over the medium term.
- **Fed**: **dual mandate**, maximum employment and price stability (also a $2\%$ target).

**Tools.**
1. **Policy rates.** In the euro area: the deposit facility rate, the main refinancing operations rate and
   the marginal lending facility rate. In the United States: the *Fed funds* target range. They steer very
   short-term rates (€STR, SOFR).
2. **Balance sheet.** *Quantitative easing* (QE) means buying securities on a large scale (government debt
   in particular) to push long-term rates down; *quantitative tightening* (QT) is the reverse.
3. **Communication** (*forward guidance*): signalling the likely path of rates to influence expectations,
   and therefore long-term rates, right away.

**Hawk or dove.** A *hawkish* stance prioritises fighting inflation (higher rates); a *dovish* stance
prioritises supporting activity.

**The Taylor rule.** A simple benchmark for the "appropriate" policy rate:

$$
i = r^* + \pi + 0.5\,(\pi - \pi^*) + 0.5\,(y - y^*)
$$

with $r^*$ the neutral real rate, $\pi^*$ the inflation target and $y - y^*$ the output gap (in %). When
inflation exceeds the target by 1 point, the nominal rate rises by 1.5 points: the **real** rate increases,
which slows the economy (the Taylor principle). It is not a rule applied mechanically, but a point of
comparison.
""",
            "points_cles": [
                "ECB: price stability (2%). Fed: employment + prices.",
                "QE: asset purchases ⇒ lower long-term rates.",
                "Taylor: i = r* + π + 0.5(π − π*) + 0.5(output gap).",
            ],
        },
        {
            "id": "mac-c3",
            "titre": "3. Transmission to markets",
            "contenu": r"""
Always reason through the **mechanism**: what changes in expectations of rates, growth and risk appetite?

**A bigger-than-expected rate hike (a *hawkish* surprise)** — typical effects:
- **short-term rates** up (they follow monetary policy expectations);
- the **curve** often flattens: long rates rise less, because the market expects lower inflation and
  growth further out;
- the **currency** appreciates (more attractive yield);
- **equities** fall: future cash flows discounted at a higher rate, lower expected growth; growth stocks
  (distant cash flows) are hit hardest;
- **credit spreads** widen (more expensive refinancing for companies).

These reactions are tendencies, not laws: everything depends on what was already priced in.

**Market-implied inflation.** Inflation-linked bonds give a **real** yield. The gap with the nominal bond
of the same maturity is the **breakeven inflation rate**:

$$
\text{breakeven} \approx y_{nominal} - y_{real}
$$

It is the average inflation that would make both investments equivalent (it also contains risk and
liquidity premia).

**Curve and cycle.** A very steep curve: often coming out of a recession, low policy rates.
An inverted curve: the market expects rate cuts, historically often ahead of a slowdown.

**Risk-on / risk-off.** In times of stress, capital flees to **safe havens** (top-rated government bonds,
gold, some currencies such as the Swiss franc or the yen), while equities and credit fall and implied
volatility rises.
""",
            "points_cles": [
                "Hawkish surprise: short rates ↑, currency ↑, equities ↓, spreads ↑.",
                "Breakeven ≈ nominal yield − real yield.",
                "Risk-off: flight to safe havens, vol ↑.",
            ],
        },
        {
            "id": "mac-c4",
            "titre": "4. FX and macro",
            "contenu": r"""
**Rate differential.** In the short term, the currency of a country whose rates rise relative to others
tends to appreciate: capital chases the best return.

**Covered interest parity** (seen in the Markets module): the forward price exactly offsets the rate
differential, otherwise there would be an arbitrage: $F = S\, e^{(r_{dom} - r_{for})T}$.

**Carry trade.** Borrow in a low-yielding currency to invest in a high-yielding one, **without** hedging
the FX. You earn the rate differential as long as the high-yielding currency does not depreciate too much.
The strategy often wins a little and sometimes loses a lot during *risk-off* episodes, when positions are
unwound abruptly.

**Purchasing power parity (PPP).** In the long run, exchange rates would tend to equalise the price of the
same basket of goods across countries. Relative version: the currency of a high-inflation country
depreciates by roughly the inflation gap. It explains the short term poorly but is used as a valuation
benchmark.

**Current account.** A country with a large current account deficit depends on foreign capital to finance
itself: its currency is more fragile when risk appetite recedes.

**Interview method** for any "what happens if…" question:
1. identify the **shock** (a growth, inflation, monetary policy or risk surprise);
2. infer the effect on **policy rate expectations**;
3. work through short rates, long rates, currency, equities, credit, volatility;
4. say what could **contradict** this scenario.
""",
            "points_cles": [
                "Relative rates ↑ ⇒ currency ↑ (short term).",
                "Carry: earns the differential, risk of an FX crash.",
                "Method: shock → central bank → asset classes.",
            ],
        },
        {
            "id": "mac-c5",
            "titre": "5. The economic calendar: reacting to releases",
            "contenu": r"""
### Surprise = actual − consensus

Before each data release, economists publish an average forecast: the **consensus**. The market has
already priced in that consensus; it only reacts to the **surprise**:

$$
\text{surprise} = \text{published figure} - \text{consensus}
$$

Example: inflation published at $3.4\%$ against a consensus of $3.1\%$: a surprise of $+0.3$ point.
Revisions to previous months and the details (core inflation, wages) matter too.

### Key dates to know

| Release | Frequency | Why the market watches it |
|---|---|---|
| Inflation (US CPI, euro area HICP) | Monthly | Directly guides central banks |
| US jobs (NFP, unemployment, wages) | Monthly, usually the 1st Friday | The Fed's employment mandate |
| PMI | Monthly, early in the month | The first indicator of activity |
| GDP | Quarterly | Confirms (with a lag) the trend |
| ECB and Fed (FOMC) meetings | About every 6 weeks (8 a year) | Rate decision, communication, projections |

### Reaction scenarios

| Surprise | 2-year yield | Curve | Currency | Equities | Volatility |
|---|---|---|---|---|---|
| Inflation **above** consensus | ↑ | often flatter | ↑ | ↓ (especially growth) | ↑ |
| Inflation **below** | ↓ | often steeper | ↓ | ↑ | ↓ |
| Very strong jobs (when inflation is high) | ↑ | flatter | ↑ | ambiguous | — |
| Weak PMI (recession fears) | ↓ | steeper or flatter depending on expectations | ↓ | ↓ (cyclicals) | ↑ |
| Central bank more *hawkish* than expected | ↑ | flatter | ↑ | ↓ | ↑ |

### The regime matters

The same news can push equities up or down depending on the context. When inflation is high, bad news on
activity can push equities **up** (*bad news is good news*): the market expects rate cuts. When recession
fears dominate, it pushes them down. In an interview, always say **what the dominant theme** is for the
market at the time.
""",
            "points_cles": [
                "The market reacts to the surprise: actual − consensus.",
                "Inflation above consensus: short rates ↑, currency ↑, equities ↓.",
                "Bad news is good news when the market is waiting for rate cuts.",
            ],
        },
        {
            "id": "mac-c6",
            "titre": "6. The business cycle and asset allocation",
            "contenu": r"""
### The phases of the cycle

| Phase | Growth | Inflation | Central bank | Assets that tend to outperform |
|---|---|---|---|---|
| **Recovery** | Picking up from a low | Low | Accommodative | Cyclical equities, high-yield credit, small caps |
| **Expansion** | Solid | Rising | Starting to tighten | Equities, commodities |
| **Slowdown** | Slowing | High | Restrictive | Defensive stocks, cash, short-dated bonds |
| **Recession** | Negative | Falling | Cutting rates | Long-dated government bonds, gold, defensive stocks |

These are **average tendencies**, not rules: every cycle has its own features.

### A few useful relationships

- **Output gap**: the gap between actual GDP and potential GDP. Positive: an overheating economy,
  inflationary pressure.
- **Phillips curve**: an (unstable) relationship between low unemployment and higher inflation; a tight
  labour market pushes up wages and therefore prices.
- **Okun's law**: a rule of thumb that growth below potential pushes unemployment up (the coefficient
  varies by country and period).
- **Stagflation**: high inflation **and** weak growth (the 1970s). A difficult case for central banks and
  for balanced portfolios, because equities and bonds can fall together.

### Equity-bond correlation

When inflation is low, equities and government bonds are often **negatively** correlated: bonds protect a
portfolio when equities fall. When inflation is the main risk, the correlation can turn **positive**: both
fall together when rates rise. This is what made 2022 so difficult for 60/40 portfolios.
""",
            "points_cles": [
                "Recovery → expansion → slowdown → recession.",
                "Recession: long-dated government bonds and gold tend to outperform.",
                "Stagflation: high inflation + weak growth.",
                "Equity/bond correlation turns positive when inflation dominates.",
            ],
        },
        {
            "id": "mac-c7",
            "titre": "7. Fiscal policy, public debt and markets",
            "contenu": r"""
### Deficit and debt

- **Budget balance**: government revenue minus spending. The **primary balance** excludes interest on the debt.
- **Public debt** as a % of GDP: what matters is its **dynamics**.

With $d$ debt as a % of GDP, $r$ the effective interest rate on the debt, $g$ nominal growth and $pb$ the
primary balance as a % of GDP:

$$
\Delta d \approx (r - g)\, d - pb
$$

If $r < g$, debt can stabilise even with a small primary deficit; if $r > g$, a primary surplus is needed
to stabilise it.

Example: $d = 110\%$, $r = 3\%$, $g = 3.5\%$, primary deficit of $2\%$ ($pb = -2\%$):
$\Delta d \approx (-0.5\%) \times 1.1 + 2\% = 1.45$ points of GDP a year: debt keeps rising.

### Effects on markets

- A bigger deficit = more government bond issuance: upward pressure on **long-term rates** and the
  **term premium**.
- **Sovereign spread**: in the euro area, the gap between a country's yield and Germany's (e.g. 10-year
  OAT-Bund) measures the perceived risk of that country (public finances, politics). Widening signals
  concern; the ECB has tools to prevent disorderly fragmentation.
- A **sovereign downgrade**: wider spread, sometimes forced selling if the rating falls below a threshold.
- **Fiscal multiplier**: the effect of one euro of public spending on GDP; higher in a recession and when
  monetary policy is constrained.

### Monetary and fiscal policy together

| Combination | Typical effect |
|---|---|
| Fiscal stimulus + restrictive central bank | Rates up, currency often stronger |
| Austerity + accommodative central bank | Low rates, weaker currency |
| Fiscal stimulus + accommodative central bank | Strong growth and inflation, risk of overheating |

In an interview, on a fiscal news question, work through: **deficit → issuance → long rates and spread →
currency → equities** (banks, exposed sectors), then what the central bank might do.
""",
            "points_cles": [
                "Δd ≈ (r − g)·d − primary balance.",
                "OAT-Bund spread: France's risk premium over Germany.",
                "Bigger deficit ⇒ more issuance ⇒ long rates ↑.",
            ],
        },
    ],
    "quiz": [
        {"id": "mac-q01", "type": "nombre",
         "question": r"Nominal rate $5\%$, expected inflation $3\%$. Approximate real rate in %?",
         "reponse": 2, "tolerance": 0.07,
         "explication": r"$i \approx r + \pi$ gives $2\%$ (exactly $1.05/1.03 - 1 \approx 1.94\%$)."},
        {"id": "mac-q02", "type": "nombre",
         "question": r"Taylor rule: $r^* = 1\%$, inflation $4\%$, target $2\%$, zero output gap. "
                     r"Suggested policy rate in %?",
         "reponse": 6, "tolerance": 0.001,
         "explication": r"$1 + 4 + 0.5 \times 2 + 0 = 6\%$."},
        {"id": "mac-q03", "type": "nombre",
         "question": r"10-year nominal government bond at $3.0\%$, 10-year inflation-linked at $0.8\%$ (real). "
                     r"Breakeven inflation in %?",
         "reponse": 2.2, "tolerance": 0.001,
         "explication": r"$3.0 - 0.8 = 2.2\%$ average expected inflation (premia included)."},
        {"id": "mac-q04", "type": "nombre",
         "question": r"Real growth $2\%$, inflation $3\%$. Approximate nominal growth in %?",
         "reponse": 5, "tolerance": 0.1,
         "explication": r"$\approx 2 + 3 = 5\%$ (exactly $1.02 \times 1.03 - 1 = 5.06\%$)."},
        {"id": "mac-q05", "type": "qcm",
         "question": "A manufacturing PMI published at 47 indicates…",
         "choix": ["an expansion in activity", "a contraction in activity",
                   "inflation of 4.7%", "falling unemployment"],
         "reponse": 1,
         "explication": "The threshold is 50: below it, more companies see their activity decline."},
        {"id": "mac-q06", "type": "qcm",
         "question": "The ECB raises rates more than expected. Most likely reaction of the euro?",
         "choix": ["It depreciates", "It appreciates", "No effect", "It only moves against gold"],
         "reponse": 1,
         "explication": "Euro yields become more attractive: capital inflows and appreciation."},
        {"id": "mac-q07", "type": "qcm",
         "question": "What is quantitative easing meant to achieve?",
         "choix": ["Push long-term rates up", "Push long-term rates down and ease financial conditions",
                   "Shrink the central bank's balance sheet", "Increase FX reserves"],
         "reponse": 1,
         "explication": "By buying securities, the central bank pushes their prices up, so their yields down."},
        {"id": "mac-q08", "type": "qcm",
         "question": "What is the Fed's mandate?",
         "choix": ["Price stability only", "Maximum employment and price stability",
                   "A stable dollar", "A balanced budget"],
         "reponse": 1,
         "explication": "This is the dual mandate, whereas the ECB has a primary mandate of price stability."},
        {"id": "mac-q09", "type": "qcm",
         "question": "In a risk-off episode, which of these assets tends to rise?",
         "choix": ["Emerging market equities", "High-yield bonds",
                   "Top-rated government bonds", "High-yielding (carry) currencies"],
         "reponse": 2,
         "explication": "Flight to quality: the safest government bonds are sought after and their yields fall."},
        {"id": "mac-q10", "type": "qcm",
         "question": "A carry trade means…",
         "choix": ["borrowing in a high-yielding currency to invest in a low-yielding one",
                   "borrowing in a low-yielding currency to invest in a high-yielding one, without hedging the FX",
                   "buying commodity futures",
                   "buying a bond and funding it in repo at the same rate"],
         "reponse": 1,
         "explication": "You earn the rate differential while taking the FX risk."},
        {"id": "mac-q11", "type": "nombre",
         "question": r"Inflation published at $3.4\%$, consensus at $3.1\%$. Surprise in points?",
         "reponse": 0.3, "tolerance": 0.001,
         "explication": "3.4 − 3.1 = +0.3 point: an upside surprise."},
        {"id": "mac-q12", "type": "qcm",
         "question": "US inflation comes out well above consensus. Most likely reaction of the US 2-year yield?",
         "choix": ["It falls", "It rises", "It does not move", "Only the 30-year reacts"],
         "reponse": 1,
         "explication": "The market expects a more restrictive Fed: short-term rates rise."},
        {"id": "mac-q13", "type": "qcm",
         "question": "What is stagflation?",
         "choix": ["Strong growth and low inflation", "High inflation and weak growth",
                   "Deflation and low unemployment", "Negative rates and strong growth"],
         "reponse": 1,
         "explication": "The situation of the 1970s: hard for the central bank to deal with."},
        {"id": "mac-q14", "type": "qcm",
         "question": "In a recession, which asset has historically tended to outperform?",
         "choix": ["Cyclical equities", "Long-dated government bonds", "High-yield credit", "Industrial commodities"],
         "reponse": 1,
         "explication": "Central banks cut rates and investors seek safety: long-term yields fall."},
        {"id": "mac-q15", "type": "qcm",
         "question": "What does \"bad news is good news\" mean?",
         "choix": ["Equities always rise after bad news",
                   "Bad economic news pushes equities up because it brings rate cuts closer",
                   "Bonds fall after good news", "Markets ignore data"],
         "reponse": 1,
         "explication": "This regime appears when inflation and rates are the market's main concern."},
        {"id": "mac-q16", "type": "nombre",
         "question": r"Debt $110\%$ of GDP, $r = 3\%$, nominal growth $3.5\%$, primary deficit $2\%$ of GDP. "
                     r"Annual change in debt in points of GDP (2 decimals)?",
         "reponse": 1.45, "tolerance": 0.05,
         "explication": r"$(0.03 - 0.035) \times 110 + 2 = -0.55 + 2 = 1.45$ points."},
        {"id": "mac-q17", "type": "qcm",
         "question": "The 10-year OAT-Bund spread widens sharply. What does it signal?",
         "choix": ["That Germany is becoming riskier than France", "A higher risk premium demanded on French debt",
                   "Lower inflation in France", "A stronger euro"],
         "reponse": 1,
         "explication": "Investors demand more yield to hold French debt rather than German debt."},
        {"id": "mac-q18", "type": "qcm",
         "question": "Why was 2022 difficult for 60% equity / 40% bond portfolios?",
         "choix": ["Equities rose but bonds did not", "Rate hikes to fight inflation pushed equities and bonds down together",
                   "Bonds defaulted", "Dividends were cancelled"],
         "reponse": 1,
         "explication": "When inflation dominates, the equity/bond correlation turns positive: diversification no longer protects."},
    ],
    "flashcards": [
        {"id": "mac-f01", "recto": "Fisher equation",
         "verso": r"$(1 + i) = (1 + r)(1 + \pi)$, i.e. $i \approx r + \pi$"},
        {"id": "mac-f02", "recto": "Taylor rule",
         "verso": r"$i = r^* + \pi + 0.5(\pi - \pi^*) + 0.5(y - y^*)$"},
        {"id": "mac-f03", "recto": "PMI threshold", "verso": "50: above means expansion, below means contraction."},
        {"id": "mac-f04", "recto": "ECB and Fed mandates",
         "verso": "ECB: price stability (2% over the medium term). Fed: dual mandate, employment and prices."},
        {"id": "mac-f05", "recto": "Breakeven inflation",
         "verso": "Nominal yield − real yield of an inflation-linked bond with the same maturity."},
        {"id": "mac-f06", "recto": "Hawkish vs dovish",
         "verso": "Hawkish: priority on fighting inflation (rates ↑). Dovish: supporting activity (rates ↓)."},
        {"id": "mac-f07", "recto": "Typical effects of a hawkish surprise",
         "verso": "Short rates ↑, flatter curve, currency ↑, equities ↓, credit spreads ↑."},
        {"id": "mac-f08", "recto": "Core inflation",
         "verso": "Inflation excluding energy and food, the most volatile components."},
        {"id": "mac-f09", "recto": "Economic surprise", "verso": "Published figure − consensus: only the surprise moves prices."},
        {"id": "mac-f10", "recto": "The 4 phases of the cycle", "verso": "Recovery, expansion, slowdown, recession."},
        {"id": "mac-f11", "recto": "Stagflation", "verso": "High inflation and weak growth: equities and bonds can fall together."},
        {"id": "mac-f12", "recto": "Public debt dynamics", "verso": r"$\Delta d \approx (r - g)\,d - pb$"},
        {"id": "mac-f13", "recto": "Sovereign spread", "verso": "Yield gap with Germany (euro area): the country's risk premium."},
        {"id": "mac-f14", "recto": "Bad news is good news", "verso": "Bad news pushes equities up because the market expects rate cuts."},
        {"id": "mac-f15", "recto": "Equity/bond correlation", "verso": "Negative when inflation is low; positive when inflation is the dominant risk."},
    ],
}
