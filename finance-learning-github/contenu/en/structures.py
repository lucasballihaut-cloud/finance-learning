"""Module: Structured products (products, decompositions, scenarios)."""

MODULE = {
    "id": "structures",
    "titre": "Structured products",
    "icone": "🧩",
    "statut": "complet",
    "resume": "Building blocks, term sheets, capital-guaranteed notes, reverse convertibles, autocalls (Athena, Phoenix, "
              "memory, step-down), Twin Win, Bonus, Shark, exotic options and scenarios to present to clients.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "str-c1",
            "titre": "1. The principle: assembling building blocks",
            "contenu": r"""
A **structured product** combines a fixed-income investment (most often a **zero-coupon bond**) with one
or more **options**, to create a tailor-made payoff: protecting capital, targeting a high return,
expressing a precise market view.

### Who is involved?

- the **issuer** (a bank): legally, the product is **debt** of the issuer, in the form of an EMTN
  (*Euro Medium Term Note*), a certificate or a formula fund;
- the **structurer** designs the payoff, chooses the parameters and prices it;
- the **salesperson** presents it to clients (private banks, independent financial advisers, insurers for
  life insurance wrappers, institutional investors);
- the **exotics trader** then manages the risks of the option embedded in the product;
- the **distributor** sells it to end clients.

### The construction rule

The issue price (often $100\%$ of notional) breaks down into:

$$
100\% = \underbrace{\text{zero-coupon}}_{\text{fixed-income part}} + \underbrace{\text{options}}_{\text{risky part}} + \underbrace{\text{margin}}_{\text{issuer and distribution}}
$$

The zero-coupon is discounted at the issuer's funding rate (risk-free rate + its **credit spread**): an
issuer with a wider spread has a bigger option budget, but exposes the investor to more credit risk.

**Two levers** to make a product more attractive:
1. **a bigger budget**: higher rates, longer maturity, less capital protection;
2. **cheaper options**: cap the upside, have the investor sell an option (they become a volatility
   seller), use an average, a basket, a worst-of or a barrier.

### Reading a term sheet

The *term sheet* summarises the product's features. Fields to look for:

| Field | Example | What to check |
|---|---|---|
| Issuer / guarantor | Bank X, rated A | Credit risk |
| Underlying | Equity index, stock, basket, worst-of | Volatility, dividends, any decrement |
| Currency, denomination | EUR, €1,000 | FX risk |
| Dates | Issue, observations, maturity | Maximum term |
| Triggers and barriers | Autocall 100%, coupon 70%, protection 60% | Observed at maturity or continuously |
| Coupon | 8% a year, conditional, memory | When and on what condition it is paid |
| Redemption formula | By scenario | The worst-case scenario |
| Fees, secondary price | Margin, buyback spread | Real cost, liquidity |

### Risks to explain to the client

- **market risk** on the underlying;
- **issuer credit risk**: even "guaranteed" capital is only guaranteed if the issuer does not default;
- **liquidity**: selling before maturity is usually possible, but at the price offered by the issuer
  (secondary market), which can be well below the notional;
- **uncertain term** for products with early redemption;
- **complexity**: the client must understand the adverse scenario.

In Europe, these products come with a **KID** (Key Information Document, PRIIPs regulation) with a risk
indicator from 1 to 7 and four performance scenarios (stress, unfavourable, moderate, favourable).
""",
            "points_cles": [
                "Structured product = zero-coupon + options + margin.",
                "The product is the issuer's debt: credit risk.",
                "To improve it: a bigger budget or cheaper options.",
                "Term sheet: underlying, triggers, barrier, coupon, formula, fees.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "str-c2",
            "titre": "2. Capital-guaranteed notes",
            "widget": "capital_garanti",
            "contenu": r"""
**Goal**: return $100\%$ of capital at maturity and give the investor part of an index's upside.

**Construction**: a zero-coupon bond with notional 100 at maturity $T$, plus at-the-money calls bought
with the rest of the budget. At maturity, the investor receives:

$$
100 \times \left[\, 1 + p \times \max\left(\frac{S_T}{S_0} - 1,\ 0\right) \right]
$$

where $p$ is the **participation rate**:

$$
p = \frac{\text{option budget}}{\text{ATM call price (in \% of notional)}}
= \frac{100 - ZC - \text{margin}}{C_{ATM}}
$$

**Example.** 5-year rate $3\%$: $ZC = 100 / 1.03^5 \approx 86.3$. With a margin of $1$, the budget is
$12.7$. If the 5-year ATM call costs $20$, participation is about $64\%$.

### Scenarios at maturity (60% participation, 5 years)

| Scenario | Index at maturity | Redemption | Annual return |
|---|---|---|---|
| Favourable | $+30\%$ | $100 \times (1 + 0.6 \times 0.30) = 118$ | $\approx 3.4\%$ |
| Neutral | $0\%$ | $100$ | $0\%$ |
| Unfavourable | $-30\%$ | $100$ | $0\%$ (but loss of purchasing power and opportunity cost) |
| Issuer default | whatever the index | possible loss | — |

### Sensitivities

- **rates up** → cheaper zero-coupon → bigger budget → **higher** participation;
- **volatility up** → more expensive calls → **lower** participation;
- **high dividends** on the index → lower forward → cheaper calls → higher participation;
- wider **issuer credit spread** → cheaper zero-coupon → higher participation.

This is why capital-guaranteed notes were rare when rates were close to zero: the zero-coupon cost almost
100 and there was almost nothing left for the options.

### Variants to increase participation

- **90% capital protection**: the zero-coupon only repays 90, so the budget grows;
- **capped gain**: a call spread instead of a call (e.g. 100% participation up to +40%);
- **averaging** of the underlying (Asian option), which is cheaper;
- a knock-out **upper barrier**: this is the **Shark** (chapter 5);
- **cliquet**: annual gains, capped and accumulated (chapter 6).
""",
            "points_cles": [
                "Participation = (100 − ZC − margin) / call price.",
                "Rates ↑ ⇒ participation ↑; vol ↑ ⇒ participation ↓.",
                "Worst market scenario: 100 (excluding issuer default).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "str-c3",
            "titre": "3. Yield products: reverse convertibles and discount certificates",
            "contenu": r"""
Here, the investor **sells** an option and collects its premium as a coupon or a discount. Behind a high
yield there is almost always an option sold: you need to be able to say **which one** and **in which
scenario it costs money**.

### Reverse convertible

A high, **guaranteed** coupon. At maturity, the investor gets the notional back if the stock is above the
strike (often $100\%$); otherwise they receive shares (or their value), so they bear the fall:

$$
\text{Reverse convertible} = \text{zero-coupon} + \text{coupons} - \text{put}(K)
$$

Scenarios (1 year, $9\%$ coupon, $100\%$ strike):

| Stock at maturity | Redemption | Coupon | Total |
|---|---|---|---|
| $+10\%$ | $100$ | $9$ | $109$ (the upside beyond the coupon is lost) |
| $-5\%$ | $95$ | $9$ | $104$ |
| $-30\%$ | $70$ | $9$ | $79$ |

### Barrier reverse convertible (BRC)

The put sold is a **down-and-in put**: it is only activated if the stock falls below a barrier (e.g.
$70\%$, observed at maturity or continuously). Lower coupon, better protection.

| Stock at maturity (70% barrier, 6% coupon) | Total |
|---|---|
| $-5\%$ | $106$ |
| $-25\%$ | $106$ (barrier not breached) |
| $-35\%$ | $65 + 6 = 71$ (barrier breached: the whole fall is borne) |

### Discount certificate

You buy the stock at a discount, but the gain is capped at a level $K$ (the *cap*):

$$
\text{Discount} = \text{stock} - \text{call}(K) = \text{zero-coupon}(K) - \text{put}(K)
$$

(the second equality comes from put-call parity, with no dividends).

Scenarios: stock at $50$, cap $55$, certificate price $47$.

| Stock at maturity | Redemption | Performance |
|---|---|---|
| $60$ | $55$ (capped) | $+17.0\%$ (the stock does $+20\%$) |
| $50$ | $50$ | $+6.4\%$ (the stock does $0\%$) |
| $40$ | $40$ | $-14.9\%$ (the stock does $-20\%$) |

The discount certificate outperforms the stock in flat or slightly falling markets and underperforms it
in a strong rally.

### What they have in common

Reverse convertibles, BRCs and discount certificates share the same profile: **limited gain, potentially
large loss**. The investor is a **volatility seller**: the higher the volatility at issue, the more
attractive the coupon or discount, but the greater the downside risk.
""",
            "points_cles": [
                "Reverse convertible = ZC + coupons − put.",
                "BRC: down-and-in put, protected as long as the barrier holds.",
                "Discount = stock − call = ZC(K) − put.",
                "Capped gain, possible loss: a vol-seller profile.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "str-c4",
            "titre": "4. Autocalls: Athena, Phoenix and variants",
            "widget": "autocall",
            "contenu": r"""
Autocalls are among the best-selling structured products in Europe, particularly in France. They all rely
on the same mechanism, but the **way coupons are paid** differs from one product to another.

### The common mechanism

On each **observation date** (annual, semi-annual or quarterly), the underlying's level $S_t$ is compared
with its initial level $S_0$:

- if $S_t / S_0 \ge$ the **autocall trigger** (often $100\%$), the product is **redeemed early**: the
  investor gets 100% plus the scheduled coupon, and the product ends;
- otherwise, it continues to the next date.

At **maturity** (often 8 to 12 years at most), if it was never called:

$$
\text{Redemption} =
\begin{cases}
100 \ (+\ \text{coupon if any}) & \text{if } S_T / S_0 \ge \text{final trigger} \\
100 & \text{if barrier} \le S_T / S_0 < \text{final trigger} \\
100 \times S_T / S_0 & \text{if } S_T / S_0 < \text{protection barrier}
\end{cases}
$$

Below the barrier (e.g. $60\%$), the investor bears **the whole** fall, not just the part below the
barrier: at $55\%$, they get back $55$. This is the **cliff effect**.

### Athena: coupon paid on redemption

The coupon is **only paid on redemption**, early or final, and it **accumulates** over all the periods
elapsed (built-in memory effect). Profile: high potential coupon, but **no income** as long as the market
stays below the autocall trigger.

### Phoenix: a coupon even without an autocall

The Phoenix pays a **conditional coupon** on each observation date if the underlying is above a **coupon
barrier** (e.g. $70\%$), lower than the autocall trigger. Early redemption repays 100% (plus the period's
coupon), since coupons have already been paid along the way.

- Advantage: regular income even in a flat or slightly falling market.
- Trade-off: with the same parameters, the annual coupon is **lower** than an Athena's, because it is
  paid in many more scenarios.

### Phoenix with memory

A coupon not paid (underlying below the coupon barrier) is **remembered**: on the next date the underlying
is back above it, the investor gets that period's coupon **and** the missed coupons. This option has a
cost: the coupon is slightly lower than for a Phoenix without memory.

### Worked scenarios

**Athena**: $8\%$ annual coupon, autocall at $100\%$, $60\%$ protection barrier at maturity, 8 years.

| Scenario | Path (level on annual dates) | Result |
|---|---|---|
| Favourable | $105\%$ from year 1 | Called: $108$ after 1 year |
| Late autocall | $90, 85, 95$ then $102\%$ in year 4 | Called: $100 + 4 \times 8 = 132$ |
| Neutral | Around $80\%$ for 8 years | $100$ after 8 years, no coupon |
| Unfavourable | Ends at $50\%$ | $50$: a $50\%$ loss |

**Phoenix**: $6\%$ annual coupon, $70\%$ coupon barrier, $100\%$ autocall, $60\%$ protection.

| Scenario | Path | Without memory | With memory |
|---|---|---|---|
| Favourable | $105\%$ in year 1 | $106$ | $106$ |
| Choppy | $90, 75, 65, 98, 101\%$ | coupons $6+6+0+6+6$, then called: total $124$ | year-3 missed coupon caught up in year 4: total $130$ |
| Neutral | Around $80\%$ for 8 years | $8 \times 6 + 100 = 148$ | $148$ |
| Unfavourable | $90, 75$ then below $70\%$, ends at $50\%$ | $6 + 6 + 50 = 62$ | $62$ |

The "neutral" scenario shows the key difference: a Phoenix **pays** in a market stuck below its initial
level, an Athena does not.

### Common variants

| Variant | How it works | Effect |
|---|---|---|
| **Step-down** | The autocall trigger falls on each date (100%, 95%, 90%…) | Call more likely, lower coupon |
| **Barrier at maturity or continuous** | Protection observed only at $T$, or every day | Continuous: riskier, so higher coupon |
| **Airbag** | Below the barrier, the loss is cushioned (e.g. $100 \times (S_T/S_0) / \text{barrier}$) | No cliff effect, lower coupon |
| **Worst-of** | The product follows the worst of several stocks | Higher coupon, higher risk |
| **Decrement index** | An index that deducts a fixed dividend each year (in points or %) | Higher coupon, but the index structurally rises more slowly |
| **Fixed coupon + autocall** | Coupon guaranteed in year one, then a Phoenix | Reassures the client, cost taken from later coupons |

The exact formulas **vary from issuer to issuer**: always read the term sheet before explaining a product.

### What pushes the coupon up

The investor is **short a down-and-in put** (the risk below the barrier) and receives conditional coupons
(digital options). So the coupon is higher when that put is worth more and the rates budget is bigger:

- high **volatility** (the put sold is worth more);
- high **rates** (the zero-coupon is cheaper);
- high **dividends** or a decrement index (lower forward, more expensive put);
- low **correlation** in a worst-of;
- higher **barrier**, higher **autocall trigger**, longer **maturity**.

On the bank's side: the opposite position, **long volatility and short correlation**. Just before an
observation date or near the barrier, gamma becomes very large and hard to hedge.
""",
            "points_cles": [
                "Athena: accumulated coupon paid only on autocall or at maturity.",
                "Phoenix: conditional coupon paid if S ≥ coupon barrier, even without an autocall.",
                "Memory: missed coupons are caught up.",
                "Below the barrier at maturity: the whole fall is borne (cliff effect).",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "str-c6",
            "titre": "5. Barrier products: Twin Win, Bonus, Shark",
            "widget": "barrieres",
            "contenu": r"""
These products have no early redemption: everything is decided at **maturity**, based on the final
performance $x = S_T / S_0$ and on whether the **barrier** was hit during the product's life
(continuously, or only on certain dates depending on the documentation).

### Twin Win: gaining on the way up and on the way down

As long as the **lower barrier** (e.g. $60\%$) has never been hit, the investor earns the **absolute
value** of the performance:

$$
\text{Twin Win} =
\begin{cases}
100 \times \big(1 + |x - 1|\big) & \text{barrier never hit} \\
100 \times x & \text{barrier hit}
\end{cases}
$$

| Scenario (60% barrier) | Redemption |
|---|---|
| Stock at $120\%$, barrier never hit | $120$ |
| Stock at $80\%$, barrier never hit | $120$: the fall becomes a gain |
| Stock went through $58\%$, ends at $75\%$ | $75$ |
| Stock at $50\%$ | $50$ |

**Decomposition**: the stock (or a zero-strike call) $+\ 2$ at-the-money **down-and-out** puts. The two
puts turn the fall into a gain; the knock-out barrier makes them cheaper. Often, part of the dividends is
used to buy calls for an upside participation above $100\%$. Market view: **the market will move, but
without a crash**.

### Bonus: a minimum gain if the barrier holds

$$
\text{Bonus} =
\begin{cases}
100 \times \max(\text{bonus},\ x) & \text{barrier never hit} \\
100 \times x & \text{barrier hit}
\end{cases}
$$

| Scenario (120% bonus, 70% barrier) | Redemption |
|---|---|
| Stock at $130\%$ | $130$ |
| Stock at $90\%$, barrier never hit | $120$ |
| Stock went through $68\%$, ends at $85\%$ | $85$ |

**Decomposition**: the stock $+$ a down-and-out put struck at the bonus level, financed by the dividends
the investor gives up. Capped versions (*capped bonus*) offer a higher bonus in exchange for a maximum gain.

### Shark: capital guaranteed with an upper barrier

Capital is guaranteed. The investor participates in the upside **as long as an upper barrier** (e.g.
$130\%$) has never been hit; otherwise they only get a **fixed coupon** (the *rebate*).

$$
\text{Shark} =
\begin{cases}
100 \times \big(1 + p \times \max(x - 1,\ 0)\big) & \text{upper barrier never hit} \\
100 \times (1 + \text{rebate}) & \text{barrier hit}
\end{cases}
$$

| Scenario (130% barrier, 100% participation, 5% rebate) | Redemption |
|---|---|
| Stock at $120\%$, barrier never hit | $120$ |
| Stock went through $135\%$, ends at $125\%$ | $105$ |
| Stock at $80\%$ | $100$ |

**Decomposition**: zero-coupon $+$ an **up-and-out** call with a rebate. The barrier makes the call much
cheaper, which allows high participation. Market view: **moderate rise**. The payoff looks like a shark's
fin, hence the name.

### Summary of the module's products

| Product | Market view | Capital | Key option for the investor |
|---|---|---|---|
| Capital guaranteed | Up | Guaranteed | Long call |
| Shark | Moderately up | Guaranteed | Long up-and-out call |
| Reverse convertible | Flat | At risk | Short put |
| Barrier reverse convertible | Flat, limited fall | At risk below the barrier | Short down-and-in put |
| Discount | Flat | At risk | Short call (on the stock held) |
| Athena / Phoenix | Flat or moderately up | At risk below the barrier | Short down-and-in put + digitals |
| Twin Win | Big move, no crash | At risk if the barrier is hit | 2 long down-and-out puts |
| Bonus | Flat or up, no crash | At risk if the barrier is hit | Long down-and-out put |
""",
            "points_cles": [
                "Twin Win: 100·(1 + |x − 1|) if the lower barrier is never hit.",
                "Bonus: 100·max(bonus, x) if the lower barrier is never hit.",
                "Shark: capital guaranteed, participation as long as the upper barrier holds, otherwise a rebate.",
                "Barrier hit (Twin Win, Bonus): you end up like the stock.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "str-c5",
            "titre": "6. Exotic options",
            "contenu": r"""
Structured products are built from these blocks. In a structuring interview, you are expected to explain
**why** each one is cheaper or more expensive than a vanilla.

### Barrier options

They are activated (*knock-in*) or deactivated (*knock-out*) if the underlying hits a level $B$ during
their life. Four families: up-and-in, up-and-out, down-and-in, down-and-out. Fundamental relationship
(same strike, same barrier, same maturity, no rebate):

$$
\text{knock-in} + \text{knock-out} = \text{vanilla}
$$

A barrier therefore makes the option **cheaper** than the vanilla. Near the barrier, delta and gamma can
become very large, and a knock-out option can have **negative vega** (more vol increases the probability
of hitting the barrier).

### Digital (binary) options

A *cash-or-nothing* digital pays a fixed amount $Q$ if $S_T > K$. In Black-Scholes:

$$
\text{Digital call} = Q\, e^{-rT} N(d_2)
$$

In practice, it is replicated with a very tight **call spread**, which reveals its sensitivity to the
volatility **skew**. The conditional coupons of autocalls are digitals.

### Asian options

The payoff is based on the **average** price over a period. The average varies less than the final price:
the option is usually **cheaper** than a vanilla with the same strike, and less exposed to a price spike on
the last day. Commonly used in commodities and capital-guaranteed notes.

### Cliquets

The gain is the sum (or product) of **periodic** performances, each possibly capped and floored, e.g.
$\sum_{i} \min\big(\max(S_{t_i}/S_{t_{i-1}} - 1,\ \text{floor}),\ \text{cap}\big)$.
The strike resets every period: the investor "locks in" gains. These products are very sensitive to
**forward volatility**.

### Lookback

The payoff depends on the **maximum** (or minimum) reached by the underlying, e.g. $\max_t S_t - K$: you
buy "at the low" or sell "at the high". Always more expensive than a vanilla.

### Range accrual

The coupon accrues for each day a rate or an index stays **within a range**:
$\text{coupon} \times \frac{\text{days in range}}{\text{total days}}$. Equivalent to a series of daily
digitals. Market view: a quiet market.

### Basket, worst-of, best-of

- a call on a **basket** is cheaper than a basket of calls (diversification reduces the basket's
  volatility);
- a **worst-of** put is more expensive than a put on a single underlying, all the more so when correlation
  is low;
- a **best-of** call is more expensive than a call on a single underlying.

### Quanto

An option on a foreign underlying paid in another currency at an exchange rate fixed in advance: the
investor has no FX risk, but the price depends on the **correlation** between the underlying and the
currency.
""",
            "points_cles": [
                "Knock-in + knock-out = vanilla.",
                "Digital = Q · e^(−rT) · N(d₂), replicated by a tight call spread.",
                "Asian: average ⇒ less volatile ⇒ cheaper.",
                "Cliquet: sensitive to forward vol; lookback: always more expensive.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "str-c7",
            "titre": "7. Presenting a product: scenarios and method",
            "contenu": r"""
In a **sales** or **structuring** interview, you will often be asked: "A client wants… what would you
suggest?" or "Pitch me this product." Here is a method.

### 1. Start from the client's need

| Client need | Natural product |
|---|---|
| Lose nothing, benefit from the upside | Capital guaranteed, Shark |
| Regular income, accepts capital risk | Phoenix (memory), barrier reverse convertible |
| A high return, can wait | Athena |
| Thinks the market will move sharply | Twin Win |
| Flat market, wants better than a stock | Bonus, discount |
| Hedge an equity portfolio | Buy puts, put spread, collar |

### 2. Present the product in three sentences

1. **What the client gains** and in which scenario.
2. **What they risk** and in which scenario (the worst case, quantified).
3. **What they give up** to get this profile (dividends, upside beyond a level, liquidity).

Example for an 8-year memory Phoenix on an index, $6\%$ coupon, $70\%$ coupon barrier, $60\%$ protection:
"You receive $6\%$ a year as long as the index does not lose more than $30\%$, and missed coupons are
caught up. The product ends as soon as the index is back above its initial level on an annual date. If,
after 8 years, the index has lost more than $40\%$, you bear the whole fall. You give up the dividends and
any upside beyond the coupons."

### 3. Walk through the scenarios

Always at least three: **favourable**, **median**, **unfavourable**, quantified and with the **term** (a
quick autocall and a redemption at 100% after 10 years are not worth the same at all). Add **issuer
default** for every product.

### 4. Justify the parameters by the market

"The coupon is attractive today because implied volatility is high and rates make the zero-coupon
cheaper." Show that you link the product to **market conditions**: rates, volatility, dividends,
correlation, issuer spread.

### 5. Anticipate objections

- "What if the market falls 50%?" → the unfavourable scenario, straight up.
- "Why not just buy the index?" → conditional protection and a coupon in flat markets, in exchange for
  giving up dividends and strong upside.
- "Can I get out early?" → secondary market provided by the issuer, price depending on the market.

### Mistakes to avoid

- saying "capital guaranteed" without mentioning **issuer risk**;
- presenting a conditional coupon as a **guaranteed** coupon;
- forgetting the **cliff effect** below the barrier;
- ignoring the **term** when calculating the return.
""",
            "points_cles": [
                "Start from the client's need, not the product.",
                "Gain, risk, what is given up: three sentences.",
                "Quantified favourable / median / unfavourable scenarios, term included.",
                "Always mention issuer risk and the cliff effect.",
            ],
        },
    ],
    "quiz": [
        {"id": "str-q01", "type": "nombre",
         "question": r"Price of a 5-year zero-coupon bond with notional $100$, annual rate $3\%$? (2 decimals)",
         "reponse": 86.26, "tolerance": 0.05,
         "explication": r"$100 / 1.03^5 \approx 86.26$."},
        {"id": "str-q02", "type": "nombre",
         "question": r"Capital-guaranteed note: zero-coupon at $87$, margin $1$, ATM call at $20$ (in % of notional). "
                     r"Participation rate in %?",
         "reponse": 60, "tolerance": 0.5,
         "explication": r"Budget $= 100 - 87 - 1 = 12$, participation $= 12 / 20 = 60\%$."},
        {"id": "str-q03", "type": "qcm",
         "question": "Interest rates rise, all else equal. The participation of a capital-guaranteed note…",
         "choix": ["falls", "rises", "does not change", "becomes negative"],
         "reponse": 1,
         "explication": "The zero-coupon is cheaper: more budget is left for the options."},
        {"id": "str-q04", "type": "qcm",
         "question": "Implied volatility rises. Effect on the participation of a capital-guaranteed note?",
         "choix": ["It rises", "It falls", "No effect", "It only depends on rates"],
         "reponse": 1,
         "explication": "The calls bought are more expensive: the same budget buys fewer of them."},
        {"id": "str-q05", "type": "qcm",
         "question": "Which decomposition corresponds to a reverse convertible?",
         "choix": ["Zero-coupon + long call", "Zero-coupon + coupons − short put",
                   "Stock + long put", "Two calls with different strikes"],
         "reponse": 1,
         "explication": "The high coupon is financed by the put the investor implicitly sells."},
        {"id": "str-q06", "type": "nombre",
         "question": r"Discount certificate on a stock at $50$, cap at $55$. The call with strike $55$ is worth $3$. "
                     r"Certificate price?",
         "reponse": 47, "tolerance": 0.001,
         "explication": r"Discount $=$ stock $-$ call $= 50 - 3 = 47$."},
        {"id": "str-q07", "type": "qcm",
         "question": "Same strike, same barrier, same maturity, no rebate: a knock-in call plus a knock-out call are worth…",
         "choix": ["zero", "a vanilla call", "two vanilla calls", "a digital"],
         "reponse": 1,
         "explication": "In every scenario, exactly one of the two options is alive at maturity."},
        {"id": "str-q08", "type": "nombre",
         "question": r"Cash-or-nothing digital paying $100$ if $S_T > K$, zero rates, $N(d_2) = 0.45$. Price?",
         "reponse": 45, "tolerance": 0.001,
         "explication": r"$100 \times e^{0} \times 0.45 = 45$."},
        {"id": "str-q09", "type": "qcm",
         "question": "Why is an Asian option usually cheaper than a vanilla with the same strike?",
         "choix": ["It has a shorter maturity", "The average price is less volatile than the final price",
                   "It cannot finish in the money", "It has no vega"],
         "reponse": 1,
         "explication": "Averaging smooths out moves: the distribution of the effective underlying is narrower."},
        {"id": "str-q10", "type": "qcm",
         "question": "In a classic autocall with a protection barrier, the investor is mainly…",
         "choix": ["long a call", "short a down-and-in put", "long a put", "short an up-and-out call"],
         "reponse": 1,
         "explication": "They only lose capital if the underlying finishes below the barrier: that is a short down-and-in put."},
        {"id": "str-q11", "type": "qcm",
         "question": "Worst-of autocall on three stocks: what is the investor's exposure to correlation?",
         "choix": ["Short correlation", "Long correlation", "None", "Long only if vol falls"],
         "reponse": 1,
         "explication": "Low correlation increases the chance that one of the stocks falls: the investor prefers high correlation."},
        {"id": "str-q12", "type": "nombre",
         "question": r"Athena, $8\%$ annual coupon, autocall at $100\%$. The index is below its initial level in years "
                     r"1 and 2, at $103\%$ in year 3. Amount received (per 100)?",
         "reponse": 124, "tolerance": 0.001,
         "explication": r"Called in year 3 with accumulated coupons: $100 + 3 \times 8 = 124$."},
        {"id": "str-q13", "type": "qcm",
         "question": "What is the main difference between an Athena and a Phoenix?",
         "choix": ["The Athena has a protection barrier, the Phoenix does not",
                   "The Phoenix pays a conditional coupon even without an autocall; the Athena only pays on autocall or at maturity",
                   "The Phoenix is always capital guaranteed",
                   "The Athena has no early redemption"],
         "reponse": 1,
         "explication": "Both have an autocall and a barrier; only the way coupons are paid differs."},
        {"id": "str-q14", "type": "nombre",
         "question": r"Memory Phoenix, $7\%$ annual coupon, $70\%$ coupon barrier, $100\%$ autocall. "
                     r"Year 1: $65\%$. Year 2: $80\%$. Amount paid in year 2 (per 100)?",
         "reponse": 14, "tolerance": 0.001,
         "explication": r"Year-2 coupon plus the missed year-1 coupon: $2 \times 7 = 14$; no autocall ($80\% < 100\%$)."},
        {"id": "str-q15", "type": "nombre",
         "question": r"Athena, $60\%$ protection barrier at maturity, $100\%$ final trigger, never called. "
                     r"The index ends at $80\%$. Redemption (per 100)?",
         "reponse": 100, "tolerance": 0.001,
         "explication": "Between the barrier and the trigger: capital repaid, but no coupon."},
        {"id": "str-q16", "type": "nombre",
         "question": r"Same Athena, the index ends at $55\%$. Redemption (per 100)?",
         "reponse": 55, "tolerance": 0.001,
         "explication": "Below the barrier, the whole fall is borne (cliff effect): 55."},
        {"id": "str-q17", "type": "qcm",
         "question": "Compared with a fixed-trigger autocall, a step-down autocall…",
         "choix": ["has a higher coupon and a less likely autocall",
                   "has a more likely autocall and a lower coupon",
                   "no longer has a protection barrier",
                   "is capital guaranteed"],
         "reponse": 1,
         "explication": "The autocall trigger falls over time: a higher chance of being called, paid for with a lower coupon."},
        {"id": "str-q18", "type": "nombre",
         "question": r"Twin Win, $60\%$ lower barrier never hit. The stock ends at $75\%$. Redemption (per 100)?",
         "reponse": 125, "tolerance": 0.001,
         "explication": r"$100 \times (1 + |0.75 - 1|) = 125$: the fall becomes a gain."},
        {"id": "str-q19", "type": "nombre",
         "question": r"Same Twin Win, but the stock went through $55\%$ and ends at $75\%$. Redemption?",
         "reponse": 75, "tolerance": 0.001,
         "explication": "Barrier hit: the down-and-out puts are knocked out, you end up like the stock."},
        {"id": "str-q20", "type": "qcm",
         "question": "What is the decomposition of a Twin Win?",
         "choix": ["Zero-coupon + call", "Stock + 2 at-the-money down-and-out puts",
                   "Stock − call", "Zero-coupon − down-and-in put"],
         "reponse": 1,
         "explication": "If the barrier is never hit, the two puts pay back 2 × the fall, which turns −x into +x."},
        {"id": "str-q21", "type": "nombre",
         "question": r"Bonus $120\%$, $70\%$ barrier never hit, the stock ends at $110\%$. Redemption?",
         "reponse": 120, "tolerance": 0.001,
         "explication": r"$100 \times \max(1.20; 1.10) = 120$."},
        {"id": "str-q22", "type": "nombre",
         "question": r"Shark: $130\%$ upper barrier, $100\%$ participation, $5\%$ rebate. "
                     r"The stock rises to $135\%$ then ends at $125\%$. Redemption?",
         "reponse": 105, "tolerance": 0.001,
         "explication": "The upper barrier was hit: only the rebate is paid, 100 + 5."},
        {"id": "str-q23", "type": "qcm",
         "question": "Which product pays in a market stuck at 85% of its initial level for 8 years?",
         "choix": ["An Athena (autocall at 100%)", "A Phoenix (70% coupon barrier)",
                   "A capital-guaranteed note", "A Shark"],
         "reponse": 1,
         "explication": "The Phoenix pays its coupon as long as the index is above 70%; the Athena pays nothing without an autocall."},
        {"id": "str-q24", "type": "qcm",
         "question": "You are presenting a \"capital-guaranteed\" product to a client. Which risk must you always mention?",
         "choix": ["FX risk only", "The issuer's credit risk",
                   "None, the capital is guaranteed", "Interest rate risk at maturity"],
         "reponse": 1,
         "explication": "The product is the issuer's debt: the guarantee depends on its solvency."},
    ],
    "flashcards": [
        {"id": "str-f01", "recto": "Decomposition of a structured product",
         "verso": "Zero-coupon + options + issuer margin."},
        {"id": "str-f02", "recto": "Participation rate of a capital-guaranteed note",
         "verso": r"$p = (100 - ZC - \text{margin}) / C_{ATM}$"},
        {"id": "str-f03", "recto": "Reverse convertible", "verso": "Zero-coupon + coupons − put: the investor is a volatility seller."},
        {"id": "str-f04", "recto": "Discount certificate", "verso": r"Stock − call($K$) $=$ zero-coupon($K$) − put($K$)."},
        {"id": "str-f05", "recto": "Barrier parity", "verso": "Knock-in + knock-out = vanilla (same strike, barrier, maturity)."},
        {"id": "str-f06", "recto": "Black-Scholes price of a cash-or-nothing digital",
         "verso": r"$Q\, e^{-rT} N(d_2)$"},
        {"id": "str-f07", "recto": "Exposures of a bank selling worst-of autocalls",
         "verso": "Long volatility, short correlation."},
        {"id": "str-f08", "recto": "Why are capital-guaranteed notes rare when rates are zero?",
         "verso": "The zero-coupon costs almost 100: there is almost no budget left for options."},
        {"id": "str-f09", "recto": "Athena", "verso": "An autocall whose accumulated coupon is only paid on early redemption or at maturity."},
        {"id": "str-f10", "recto": "Phoenix",
         "verso": "An autocall paying a conditional coupon on each date if the underlying is above the coupon barrier, even without an autocall."},
        {"id": "str-f11", "recto": "Memory effect", "verso": "Unpaid coupons are caught up on the next date the condition is met."},
        {"id": "str-f12", "recto": "Cliff effect",
         "verso": "Below the protection barrier at maturity, the investor bears the whole fall from 100%, not just the part below the barrier."},
        {"id": "str-f13", "recto": "Step-down", "verso": "A falling autocall trigger: call more likely, lower coupon."},
        {"id": "str-f14", "recto": "Twin Win",
         "verso": r"$100 (1 + |x - 1|)$ if the lower barrier is never hit, otherwise $100\,x$; stock + 2 down-and-out puts."},
        {"id": "str-f15", "recto": "Bonus",
         "verso": r"$100 \max(\text{bonus}, x)$ if the barrier is never hit, otherwise $100\,x$; stock + down-and-out put."},
        {"id": "str-f16", "recto": "Shark",
         "verso": "Capital guaranteed + up-and-out call: participation as long as the upper barrier holds, otherwise a fixed rebate."},
        {"id": "str-f17", "recto": "Decrement index",
         "verso": "An index that deducts a fixed dividend every year: lower forward, higher coupon, structurally handicapped index."},
        {"id": "str-f18", "recto": "Cliquet", "verso": "Sum of capped/floored periodic performances; sensitive to forward volatility."},
        {"id": "str-f19", "recto": "Range accrual", "verso": "Coupon × the proportion of days the underlying stays within a range."},
        {"id": "str-f20", "recto": "Presenting a product in 3 sentences",
         "verso": "What the client gains, what they risk (quantified), what they give up."},
    ],
}
