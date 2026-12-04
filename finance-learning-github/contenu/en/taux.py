"""Module: Rates and bonds."""

MODULE = {
    "id": "taux",
    "titre": "Rates and bonds",
    "icone": "🏦",
    "statut": "complet",
    "resume": "Discounting, bond price and yield, duration, convexity, DV01, "
              "the yield curve and forward rates.",
    "chapitres": [
        {
            "id": "taux-c1",
            "titre": "1. The time value of money",
            "contenu": r"""
One euro today is worth more than one euro tomorrow: you can invest it. The **present value** of a cash
flow $F$ received in $T$ years, at rate $r$, is:

$$
PV = \frac{F}{(1 + r)^T} \quad \text{(annual compounding)}
\qquad
PV = F\, e^{-rT} \quad \text{(continuous compounding)}
$$

With $m$ compounding periods a year: $PV = F / (1 + r/m)^{mT}$. As $m \to \infty$, you get continuous
compounding. To switch between conventions at equal return: $1 + r_{a} = e^{r_c}$, i.e. $r_c = \ln(1 + r_a)$.

A **zero-coupon bond** pays a single cash flow (the notional) at maturity. Its price is simply the present
value of that notional: it is the basic building block of all rates valuation. The factor
$DF(T) = 1/(1 + r_T)^T$ is called the **discount factor**.

**Useful rule of thumb** (rule of 72): an investment at $r\%$ doubles in about $72/r$ years.
""",
            "points_cles": [
                "PV = F/(1 + r)^T or F·e^(−rT).",
                "A zero-coupon bond = a single cash flow at maturity.",
                "Conversion: r_continuous = ln(1 + r_annual).",
            ],
        },
        {
            "id": "taux-c2",
            "titre": "2. Bond price and yield",
            "contenu": r"""
A fixed-rate bond with notional $N$, annual coupon $c$ (as a % of notional) and maturity $n$ years pays
$cN$ every year and then $N$ at the end. Its price, discounted at the **yield to maturity** $y$, is:

$$
P = \sum_{t=1}^{n} \frac{cN}{(1 + y)^t} + \frac{N}{(1 + y)^n}
$$

The yield $y$ is the single rate that makes this calculation equal to the market price.

**Key properties**:
- **price and yield move in opposite directions**: if $y$ rises, $P$ falls;
- if $c = y$, the bond trades **at par** ($P = N$); if $c > y$ it trades above par, if $c < y$ below;
- as maturity approaches, the price converges to the notional ("pull to par").

**Clean price and accrued interest.** Between two coupon dates, the price paid (*dirty price*) includes
the part of the next coupon already "earned" by the seller. Markets quote the *clean price* = dirty price −
accrued interest, so that the quote does not jump every time a coupon is paid.

**Credit spread.** A corporate bond usually yields more than a government bond of the same maturity: the
yield gap (the *spread*) compensates for default risk and lower liquidity.
""",
            "points_cles": [
                "Yield ↑ ⇒ price ↓.",
                "Coupon = yield ⇒ price at par.",
                "Clean price = dirty price − accrued interest.",
            ],
        },
        {
            "id": "taux-c3",
            "titre": "3. Duration, convexity and DV01",
            "contenu": r"""
**Macaulay duration** is the average maturity of the cash flows, weighted by their present value:

$$
D_{mac} = \frac{1}{P} \sum_{t=1}^{n} t \cdot \frac{CF_t}{(1+y)^t}
$$

For a zero-coupon bond, $D_{mac} = n$. For a coupon bond, $D_{mac} < n$, and the higher the coupon, the
lower it is (you get your money back sooner).

**Modified duration** measures the price sensitivity to yield:

$$
D_{mod} = \frac{D_{mac}}{1 + y}
\qquad
\frac{\Delta P}{P} \approx -D_{mod}\, \Delta y + \tfrac{1}{2}\, \mathcal{C}\, (\Delta y)^2
$$

where $\mathcal{C} = \frac{1}{P} \frac{\partial^2 P}{\partial y^2}$ is the **convexity**. For a standard
bond it is positive: the price rises more when yields fall than it falls when yields rise. At equal
duration, an investor prefers more convexity.

**DV01** (or PV01): change in the value of a position for a 1 basis point (0.01%) rise in yield:

$$
DV01 \approx D_{mod} \times \text{Position value} \times 0.0001
$$

Example: a position worth €$10$m with modified duration $6$: $DV01 \approx €6{,}000$ per bp.
Rates traders think in DV01 to compare and hedge positions with different maturities.
""",
            "points_cles": [
                "Zero-coupon: duration = maturity.",
                "ΔP/P ≈ −D_mod · Δy (+ convexity term).",
                "DV01 = loss for +1 bp, in euros.",
            ],
        },
        {
            "id": "taux-c4",
            "titre": "4. The yield curve and forward rates",
            "contenu": r"""
The **yield curve** links maturity to the zero-coupon rate. Typical shapes:
- **upward-sloping** (normal): long rates above short rates, term premium;
- **flat**;
- **inverted**: short rates above long rates, often when the market expects policy rate cuts (it is
  watched as a leading indicator of a slowdown).

**Forward rates.** Investing for 2 years at rate $r_2$ must earn as much as investing for 1 year at $r_1$
and then 1 year at the forward rate $f_{1,2}$ fixed today (otherwise there would be an arbitrage):

$$
(1 + r_2)^2 = (1 + r_1)(1 + f_{1,2})
\qquad \Rightarrow \qquad
f_{1,2} = \frac{(1 + r_2)^2}{1 + r_1} - 1
$$

In continuous compounding: $f_{T_1, T_2} = \dfrac{r_2 T_2 - r_1 T_1}{T_2 - T_1}$.

When the curve slopes upwards, forwards are above zero-coupon rates.

**Curve moves** used by desks: *parallel shift* (the whole curve moves by the same number of bp),
*steepening* (the slope increases), *flattening* (it decreases). A "2s10s steepener" position makes money
if the gap between the 10-year and 2-year rates widens.
""",
            "points_cles": [
                "Implied forward: (1 + r₂)² = (1 + r₁)(1 + f₁,₂).",
                "Inverted curve: short > long.",
                "Steepener = a bet on a steeper slope.",
            ],
        },
        {
            "id": "taux-c5",
            "titre": "5. Bonds in practice: types, quoting, scenarios",
            "contenu": r"""
### The main families

| Type | Feature | Key point |
|---|---|---|
| **Government bond** (OAT, Bund, BTP, Treasury) | Each country's (near) risk-free benchmark | Basis for calculating spreads |
| **Zero-coupon** | A single cash flow at maturity | Duration = maturity |
| **Floating rate note (FRN)** | Coupon indexed to a short rate (€STR, Euribor) + spread | Very low duration: about the time to the next fixing |
| **Inflation-linked** (OATi, OAT€i, TIPS) | Notional uplifted with inflation | Real yield; used to measure the breakeven |
| **Callable** | The issuer can redeem early | **Negative** convexity when rates fall: the price is capped |
| **Perpetual / subordinated** | No maturity, or lower ranking in default | Higher yield, higher risk |
| **Convertible** | Convertible into shares | Bond + call on the stock |

### Quoting and accrued interest

Bonds are quoted as a **clean price** (as a % of notional) or as a **yield**. The price paid (*dirty*) adds
the **accrued interest**:

$$
\text{accrued interest} = \text{annual coupon} \times \frac{\text{days since the last coupon}}{\text{days in the period}}
$$

Example: OAT with a $3\%$ coupon, 73 days since the last coupon (365-day basis): accrued interest
$= 3 \times 73/365 = 0.6$. If the clean price is $98.5$, you pay $99.1$.

### Scenarios for a bond portfolio

Portfolio of €$100$m, modified duration $5$, convexity $40$:

| Scenario | Calculation | Change |
|---|---|---|
| Rates $+100$ bp | $-5 \times 1\% + \tfrac12 \times 40 \times (1\%)^2$ | $-4.8\%$, i.e. €$-4.8$m |
| Rates $-100$ bp | $+5 \times 1\% + \tfrac12 \times 40 \times (1\%)^2$ | $+5.2\%$ |
| Rates $+25$ bp | $\approx -5 \times 0.25\%$ | $\approx -1.25\%$ |
| Steepening (short rates stable, long $+50$ bp) | Depends on the maturity breakdown | Long bonds lose the most |

Positive convexity means you gain more when rates fall than you lose when they rise.

### Carry and roll-down

Even if rates do not move, a bond earns:
- **carry**: coupon received minus funding cost (e.g. the repo rate);
- **roll-down**: as it ages, the bond "slides" to shorter maturities; if the curve slopes upwards, its yield
  falls, so its price rises.

Example: 5-year bond at $3\%$, 4-year rate at $2.8\%$. In a year, with an unchanged curve, it will yield
$2.8\%$: roll-down gain $\approx D_{mod}(4\text{ years}) \times 0.20\% \approx 3.7 \times 0.20\%
\approx 0.74\%$, on top of the coupon.
""",
            "points_cles": [
                "Dirty = clean + accrued interest.",
                "FRN: very short duration; callable: negative convexity.",
                "ΔP/P ≈ −D·Δy + ½·C·(Δy)².",
                "Return with an unchanged curve = carry + roll-down.",
            ],
        },
        {
            "id": "taux-c6",
            "titre": "6. Rates derivatives: swaps, FRAs, caps, swaptions",
            "contenu": r"""
### FRA (Forward Rate Agreement)

A contract that fixes today the rate on a **future** loan or deposit (e.g. a 3-month rate in 6 months).
At maturity, the difference between the fixed rate and the observed rate is cash-settled on the notional.
A company that will borrow in 6 months **buys** an FRA to protect itself against a rise.

### Interest rate swaps: recap and uses

Fixed payer: gains if rates rise. Fixed receiver: gains if they fall (a position close to a bond). The
**swap spread** is the gap between the swap rate and the government bond yield of the same maturity; it
reflects bank risk, the supply of government bonds and hedging demand.

### Caps, floors and swaptions

- **Caplet**: an option paying $\max(L - K, 0)$ over one period (a call on the rate $L$); a **cap** is a
  series of caplets. A floating-rate borrower buys a cap to limit its cost.
- **Floorlet / floor**: $\max(K - L, 0)$ (puts on the rate). A floating-rate lender secures a minimum.
- **Parity**: cap $-$ floor (same strike) $=$ payer swap at rate $K$.
- **Interest rate collar**: buying a cap financed by selling a floor.
- **Payer swaption**: the right to enter a swap where you **pay** fixed $K$ (gains if rates rise).
  **Receiver swaption**: the right to receive fixed (gains if rates fall).

Rates options are quoted in **normal** volatility (in basis points per year), because rates can be close
to zero, or even negative.

### DV01-neutral curve trades

A **2s10s steepener** gains if the gap between the 10-year and 2-year rates widens: you are **long the
2-year** (receive fixed or buy the bond) and **short the 10-year**. To avoid betting on the level of rates,
you match the DV01s of the two legs.

Example: DV01 per €1m notional $\approx €190$ on the 2-year and $\approx €850$ on the 10-year. For €10m of
10-year (DV01 €$8{,}500$), you need $8{,}500 / 190 \approx 44.7$ €m of 2-year.

| Curve move | Steepener (long 2y, short 10y) | Flattener (opposite) |
|---|---|---|
| Parallel rise of 20 bp | ≈ 0 | ≈ 0 |
| 10-year $+20$ bp, 2-year stable | Gain $\approx 20 \times 8{,}500 = €170{,}000$ | Loss |
| 2-year $-20$ bp (policy cuts priced in) | Gain | Loss |

A curve **butterfly** (e.g. 2s5s10s) bets on curvature: long the wings, short the belly, or the reverse.
""",
            "points_cles": [
                "FRA: fixes a future rate; the buyer is protected against a rise.",
                "Cap = calls on rates; floor = puts; cap − floor = payer swap.",
                "Payer swaption: gains if rates rise.",
                "Curve trades: DV01-neutral, not notional-neutral.",
            ],
        },
        {
            "id": "taux-c7",
            "titre": "7. Credit risk",
            "contenu": r"""
### Ratings

Agencies (S&P, Moody's, Fitch) rate the creditworthiness of issuers. The S&P/Fitch scale runs from **AAA**
to **D** (default). The key boundary:

- **Investment grade**: from AAA to **BBB−** (Baa3 at Moody's);
- **High yield** (speculative): **BB+** and below.

Many institutional investors can only hold investment grade: a downgrade from BBB− to BB+ (*fallen angel*)
often triggers forced selling.

### Credit spread and default probability

The spread pays for the expected loss (plus risk and liquidity premia). With a default intensity $\lambda$
(roughly the annual probability of default) and a recovery rate $R$:

$$
s \approx \lambda\, (1 - R)
\qquad \Rightarrow \qquad
\lambda \approx \frac{s}{1 - R}
$$

This is the **credit triangle**. Example: spread $120$ bp, recovery $40\%$:
$\lambda \approx 1.2\% / 0.6 = 2\%$ a year. 5-year survival probability
$\approx e^{-5\lambda} = e^{-0.1} \approx 90.5\%$.

### The CDS

A **Credit Default Swap** is insurance: the protection buyer pays a periodic premium (the CDS spread); if
the reference entity defaults, the seller pays the loss $(1 - R) \times$ notional. Buying protection =
being **short credit** (you gain if credit quality deteriorates). CDS indices (iTraxx in Europe, CDX in
the United States) let you hedge or take a view on a whole market.

**CDS-bond basis**: the gap between the CDS spread and the spread of the same issuer's bond.

### Scenarios

| Event | Effect on the bond | Effect on the CDS |
|---|---|---|
| Rating downgrade | Spread ↑, price ↓ | Premium ↑: the protection buyer gains |
| Better-than-expected results | Spread ↓, price ↑ | Premium ↓ |
| Broad risk-off | Spreads ↑ everywhere, especially high yield | iTraxx/CDX indices ↑ |
| Default | Price ≈ recovery rate | Payment of $(1 - R)$ to the protection holder |

### Spread duration

Price sensitivity to the spread: for a fixed-rate bond, it is close to modified duration. A bond with a
spread duration of 6 loses about $6 \times 0.50\% = 3\%$ if its spread widens by 50 bp.
""",
            "points_cles": [
                "Investment grade down to BBB−; high yield from BB+.",
                "Credit triangle: s ≈ λ(1 − R).",
                "Buying a CDS = buying protection = short credit.",
                "Spread duration ≈ modified duration for a fixed-rate bond.",
            ],
        },
    ],
    "quiz": [
        {"id": "taux-q01", "type": "nombre",
         "question": r"Price of a 2-year zero-coupon bond with notional €$1{,}000$, annual rate $5\%$? (2 decimals)",
         "reponse": 907.03, "tolerance": 0.05,
         "explication": r"$1000 / 1.05^2 = 1000 / 1.1025 \approx 907.03$."},
        {"id": "taux-q02", "type": "nombre",
         "question": r"Bond with notional $100$, annual coupon $4\%$, yield to maturity $4\%$, 7 years. Its price?",
         "reponse": 100, "tolerance": 0.01,
         "explication": "Coupon equal to the yield: the bond trades at par."},
        {"id": "taux-q03", "type": "qcm",
         "question": "Market rates rise. The price of an existing fixed-rate bond…",
         "choix": ["rises", "falls", "does not move", "rises if the coupon is high"],
         "reponse": 1,
         "explication": "The fixed cash flows are discounted at a higher rate: their present value falls."},
        {"id": "taux-q04", "type": "nombre",
         "question": "Macaulay duration of a 7-year zero-coupon bond (in years)?",
         "reponse": 7, "tolerance": 0.001,
         "explication": "A single cash flow, in 7 years: the weighted average is 7."},
        {"id": "taux-q05", "type": "nombre",
         "question": r"Modified duration $5$. Rates rise by $50$ bp. Approximate price change, in %?",
         "reponse": -2.5, "tolerance": 0.01,
         "explication": r"$-5 \times 0.005 = -2.5\%$ (convexity would soften the fall slightly)."},
        {"id": "taux-q06", "type": "nombre",
         "question": r"Position worth €$10.2$m, modified duration $6$. DV01 in euros?",
         "reponse": 6120, "tolerance": 1,
         "explication": r"$6 \times 10{,}200{,}000 \times 0.0001 = €6{,}120$."},
        {"id": "taux-q07", "type": "nombre",
         "question": r"1-year rate $2\%$, 2-year rate $3\%$ (annual). 1-year forward rate in 1 year, in %? (2 decimals)",
         "reponse": 4.01, "tolerance": 0.02,
         "explication": r"$1.03^2 / 1.02 - 1 = 1.0609/1.02 - 1 \approx 4.01\%$."},
        {"id": "taux-q08", "type": "qcm",
         "question": "Two bonds with the same maturity and yield: which has the longer duration?",
         "choix": ["The one with the higher coupon", "The one with the lower coupon",
                   "They have the same duration", "Impossible to say"],
         "reponse": 1,
         "explication": "A low coupon puts more weight on the final repayment, so duration is longer."},
        {"id": "taux-q09", "type": "qcm",
         "question": "At equal duration, why prefer the more convex bond?",
         "choix": ["It pays a higher coupon",
                   "It gains more when rates fall and loses less when they rise",
                   "It has less credit risk", "It is more liquid"],
         "reponse": 1,
         "explication": r"The term $\tfrac12 \mathcal{C} (\Delta y)^2$ is always positive: convexity helps in both directions."},
        {"id": "taux-q10", "type": "nombre",
         "question": r"OAT with a $3\%$ coupon, 73 days since the last coupon (365-day basis), clean price $98.5$. Dirty price?",
         "reponse": 99.1, "tolerance": 0.005,
         "explication": r"Accrued interest $= 3 \times 73/365 = 0.6$; $98.5 + 0.6 = 99.1$."},
        {"id": "taux-q11", "type": "nombre",
         "question": r"Modified duration $5$, convexity $40$, rates $+100$ bp. Price change in % (1 decimal)?",
         "reponse": -4.8, "tolerance": 0.02,
         "explication": r"$-5 \times 0.01 + 0.5 \times 40 \times 0.0001 = -0.048$."},
        {"id": "taux-q12", "type": "nombre",
         "question": r"DV01-neutral steepener: €10m of 10-year (DV01 €$850$ per €m), 2-year DV01 €$190$ per €m. "
                     r"2-year notional in €m (1 decimal)?",
         "reponse": 44.7, "tolerance": 0.2,
         "explication": r"$10 \times 850 / 190 \approx 44.7$ €m."},
        {"id": "taux-q13", "type": "qcm",
         "question": "A 2s10s steepener means…",
         "choix": ["long the 10-year and short the 2-year", "long the 2-year and short the 10-year",
                   "long both", "buying a cap"],
         "reponse": 1,
         "explication": "You gain if the 10-year rate rises relative to the 2-year: sell the 10-year, buy the 2-year."},
        {"id": "taux-q14", "type": "qcm",
         "question": "A cap minus a floor, same strike and same dates, is worth…",
         "choix": ["zero", "a payer swap at the strike rate", "a receiver swap", "a swaption"],
         "reponse": 1,
         "explication": r"$\max(L-K,0) - \max(K-L,0) = L - K$ each period: you receive floating and pay fixed."},
        {"id": "taux-q15", "type": "nombre",
         "question": r"Credit spread $120$ bp, recovery rate $40\%$. Annual default intensity in %?",
         "reponse": 2, "tolerance": 0.01,
         "explication": r"$\lambda \approx s/(1-R) = 1.2\% / 0.6 = 2\%$."},
        {"id": "taux-q16", "type": "qcm",
         "question": "Which bond has the lowest duration?",
         "choix": ["10-year zero-coupon", "10-year fixed-rate bond", "10-year floating rate note (quarterly fixing)",
                   "Perpetual bond"],
         "reponse": 2,
         "explication": "The coupon resets to the market at each fixing: rate sensitivity is that of a 3-month instrument at most."},
        {"id": "taux-q17", "type": "qcm",
         "question": "Why does a callable bond have negative convexity when rates fall?",
         "choix": ["Its coupon falls", "The issuer redeems it if rates fall: its price is capped",
                   "It becomes a floating rate note", "Its credit spread widens"],
         "reponse": 1,
         "explication": "The investor has sold a call to the issuer: the price upside is limited."},
        {"id": "taux-q18", "type": "qcm",
         "question": "What is the lowest investment-grade rating (S&P scale)?",
         "choix": ["A−", "BBB−", "BB+", "BBB+"],
         "reponse": 1,
         "explication": "BBB− is the last investment-grade notch; BB+ is already high yield."},
        {"id": "taux-q19", "type": "qcm",
         "question": "An investor buys CDS protection on a company. They gain if…",
         "choix": ["the company's spread tightens", "the company's credit quality deteriorates",
                   "risk-free rates fall", "the company's share price rises"],
         "reponse": 1,
         "explication": "Buying protection means being short credit."},
    ],
    "flashcards": [
        {"id": "taux-f01", "recto": "Price of a fixed-rate bond",
         "verso": r"$P = \sum_t \dfrac{cN}{(1+y)^t} + \dfrac{N}{(1+y)^n}$"},
        {"id": "taux-f02", "recto": "Relationship between modified and Macaulay duration",
         "verso": r"$D_{mod} = D_{mac} / (1 + y)$"},
        {"id": "taux-f03", "recto": "Approximate price change",
         "verso": r"$\Delta P / P \approx -D_{mod}\,\Delta y + \tfrac12 \mathcal{C} (\Delta y)^2$"},
        {"id": "taux-f04", "recto": "Definition of DV01",
         "verso": "Change in value (in €) for +1 basis point of yield."},
        {"id": "taux-f05", "recto": "Forward rate between 1 and 2 years",
         "verso": r"$f_{1,2} = (1 + r_2)^2 / (1 + r_1) - 1$"},
        {"id": "taux-f06", "recto": "When does a bond trade at par?",
         "verso": "When its coupon equals its yield to maturity."},
        {"id": "taux-f07", "recto": "Clean price vs dirty price",
         "verso": "Dirty = clean + accrued interest; the market quotes the clean price."},
        {"id": "taux-f08", "recto": "Inverted curve",
         "verso": "Short rates above long rates; often read as the market expecting rate cuts."},
        {"id": "taux-f09", "recto": "Accrued interest", "verso": "Annual coupon × days elapsed / days in the period; dirty = clean + accrued."},
        {"id": "taux-f10", "recto": "Carry and roll-down", "verso": "Carry: coupon − funding. Roll-down: price gain as the bond ages along an upward-sloping curve."},
        {"id": "taux-f11", "recto": "Cap-floor parity", "verso": "Cap − floor (same strike) = payer swap at the strike rate."},
        {"id": "taux-f12", "recto": "Payer / receiver swaption", "verso": "Payer: right to pay fixed (gains if rates ↑). Receiver: right to receive fixed (gains if rates ↓)."},
        {"id": "taux-f13", "recto": "2s10s steepener", "verso": "Long the 2-year, short the 10-year, with notionals chosen to be DV01-neutral."},
        {"id": "taux-f14", "recto": "Credit triangle", "verso": r"$s \approx \lambda(1 - R)$"},
        {"id": "taux-f15", "recto": "Investment grade / high yield", "verso": "IG: AAA to BBB−; HY: BB+ and below. Fallen angel: a move from IG to HY."},
        {"id": "taux-f16", "recto": "Buying a CDS", "verso": "Buying protection against default: short credit."},
    ],
}
