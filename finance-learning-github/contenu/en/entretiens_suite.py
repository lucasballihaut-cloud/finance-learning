"""Interview questions taken from the document "Questions d'entretien d'embauche finance de marché" (2021).

The document's answers were kept, corrected where they were wrong, updated (end of LIBOR and EONIA, DAX with 40
stocks…) and completed where they were missing. Same ids and order as contenu/entretiens_suite.py.
The "theme" field is an index into THEMES in contenu/en/entretiens.py.
"""

COMPORTEMENTAL, DERIVES, OPTIONS, STRATEGIES, GRECQUES, TAUX, STRUCTURES, MARCHES, RISQUE, GESTION, QUANT = range(11)


def _q(qid, typ, metiers, theme, question, corrige):
    return {"id": qid, "type": typ, "metiers": metiers, "theme": theme, "question": question, "corrige": corrige}


T, C = "Technical", "Behavioural"
TOUS = ["All"]

QUESTIONS_SUITE = [
    # ================================================================ Derivatives and linear products
    _q("ent-p01", T, TOUS, DERIVES, "What is a forward contract? What is the forward price?", r"""
A **forward contract** is an agreement between two parties to buy or sell an asset on a **future date**, at a **price
set today** (the forward price). Unlike an option, it is a **firm commitment**: both parties must carry out the exchange.

The **forward price** is not a forecast: it follows from no arbitrage (cash-and-carry). With no dividends,
$F_0 = S_0 e^{rT}$; it equals the spot plus the cost of carry. The contract costs nothing at inception.
"""),
    _q("ent-p02", T, ["Sales", "Trading"], DERIVES, "What is a forward? Give an example of how it is used.", r"""
A **forward** is a firm commitment, negotiated **over the counter** (OTC), to buy or sell an asset on a future date at an
agreed price $K$. Payoff at maturity: buyer $S_T - K$, seller $K - S_T$.

**Example**: a US treasurer will have to pay €$1$m in 6 months and fears a rise in the euro. They **buy euros forward**
for 6 months, say at $1.1000$ dollars per euro: whatever the rate in 6 months, they will pay 1.1 million dollars. The FX
risk is removed, but so is the gain if the euro falls.
"""),
    _q("ent-p03", T, TOUS, DERIVES, "What is the difference between a forward and a future?", r"""
| | Forward | Future |
|---|---|---|
| Market | Over the counter (OTC) | Exchange |
| Contract | Tailor-made | Standardised (size, expiries) |
| Counterparty | The bank opposite | The clearing house |
| Settlement | At maturity | **Daily** margin calls |
| Counterparty risk | Yes | Very low |
| Early exit | Difficult | Easy (sell the contract) |

With deterministic rates, both have the same theoretical price.
"""),
    _q("ent-p04", T, ["Trading", "Structuring", "Sales"], DERIVES,
       "How do you compute a forward price: stock without dividends, with dividends, currency?", r"""
By **cash-and-carry** (buy the underlying with borrowed money and carry it until $T$):

- stock with no dividends: $F_0 = S_0\, e^{rT}$;
- stock with a continuous dividend yield $q$: $F_0 = S_0\, e^{(r - q)T}$;
- currency (quoted in domestic currency per unit of foreign currency): $F_0 = S_0\, e^{(r_{dom} - r_{for})T}$.

Example: EUR/USD at $1.10$ (dollars per euro), US rate $4\%$, euro rate $2\%$, 1 year:
$F = 1.10\, e^{0.02} \approx 1.1222$. The currency with the higher rate trades at a forward discount.
"""),
    _q("ent-p05", T, ["Trading", "Sales"], DERIVES, "What is cash-and-carry?", r"""
It is the strategy that **replicates a forward**: buy the underlying **spot** with borrowed money, carry it (storage,
dividends received) and **sell it forward**.

- If the future trades **above** its theoretical price: buy spot, sell the future, riskless profit (*cash-and-carry*).
- If it trades **below**: sell spot (short), buy the future (*reverse cash-and-carry*).

This is what keeps the **basis** (future − spot) close to its theoretical value.
"""),
    _q("ent-p06", T, ["Trading", "Structuring"], DERIVES,
       "What is a repo rate? And what role do dividends play in a forward price?", r"""
**Repo** (repurchase agreement): you sell a security and agree to buy it back later; it is a **loan secured** by that
security. The **repo rate** is the rate on this financing.

- In equity derivatives, a stock's "repo" is the **cost (or income) of lending the shares**: it adds to the dividend in
  the carry, $F = S\, e^{(r - q - \text{repo})T}$ (a hard-to-borrow stock has a high repo and a lower forward).
- Beware a common confusion: the ECB's **main refinancing rate** (the "refi") is the rate at which it lends to banks
  against collateral, through repo-type operations, but it is not "the" market repo rate.

**Dividend**: the share of profits paid to shareholders. On the ex-date, the price drops by roughly the dividend.
Higher expected dividends **lower the forward**, so they lower call prices and raise put prices.
"""),
    _q("ent-p07", T, TOUS, DERIVES, "What do contango and backwardation mean?", r"""
- **Contango**: the **future trades above spot**. The normal case when the carry is positive (rates, storage): a
  well-supplied market.
- **Backwardation**: the **future trades below spot**. A tight market (low inventories, high *convenience yield*) or
  an asset with a high yield (large dividends).

Consequence for an investor who **rolls** long futures: they lose in contango (negative roll yield) and gain in
backwardation.

⚠️ The source document defined backwardation the wrong way round: in backwardation, the **spot price is higher** than
the future price.
"""),
    _q("ent-p08", T, ["Sales", "Trading"], DERIVES, "What is a CFD?", r"""
A **CFD** (*contract for difference*) is a contract between a client and a broker that exchanges the **price
difference** of an underlying (stock, index, currency, commodity) between opening and closing the position, **without
owning the asset**.

- Leverage: only a margin is posted.
- You can go long or short.
- Costs: spread, daily financing of positions.
- A very risky product for retail investors: in Europe, ESMA caps the leverage and requires warnings (most retail
  accounts lose money).
"""),
    _q("ent-p09", T, ["Sales", "Structuring"], DERIVES, "What is a warrant? How does it differ from an option?", r"""
A **warrant** is a security that gives, for a premium, the right to buy (call) or sell (put) an asset at a fixed price,
up to or on a given date.

| | Warrant | Listed option |
|---|---|---|
| Issuer | A **bank** (or the company itself) | A standardised exchange contract, between investors |
| Selling | The investor **can only buy** (no shorting the warrant) | You can buy or sell |
| Risk | Issuer credit risk | Clearing house |
| Liquidity | Provided by the issuer (market maker) | Order book |

Warrants issued by a company on its own shares create **new shares** on exercise (dilution).
"""),
    _q("ent-p10", T, ["Sales", "Trading"], DERIVES, "What is an option's leverage?", r"""
**Leverage** (or elasticity) measures by how many % the option price changes when the underlying moves by $1\%$:

$$
\text{elasticity} = \Delta \times \frac{S}{\text{option price}}
$$

Example: stock at $100$, call at $5$, delta $0.5$: elasticity $= 0.5 \times 100 / 5 = 10$. If the stock rises $1\%$,
the call gains about $10\%$.

It is **positive for a call**, **negative for a put** (the put gains when the stock falls). Leverage is higher for
out-of-the-money, short-dated options, but so is the probability of losing everything.
"""),

    # ================================================================ Options and pricing
    _q("ent-p11", T, TOUS, OPTIONS, "What is an option? Give the payoffs of long and short calls and puts.", r"""
An **option** gives the **right, not the obligation**, to buy (call) or sell (put) an underlying at a fixed price (the
strike $K$), on or up to a given date, for a **premium**.

| Position | Payoff at maturity |
|---|---|
| Long call | $\max(S_T - K, 0)$: exercised if $S_T > K$ |
| Short call | $-\max(S_T - K, 0) = \min(K - S_T, 0)$ |
| Long put | $\max(K - S_T, 0)$: exercised if $S_T < K$ |
| Short put | $-\max(K - S_T, 0) = \min(S_T - K, 0)$ |

The P&L subtracts (buyer) or adds (seller) the premium. The buyer loses at most the premium; a naked call seller has a
potentially unlimited loss.
"""),
    _q("ent-p12", T, TOUS, OPTIONS, "What is a vanilla option? An exotic option?", r"""
- **Vanilla**: a standard European or American call or put, whose payoff only depends on the underlying's final price.
- **Exotic**: anything more complex: a payoff that depends on the **path** (barrier, Asian, lookback), a **fixed
  amount** (digital), **several underlyings** (worst-of, best-of, basket), **another currency** (quanto), or several
  dates (cliquet, autocall).

Exotics trade mostly over the counter and are the building blocks of structured products.
"""),
    _q("ent-p13", T, TOUS, OPTIONS, "What does an option's premium consist of?", r"""
$$
\text{premium} = \text{intrinsic value} + \text{time value}
$$

- **Intrinsic value**: what **immediate** exercise would pay: $\max(S - K, 0)$ for a call, $\max(K - S, 0)$ for a put.
  Zero for an out-of-the-money option.
- **Time value**: the rest. It pays for the chance that the underlying moves favourably before expiry; it is highest
  **at the money**, rises with volatility and time, and tends to zero at expiry (theta).

Example: 100 call, spot 110, premium 14: intrinsic value 10, time value 4.
"""),
    _q("ent-p14", T, TOUS, OPTIONS, "European, American, Bermudan option: what are the differences?", r"""
- **European**: exercise **only at expiry**.
- **American**: exercise **at any time** up to expiry.
- **Bermudan**: exercise on **certain fixed dates** (e.g. every quarter); common for swaptions and callable bonds.

Value: American $\ge$ Bermudan $\ge$ European (more rights). But an **American call on a non-dividend-paying stock** is
worth exactly the European call: exercising early is never optimal.
"""),
    _q("ent-p15", T, ["Structuring", "Trading"], OPTIONS, "What is an Asian option?", r"""
An option whose payoff depends on the **average** price of the underlying over a period, e.g. $\max(\bar S - K, 0)$ (or,
as a variant, a strike equal to the average).

- **Cheaper** than a vanilla: the average is less volatile than the final price.
- Less sensitive to manipulation or a price spike on the last day.
- Widely used in **commodities** (an airline buys fuel all month long: the average price is what matters to it) and in
  some structured products.
"""),
    _q("ent-p16", T, ["Structuring", "Trading", "Quant"], OPTIONS,
       "What is a path-dependent option? A lookback option?", r"""
**Path-dependent**: the value at expiry depends on the **path** followed by the underlying, not just its final price.
Examples: barriers, Asians, lookbacks, cliquets, autocalls.

**Lookback**: the payoff depends on the **maximum or minimum** reached during the option's life.
- **fixed strike**: $\max(S_{max} - K, 0)$;
- **floating strike**: $S_T - S_{min}$ (you buy "at the low").

Always **more expensive** than a vanilla, since it pays at least as much in every scenario.
"""),
    _q("ent-p17", T, ["Structuring", "Trading", "Quant"], OPTIONS, "What is a barrier option?", r"""
An option that **appears** (*knock-in*) or **disappears** (*knock-out*) if the underlying hits a level $B$ during its
life: up-and-in, up-and-out, down-and-in, down-and-out.

- Relationship: **knock-in + knock-out = vanilla** (same strike, barrier and maturity, no rebate).
- A barrier therefore makes the option **cheaper**.
- Near the barrier, delta and gamma can become very large: hard to hedge.
- It is the building block of structured products: the **down-and-in** put sold by the investor in an autocall or a
  barrier reverse convertible.
"""),
    _q("ent-p18", T, ["Structuring", "Quant"], OPTIONS, "What is a digital option?", r"""
An option that pays a **fixed amount** if a condition is met at expiry, otherwise nothing:
- *cash-or-nothing*: pays $Q$ if $S_T > K$; Black-Scholes price $Q\, e^{-rT} N(d_2)$;
- *asset-or-nothing*: pays the underlying if $S_T > K$.

In practice it is hedged with a **tight call spread** around the strike, which makes it sensitive to the **skew**. Near
expiry and the strike, its delta explodes: a major risk for the seller. The conditional coupons of autocalls are
digitals.
"""),
    _q("ent-p19", T, ["Trading", "Structuring", "Quant"], OPTIONS,
       "Present the Black-Scholes model: formula, assumptions and limitations.", r"""
Published in **1973** by Fischer Black and Myron Scholes, extended by Robert Merton.

$$
C = S_0 N(d_1) - K e^{-rT} N(d_2), \qquad P = K e^{-rT} N(-d_2) - S_0 N(-d_1)
$$
$$
d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt T}, \qquad d_2 = d_1 - \sigma\sqrt T
$$

**Five inputs**: spot $S_0$, strike $K$, maturity $T$, risk-free rate $r$, volatility $\sigma$ (the only unobservable one).

**Assumptions**: geometric Brownian motion (log-normal returns), constant volatility and rates, no costs, continuous
trading, short selling allowed, no arbitrage.

**Limitations**: volatility is not constant (smile, skew), returns have **fat tails** and jumps (crashes), there are
transaction costs. The model remains the market's **language**: options are quoted in implied volatility.
"""),
    _q("ent-p20", T, ["Trading", "Quant"], OPTIONS, "What is the delta of an at-the-money call?", r"""
**About 0.5**, and slightly **more** than 0.5.

$\Delta = N(d_1)$ and, at the money ($S = K$), $d_1 = \dfrac{(r + \sigma^2/2)\,T}{\sigma\sqrt T} > 0$, so
$N(d_1) > 0.5$. Example: $\sigma = 20\%$, $T = 1$, $r = 0$: $d_1 = 0.1$ and $\Delta \approx 0.54$.

The delta of an at-the-money put is therefore about $-0.46$ (put delta $=$ call delta $- 1$).
In practice: you need about half a share per call to hedge small moves.
"""),
    _q("ent-p21", T, ["Quant", "Trading"], OPTIONS, "What are the three main methods for pricing an option?", r"""
1. **Closed-form formulas**: Black-Scholes and its variants (Black for rates, Garman-Kohlhagen for FX). Instant, but
   only for simple payoffs.
2. **Trees and partial differential equations**: binomial or trinomial trees, finite differences on the Black-Scholes
   PDE. Well suited to **American** options (compare continuation and exercise at each node).
3. **Monte Carlo**: simulate thousands of paths under the risk-neutral probability and average the discounted payoffs.
   Ideal for **path-dependent** and **multi-asset** options; error in $1/\sqrt N$.

For an American path-dependent option, they are combined: Monte Carlo with regression (the Longstaff-Schwartz method).
"""),
    _q("ent-p22", T, ["Quant"], OPTIONS, "What is Itô's lemma?", r"""
It is the "chain rule" of stochastic calculus. If $dS_t = \mu\,dt + \sigma\,dW_t$ and $f(t, S)$ is a smooth function:

$$
df = \left(\frac{\partial f}{\partial t} + \mu \frac{\partial f}{\partial S} + \frac12 \sigma^2 \frac{\partial^2 f}{\partial S^2}\right) dt + \sigma \frac{\partial f}{\partial S}\, dW_t
$$

The $\tfrac12 \sigma^2 f''$ term does not exist in ordinary calculus: it comes from $(dW_t)^2 = dt$.

**Classic example**: for $dS = \mu S\,dt + \sigma S\,dW$, with $f = \ln S$:
$d\ln S = (\mu - \tfrac12\sigma^2)\,dt + \sigma\,dW$, hence $S_T = S_0 \exp\big((\mu - \tfrac12\sigma^2)T + \sigma W_T\big)$.
It is the tool used to derive the Black-Scholes PDE.
"""),

    # ================================================================ Option strategies
    _q("ent-p23", T, ["Trading", "Sales", "Structuring"], STRATEGIES, "What is a straddle? When do you buy it, when do you sell it?", r"""
A **straddle** = a call and a put with the **same strike** and the same expiry.

- **Buy**: a bet on a **big move**, either way (earnings, an announcement). Maximum loss = sum of the premiums if the
  spot ends at the strike. Long gamma, long vega, negative theta: you gain if **realised** volatility exceeds the implied
  volatility paid.
- **Sell**: a bet on a **quiet** market; you collect the premiums and time decay (theta), but the loss is potentially
  unlimited.

Example: 100 call and put at $6$ each: breakevens $88$ and $112$.
"""),
    _q("ent-p24", T, ["Trading", "Sales"], STRATEGIES, "What is a strangle?", r"""
A **strangle** = a put with strike $K_1$ and a call with strike $K_2 > K_1$, usually both **out of the money**.

- **Buy**: like the straddle, a bet on a big move, but **cheaper**; a bigger move is needed to make money. The further
  apart the strikes, the less you pay and the more the price has to move.
- **Sell**: a bet that the price stays **within the range** $[K_1, K_2]$; gain limited to the premiums, potentially
  unlimited loss.

Example: 90 put ($2$) + 110 call ($2.5$): cost $4.5$, breakevens $85.5$ and $114.5$.
"""),
    _q("ent-p25", T, ["Trading", "Sales", "Structuring"], STRATEGIES, "What is a risk reversal?", r"""
Two meanings, to keep apart:

1. **In volatility** (a market measure): the implied volatility gap between a call and a put **with the same delta**,
   e.g. 25-delta: $RR = \sigma_{call\,25\Delta} - \sigma_{put\,25\Delta}$. It measures the **skew**: negative on equity
   indices (puts are more expensive).
2. **As a strategy**: buying an out-of-the-money call financed by selling an out-of-the-money put. A bullish position
   with little or no premium, but downside risk.

⚠️ The source document wrote "call vol + put vol": it is a **difference**, not a sum.
"""),
    _q("ent-p26", T, ["Trading", "Structuring"], STRATEGIES, "How do you replicate a future (or a forward) with options?", r"""
With **put-call parity**: $C - P = S_0 - K e^{-rT}$.

- **Long call + short put** with the same strike $K$ and expiry $T$: at maturity, you earn $S_T - K$ in every case, like
  a **forward buyer** at price $K$.
- **Short call + long put**: a forward **seller** position.

This is the **synthetic** (*long / short synthetic*). If $K$ equals the forward price, the net cost is zero. Traders use
it to arbitrage options against futures (conversions, reversals).
"""),
    _q("ent-p27", T, ["Trading", "Sales"], STRATEGIES, "What is a call spread? A put spread?", r"""
**Call spread (bull spread)**: buy a call $K_1$ and sell a call $K_2 > K_1$. A **moderately bullish** view. Lower cost
than the call alone; gain capped at $K_2 - K_1 - \text{cost}$.
Example: 100 call at $6$, 110 call at $2.5$: cost $3.5$, max gain $6.5$, breakeven $103.5$.

**Put spread (bear spread)**: buy a put $K_2$ and sell a put $K_1 < K_2$. A **moderately bearish** view.
Example: 100 put at $6$, 90 put at $2$: cost $4$, max gain $6$, breakeven $96$.

In both cases you get the same performance as the option alone up to the second strike, for a much smaller outlay.
"""),
    _q("ent-p28", T, ["Trading"], STRATEGIES, "What is a calendar spread?", r"""
Buying and selling options of the **same type and strike**, but with **different expiries**.

**Long calendar**: sell the short-dated option, buy the long-dated one.
- You gain if the spot stays **near the strike** at the short expiry (the short option loses its time value fast);
- **long vega** (you benefit from a rise in long-dated vol) and **short gamma** (you lose on a big move).

It is also a volatility **term-structure** trade: buy long-dated vol and sell short-dated vol when the curve is
inverted, betting on a return to normal.
"""),
    _q("ent-p29", T, ["Trading"], STRATEGIES, "What is an iron condor? An iron butterfly?", r"""
**Iron condor**: four options, same expiry, strikes $K_1 < K_2 < K_3 < K_4$: buy put $K_1$, sell put $K_2$, sell call
$K_3$, buy call $K_4$. It is a **short strangle** protected by a wider long strangle (or a bull put spread + a bear call
spread). Maximum gain = credit received, as a **plateau** between $K_2$ and $K_3$; limited loss.

**Iron butterfly**: same idea, but the put and call sold have the **same strike** (at the money): a protected **short
straddle**. The maximum gain is a **peak** at the central strike, higher but reached over a narrower zone.

Both are bets on a **quiet market**: short vega, short gamma, positive theta, limited risk.
"""),

    # ================================================================ Volatility and Greeks
    _q("ent-p30", T, TOUS, GRECQUES, "Historical and implied volatility: what is the difference?", r"""
- **Historical (realised) volatility**: the annualised standard deviation of **past** returns ($\sigma_{day}\sqrt{252}$).
  It measures what happened.
- **Implied volatility**: the volatility which, plugged into Black-Scholes, **gives back the market price** of an option.
  It reflects market expectations **and** supply and demand for options (a risk premium).

Implied vol is usually slightly **above** subsequent realised vol (option sellers demand a premium). It tends to **revert
to its mean** and rises sharply when equity markets fall. A long-gamma trader gains if realised exceeds the implied paid.
"""),
    _q("ent-p31", T, ["Trading", "Structuring", "Quant"], GRECQUES, "What are the volatility smile and skew?", r"""
If Black-Scholes were exact, all options on the same underlying with the same expiry would have the same implied
volatility. In practice, it **depends on the strike**:

- **Smile**: out-of-the-money options on **both sides** have higher vol than ATM; the curve looks like a smile. Typical
  of **FX**.
- **Skew**: an **asymmetric** curve. On **equity indices**, vol is higher for **low strikes**: strong demand for
  protective puts and crashes more frequent than the normal distribution predicts (fat tails). This is negative skew.

Adding maturity gives the **volatility surface**.
"""),
    _q("ent-p32", T, TOUS, GRECQUES, "What are the Greeks?", r"""
The sensitivities of an option's (or a portfolio's) price to its inputs:

| Greek | Sensitivity to | Long call | Long put |
|---|---|---|---|
| **Delta** $\partial V/\partial S$ | spot (speed) | $0$ to $1$ | $-1$ to $0$ |
| **Gamma** $\partial^2 V/\partial S^2$ | change in delta (acceleration) | $+$ | $+$ |
| **Vega** $\partial V/\partial \sigma$ | volatility | $+$ | $+$ |
| **Theta** $\partial V/\partial t$ | passage of time | $-$ (usually) | $-$ (usually) |
| **Rho** $\partial V/\partial r$ | rates | $+$ | $-$ |

An option buyer is **long gamma and long vega**, and pays **theta**; a seller, the opposite. Gamma is highest at the
money near expiry; vega at the money and for long maturities. A portfolio's Greeks are the **sum** of its options' Greeks.
"""),
    _q("ent-p33", T, ["Trading", "Quant"], GRECQUES, "How do you hedge an options portfolio? In what order?", r"""
**The order: vega and gamma first with options, delta last with the underlying.**

1. **Vega and gamma**: only **options** have them. You buy or sell options (often of different maturities, since vega
   increases with maturity and gamma decreases) to neutralise both.
2. **Delta**: last, with the **underlying** or futures (which have no gamma or vega). If you did it first, the options
   added afterwards would change the delta.
3. **Theta**: not hedged separately. It is tied to gamma: $\Theta + \tfrac12\sigma^2S^2\Gamma \approx rV$ for a
   delta-neutral position. A gamma-neutral portfolio therefore has little theta.

⚠️ The source document suggested "vega-hedging by selling shares": that is impossible, a share has no vega.
"""),
    _q("ent-p34", T, ["Trading", "Quant"], GRECQUES, "Why is a delta hedge alone not enough? Why aim for gamma neutrality?", r"""
Delta changes when the spot moves (that is gamma). An option seller is **short gamma**: to stay delta-neutral, they
must **buy when the market rises and sell when it falls**, always behind on big moves. On a jump (crash,
announcement), the hedge has no time to adjust: the loss is about $\tfrac12 \Gamma (\Delta S)^2$.

With **gamma close to zero**, delta stays stable: the hedge holds even on larger moves and needs rebalancing less often
(lower costs). Hence the value of also neutralising gamma, with options.
"""),

    # ================================================================ Rates and bonds
    _q("ent-p35", T, TOUS, TAUX, "What is a bond?", r"""
A **debt security** issued by a government, a company or a local authority to borrow on the markets. The investor lends
a **notional** and receives **coupons** (fixed or floating), then repayment at **maturity**.

- Price and yield move **in opposite directions**: if rates rise, a fixed-rate bond's price falls.
- Risks: **rates** (measured by duration), **credit** (issuer default, measured by the spread), liquidity, inflation.
- Coupon = yield ⇒ the bond trades at par.
"""),
    _q("ent-p36", T, ["Sales", "Trading", "Asset management"], TAUX, "What is a convertible bond?", r"""
A bond that the holder can **convert into shares** of the issuer, during certain periods, at a **conversion ratio** set in
advance.

$$
\text{convertible} \approx \text{straight bond} + \text{call on the issuer's stock}
$$

- For the issuer: a **lower** coupon than a straight bond (the investor pays for the option).
- For the investor: a **bond floor** (if the stock collapses, it remains a bond) and participation in the stock's rise.
- Sensitivities: rates, credit spread, share price, volatility. **Convertible arbitrage** (hedge funds) buys the
  convertible and shorts the stock to isolate cheap volatility.
"""),
    _q("ent-p37", T, TOUS, TAUX, "What is an interest rate swap? What is it used for?", r"""
An OTC contract in which two parties exchange, on the same **notional** (not exchanged), **fixed-rate** interest against
**floating-rate** interest (€STR, Euribor, SOFR), in the same currency.

- **Payer** (of fixed): pays the swap rate, receives floating; gains if rates **rise**.
- **Receiver**: the opposite; gains if rates **fall** (a position close to a fixed-rate bond).

**Uses**: a company with fixed-rate debt that expects **rates to fall** enters a **receive-fixed** swap: its debt becomes
synthetically floating. Conversely, floating-rate debt becomes fixed with a payer swap. Swaps are also used to manage a
portfolio's duration or to speculate.
"""),
    _q("ent-p38", T, ["Trading", "Sales", "Structuring"], TAUX, "What is a cross-currency swap? How does it differ from an FX swap?", r"""
**Cross-currency swap**: an exchange of **interest and notionals** in two currencies: notionals exchanged at the start,
interest during the swap's life, and notionals again at the end (at the same exchange rate). It is a **rates and FX**
derivative, over several years. Use: a European company that issues in dollars turns it into synthetic euro debt.

**FX swap**: a simultaneous spot purchase and forward sale of a currency, **with no periodic interest exchange**; the
rate differential is built into the forward price (forward points). It is a **treasury** instrument, usually short-term.
"""),
    _q("ent-p39", T, ["Trading", "Sales"], TAUX, "What is an OIS (overnight indexed swap)?", r"""
An interest rate swap whose floating leg is the **compounded overnight rate** over the period: **€STR** in euros (which
replaced EONIA, discontinued in January 2022), **SOFR** in dollars, **SONIA** in sterling.

- Often short maturities (a few months to a few years), but long ones exist.
- The OIS rate reflects **policy rate expectations**: it is the tool for reading what the market expects from the
  central bank.
- It is the **risk-free discounting** curve for collateralised derivatives.
"""),
    _q("ent-p40", T, ["Trading", "Structuring"], TAUX, "What is a swaption?", r"""
An **option on a swap**: the right, for a premium, to enter on a future date into a swap with set terms (fixed rate $K$,
maturity).

- **Payer swaption**: the right to **pay** fixed $K$; gains if rates **rise** (equivalent to a put on a bond).
- **Receiver swaption**: the right to **receive** fixed; gains if rates **fall**.

Notation "1y10y": a one-year option on a ten-year swap. Uses: hedging future debt, insurers and pension funds
(protection against falling rates), callable bonds. They are priced with the Black or Bachelier (normal volatility) model.
"""),
    _q("ent-p41", T, ["Trading", "Structuring", "Sales"], TAUX, "What are a cap, a floor, a caplet, a floorlet and an interest rate collar?", r"""
- **Caplet**: an option paying $\max(L - K, 0) \times$ notional $\times$ period length ($L$ = floating rate): a **call on
  a rate**.
- **Cap**: a series of caplets; it **caps** the rate paid by a floating-rate borrower.
- **Floorlet**: $\max(K - L, 0)$, a **put on a rate**; **floor**: a series of floorlets, it guarantees a **minimum rate**
  to a lender.
- **Collar**: buying a cap and selling a floor (for a borrower): the rate paid stays within a **range**, and the floor's
  premium funds the cap's.

Parity: cap − floor (same strike) = payer swap at rate $K$.
"""),
    _q("ent-p42", T, TOUS, TAUX, "What is LIBOR? Euribor? What replaced LIBOR?", r"""
- **LIBOR** (*London Interbank Offered Rate*): the rate at which large banks said they could borrow unsecured on the
  London interbank market, in several currencies. After the **manipulation scandal** (2012), it was discontinued: the
  last dollar publication was in **June 2023**.
- Replacements: **transaction-based overnight rates**: **SOFR** (dollar), **SONIA** (sterling), **€STR** (euro),
  **SARON** (Swiss franc), **TONA** (yen).
- **Euribor** (*Euro Interbank Offered Rate*): the euro area interbank rate (1, 3, 6, 12 months), **still published**
  after a reform of its methodology; it is the reference for many mortgages and swaps.
"""),
    _q("ent-p43", T, ["Trading", "Asset management", "Sales"], TAUX, "How does an inflation-linked bond work?", r"""
Its **notional is indexed** to a price index (US CPI for **TIPS**, French or euro area inflation for **OATi / OAT€i**,
RPI for UK *linkers*). The coupon, fixed in %, applies to the uplifted notional: coupons and redemption follow inflation.

**Example**: a 20-year TIPS of 1,000 dollars, $2.5\%$ coupon ($1.25\%$ per half-year), $4\%$ inflation a year. The
notional reaches $1{,}000 \times 1.02^{40} \approx 2{,}208$ dollars at maturity. First coupon: $1.25\% \times 1{,}020 =
12.75$ dollars; last: $1.25\% \times 2{,}208 \approx 27.60$ dollars.

**Deflation floor**: most issuers (United States, France, Germany…) repay **at least the original notional** at
maturity, even after a period of deflation.

Its yield is a **real yield**; its price falls when **real rates** rise.
"""),
    _q("ent-p44", T, ["Asset management", "Sales"], TAUX, "What is the impact of inflation on a portfolio?", r"""
Inflation **erodes purchasing power**: what matters is the **real return** $\approx$ nominal return − inflation (the
Fisher equation).

- A portfolio earning $4\%$ with $2.5\%$ inflation only grows wealth by $1.5\%$ a year.
- With $2.5\%$ inflation, a basket costing 100 costs $100 \times 1.025^{10} \approx 128$ ten years later.
- A money market fund or savings account earning less than inflation **makes you poorer**.

**Effects by asset class**: fixed-rate bonds suffer (rates rise); equities are mixed (rising costs, higher rates);
protection from inflation-linked bonds, real estate, commodities. When inflation dominates, equities and bonds can
fall **together** (2022).
"""),
    _q("ent-p45", T, ["Trading", "Asset management", "Sales"], TAUX,
       "How do you choose between an inflation-linked and a nominal bond? What are the risks of inflation-linked bonds?", r"""
You compare with **breakeven inflation**:

$$
\text{breakeven} \approx y_{nominal} - y_{real}
$$

Example: 10-year UK gilt at $2.5\%$, 10-year linker at $0.25\%$: breakeven $= 2.25\%$. If you think average inflation
will exceed $2.25\%$ over 10 years, the **linker** is more attractive; otherwise the **nominal** bond.

**Risks** of linkers: rising **real rates** (the price falls, even if inflation is high), deflation (cushioned by the
floor), lower liquidity than nominal bonds, indexation lag (the index is known a few months late). Held to maturity,
the bond repays the indexed notional.
"""),

    # ================================================================ Structured products
    _q("ent-p46", T, ["Structuring", "Sales"], STRUCTURES, "What is a structured product?", r"""
An investment whose return depends on an **underlying** (index, stock, rate…) according to a **formula set in advance**
(maturity, observation dates, coupons, protection level).

$$
\text{structured product} = \text{zero-coupon (rates part)} + \text{options} + \text{margin}
$$

Legally, it is usually **debt of the issuing bank** (EMTN, certificate): the investor therefore bears **credit risk** on
the issuer, even when the capital is "guaranteed".

The levers to make a product attractive: a bigger budget (high rates, long maturity, less protection) or cheaper
options (cap, barrier, worst-of, the investor selling an option).
"""),
    _q("ent-p47", T, ["Structuring", "Sales"], STRUCTURES, "What are the main families of structured products?", r"""
| Family | Principle | Examples |
|---|---|---|
| **Capital protection** | Capital repaid at maturity (excluding issuer default), with part of the upside | Capital guaranteed, Shark |
| **Yield enhancement** | High coupon or discount, capped gain, capital at risk | Reverse convertible, discount, autocalls |
| **Participation** | Track the underlying, sometimes with an extra feature | Tracker, bonus, Twin Win, outperformance |
| **Leverage** | Participation above 1, capital highly exposed | Warrants, turbos, mini-futures |

The further down the table, the higher the **risk** (and the potential). The choice depends on the client's need:
protection, income, exposure or speculation.
"""),
    _q("ent-p48", T, ["Structuring", "Sales"], STRUCTURES, "Explain how a barrier reverse convertible works.", r"""
$$
\text{BRC} = \text{zero-coupon} + \text{guaranteed coupons} - \text{down-and-in put}
$$

The investor receives a **high coupon whatever happens**, financed by selling a put that only activates if the
underlying hits the **barrier** (e.g. $70\%$).

At maturity:
1. **Barrier never hit**: capital repaid at $100\%$ + coupons.
2. **Barrier hit, but the underlying recovered above the strike** (often $100\%$): capital at $100\%$ + coupons.
3. **Barrier hit and the underlying below the strike**: redemption reduced by the whole fall (or delivery of shares)
   + coupons. Example: stock at $65\%$, $6\%$ coupon: $65 + 6 = 71$.

Profile: gain capped at the coupon, potentially large loss: the investor is a **volatility seller**.
"""),
    _q("ent-p49", T, ["Structuring", "Sales"], STRUCTURES, "European or American barrier: what is the difference? Which is riskier?", r"""
- **European barrier** (observed *at maturity*): the underlying is only checked **at expiry**.
- **American barrier** (**continuous** observation): the barrier is triggered if it is hit **at any time**, even intraday.
- Variant: **daily observation at the close** (discrete).

For the **investor** who has **sold** the barrier put (reverse convertible, autocall), the **American barrier is the
riskier**: a much higher chance of being hit. In return, the coupon is higher. The European barrier is more protective,
so the coupon is lower.
"""),
    _q("ent-p50", T, ["Structuring", "Sales"], STRUCTURES, "What is a term sheet?", r"""
A **short document** summarising the features of a product or transaction: issuer and rating, underlying, currency,
notional, dates (issue, observations, maturity), barriers and triggers, coupons, redemption formula, fees, ISIN code,
secondary market.

It is **indicative** before issue (*indicative term sheet*) and then final. For a product sold to retail investors in
Europe, it is complemented by a **KID** (key information document, PRIIPs). Interview reflex: always read the term sheet
before explaining a product, because formulas vary from issuer to issuer.
"""),
    _q("ent-p51", T, TOUS, STRUCTURES, "What is an ISIN code?", r"""
The **ISIN** (*International Securities Identification Number*, ISO 6166 standard) **uniquely** identifies a security
(share, bond, structured product, fund) worldwide.

- **12 characters**: 2 letters for the **country** of the issuer or depository (FR, US, DE, XS for international
  Eurobonds…), 9 characters for the national identifier, 1 **check digit**.
- Example structure: `FR` + 9 characters + 1 digit.

The same company can have several ISINs (shares, different bonds). The **ticker** (trading symbol), on the other hand,
depends on the exchange.
"""),
    _q("ent-p52", T, ["Structuring", "Quant", "Trading"], STRUCTURES, "What is a quanto option? How does it differ from a composite option?", r"""
**Quanto**: an option on a **foreign** underlying, paid in the investor's currency at an **exchange rate fixed in
advance** (often 1 to 1). Example: a call on Apple, quanto euro; if Apple rises by 10 dollars, the investor receives
€$10$. They are exposed to the stock, **not to FX**.

The price depends on the **correlation** between the stock and the currency: the bank adjusts the carry (the "quanto
adjustment", $-\rho\,\sigma_S\,\sigma_{FX}$ on the underlying's drift).

**Composite**: the strike and payoff are converted at the **current exchange rate**: the investor remains exposed to FX;
the relevant volatility is that of the stock **expressed in euros**.
"""),
    _q("ent-p53", T, ["Structuring", "Sales", "Trading"], STRUCTURES, "What is the difference between clean and dirty pricing?", r"""
- **Dirty**: the price **includes** the interest accrued since the last coupon. It is the amount actually paid.
- **Clean**: the price **excludes** accrued interest, which is computed and paid separately.

$$
\text{dirty} = \text{clean} + \text{accrued interest}
$$

Bonds are quoted clean so that the price does not jump mechanically at each coupon payment. Structured products can be
quoted either way: check the convention in the documentation before comparing prices.
"""),
    _q("ent-p54", T, ["Structuring", "Sales"], STRUCTURES,
       "Break down a Phoenix autocall. How do its price and coupon change if you modify its parameters?", r"""
$$
\text{Phoenix} = \text{zero-coupon} + \text{digitals (conditional coupons)} - \text{down-and-in put} \ (\text{+ early redemption})
$$

On each date: underlying above the **coupon barrier** (level A) → coupon; above the **autocall trigger** (B) → early
redemption; at maturity, below the **protection barrier** (C) → capital loss.

**Effect of the parameters on the coupon:**
- **Coupon barrier at 0%**: guaranteed coupon, so more expensive to fund → **lower coupon**.
- **Very high autocall trigger** (never called): the product lives to maturity; more potential coupons but longer
  exposure to the put. Net effect **uncertain**, it depends on the other parameters.
- **Memory effect**: missed coupons caught up → higher cost → slightly lower coupon.
- **Worst-of** on several stocks instead of one: higher risk (correlation, more chances of a fall) → **higher coupon**.
- Higher protection barrier, higher volatility, higher rates → higher coupon.
"""),
    _q("ent-p55", T, ["Structuring", "Sales"], STRUCTURES, "What is an Athena?", r"""
An **autocall** whose coupon is only paid **at redemption** (early or final), **accumulating** the coupons of all the
periods elapsed.

- On each observation date, if the underlying is above the **autocall trigger** (often $100\%$): redemption at $100\%$ +
  $n \times$ coupon, and the product ends.
- At maturity, if never called: capital repaid if the underlying is above the **protection barrier** (e.g. $60\%$),
  otherwise loss of the whole fall.

Example: $8\%$ coupon, called in year 3: $100 + 3 \times 8 = 124$. Difference with the **Phoenix**: the Phoenix pays a
conditional coupon on each date, even without an autocall, hence a lower annual coupon.
"""),

    # ================================================================ Markets, macro and current affairs
    _q("ent-p56", T, TOUS, MARCHES, "Name several stock indices.", r"""
| Index | What it contains |
|---|---|
| **CAC 40** | 40 large stocks on the Paris exchange |
| **SBF 120** | CAC 40 + the next 80 stocks |
| **Euro Stoxx 50** | 50 large euro area stocks |
| **DAX** | **40** German stocks (30 until 2021) |
| **FTSE 100** | 100 largest companies in London |
| **AEX** | Main Amsterdam stocks |
| **S&P 500** | 500 large US companies (NYSE and Nasdaq) |
| **Dow Jones** | 30 large US stocks, price-weighted (no longer just industrials) |
| **Nasdaq-100 / Nasdaq Composite** | 100 largest non-financial Nasdaq stocks / all Nasdaq stocks, very tech-heavy |
| **Nikkei 225** | 225 Japanese stocks, price-weighted |

Bonus: the **VIX** (implied volatility of the S&P 500). See also the 🌍 General knowledge tab.
"""),
    _q("ent-p57", T, TOUS, MARCHES,
       "Which market figures should you know before an interview (Euribor, Brent, EUR/USD, CAC 40, 10-year yield, policy rates)?", r"""
You are expected to know **today's levels** (check them that morning) and above all **their trend and what moves them**.
The standard list:

| Figure | What you should be able to say |
|---|---|
| **3-month Euribor** (LIBOR no longer exists) | Level, link with the ECB deposit rate |
| **Brent** (European benchmark) and **WTI** (US) | Price per barrel, the gap between them, OPEC+ decisions |
| **EUR/USD** | Level, trend, effect of the ECB/Fed rate differential |
| **CAC 40**, **S&P 500** | Level, year-to-date change |
| **10-year OAT**, **10-year Bund**, **OAT-Bund spread** | Level and what the spread says about French risk |
| **Policy rates**: ECB (deposit rate) and Fed (Fed funds target range) | Level, last decision, next meeting |
| **Leaders** | Fed: Kevin Warsh (since May 2026); ECB: Christine Lagarde (departure announced for February 2027) |

Quick sources: the ECB and Fed websites, the markets pages of the financial press. Leaders are in the 🌍 General
knowledge tab.
"""),
    _q("ent-p58", T, TOUS, MARCHES, "What is the effect of a policy rate cut on the equity market?", r"""
Usually **positive**, through three channels:

1. **Valuation**: future cash flows are discounted at a lower rate → higher present value, especially for **growth
   stocks** (distant cash flows) and real estate.
2. **Switching between investments**: money market and bond investments yield less → investors shift into equities
   (stronger demand).
3. **Economy**: cheaper credit → stronger consumption and investment → higher expected profits.

**Nuances**: everything depends on what was **priced in** (an expected cut is already in prices) and on the **reason**
for the cut: if the central bank cuts in an emergency because a recession is coming, equities can fall. **Banks** often
suffer from low rates (squeezed net interest margin).
"""),
    _q("ent-p59", C, TOUS, MARCHES, "What do you think of the current economy and its short-term outlook?", r"""
An **argued opinion** question: they assess how closely you follow the news and how you reason, not a "right" answer.

**2-minute structure:**
1. **Growth**: where are the main regions (United States, euro area, China)? Latest GDP, PMIs.
2. **Inflation and central banks**: inflation level, current rate cycle, next expected decisions.
3. **Markets**: what equities, long-term yields, the dollar and oil are pricing.
4. **Risks**: 2 concrete risks (geopolitics, public debt, credit, energy…).
5. **Your view**: a central scenario, and what would change your mind.

Prepare **recent figures** and a nuanced view; avoid political opinions.
"""),
    _q("ent-p60", C, ["Trading", "Sales", "Asset management"], MARCHES, "What do you think of OPEC?", r"""
**Facts to know:**
- **OPEC** (Organization of the Petroleum Exporting Countries, founded in 1960) brings together about a dozen countries
  including Saudi Arabia, Iraq, the UAE and Kuwait. **OPEC+** adds allies, including **Russia**, since 2016.
- It sets **production quotas** to influence prices; Saudi Arabia acts as the swing producer.

**What you should be able to analyse:**
- Announced **cuts** push Brent up and put the curve into **backwardation**;
- their effectiveness depends on members' **discipline** (quotas not always respected), non-OPEC production (US shale,
  Brazil, Guyana) and **demand** (China, energy transition);
- second-round effects: inflation, oil currencies (CAD, NOK), airlines, importing countries.

Conclude with a reasoned view: for example, real market power in the short term, but limited in the long term by
competing supply and the energy transition.
"""),
    _q("ent-p61", T, TOUS, MARCHES, "Which financial crises do you know? What caused them?", r"""
| Crisis | Main cause |
|---|---|
| **1929** | A credit-fuelled speculative bubble, then bank panics and the Great Depression |
| **1987 crash** | The Dow Jones fell 22.6% in one day; portfolio insurance selling into the fall |
| **Asian crisis (1997)** | Fixed exchange rates, dollar debts, capital outflows |
| **Russia and LTCM (1998)** | Russian default; a highly leveraged fund caught in the flight to quality |
| **Dot-com bubble (2000-2002)** | Valuations disconnected from profits |
| **Financial crisis (2007-2009)** | Securitised *subprime* mortgages, leverage, Lehman Brothers' bankruptcy |
| **Euro area sovereign debt (2010-2012)** | Greece, Ireland, Portugal…; ended with the ECB's "whatever it takes" |
| **Covid (2020)** | Health shock, economy shut down, massive interventions |
| **UK gilts (2022)** | A sharp rise in yields, leveraged LDI funds, margin calls |
| **SVB and Credit Suisse (2023)** | Interest rate risk and deposit flight; loss of confidence |

Choose **two crises** to tell in detail: causes, contagion mechanism, the authorities' response, the lesson for risk
(leverage, liquidity, rising correlations).
"""),
    _q("ent-p62", C, TOUS, MARCHES, "You have 1 million euros. What do you do with it?", r"""
There is no single right answer: they are testing your **method** and consistency.

1. **Ask the questions**: investment horizon? income needs? tolerance for losses? tax situation?
2. **Secure**: a cash reserve for emergencies.
3. **Allocate** according to the profile, for example for a long horizon: diversified global equities (low-cost ETFs),
   bonds (high-quality government and corporate), some real assets (real estate, gold), possibly a small riskier pocket
   on a well-argued **conviction**.
4. **Justify** with the market context: level of rates (do bonds yield enough?), equity valuations, currency.
5. **Manage**: diversification, low fees, periodic rebalancing.

Avoid "everything in one stock" without risk management; show that you think about return **and** risk.
"""),
    _q("ent-p63", T, TOUS, MARCHES, "What are direct and indirect FX quotation?", r"""
Two ways of expressing an exchange rate, from a given country's point of view:

- **Indirect** (French "au certain"): you fix **one unit of the domestic currency** and give its value in foreign
  currency. For a European, EUR/USD $= 1.10$: **1 euro = 1.10 dollars**. This is the euro area convention.
- **Direct** (French "à l'incertain"): you fix **one unit of foreign currency** and give its value in domestic currency:
  **1 dollar = 0.909 euros** $(= 1 / 1.10)$.

On the market, the **base** currency is the first in the pair (EUR in EUR/USD); the quote gives the number of units of
the quote currency per unit of base. If EUR/USD rises, the euro appreciates.
"""),

    # ================================================================ Risk and regulation
    _q("ent-p64", T, TOUS, RISQUE, "Under Basel III, how much capital must a bank hold?", r"""
As a percentage of **risk-weighted assets** (RWA):

| Requirement | Minimum |
|---|---|
| **CET1** (core capital: shares, reserves) | 4.5% |
| **Tier 1** (CET1 + hybrid instruments) | 6% |
| **Total** (Tier 1 + Tier 2) | 8% (the former Basel II "Cooke/McDonough ratio") |
| **Conservation** buffer (in CET1) | + 2.5%, i.e. **7% CET1** |
| **Countercyclical** and **systemic** buffers | 0 to 2.5% and 1 to 3.5% |

On top of these: a **leverage ratio** (Tier 1 / total exposure $\ge 3\%$), the **LCR** and **NSFR** liquidity ratios,
and a bank-specific requirement set by the supervisor (Pillar 2).

⚠️ Tier 2 is not "Tier 1 + …": it is a **separate** category (subordinated debt, some provisions) added to Tier 1 to
form total capital.
"""),
    _q("ent-p65", T, ["Trading", "Sales", "Structuring"], RISQUE, "What is a CDS?", r"""
A **Credit Default Swap** is **insurance against the default** of an issuer (company or government):

- the **protection buyer** pays a periodic premium (the CDS **spread**, in basis points per year);
- if a **credit event** occurs (default, restructuring…), the **seller** pays the loss: $(1 - R) \times$ notional, with
  $R$ the recovery rate (set by an auction).

Buying protection = being **short credit** (you gain if the issuer's quality deteriorates). You can buy a CDS without
owning the bond (a speculative position). The **iTraxx** (Europe) and **CDX** (United States) indices cover baskets of
issuers. A risk to keep in mind: that of the protection seller (the AIG case in 2008).
"""),
    _q("ent-p66", T, ["Trading", "Quant", "Structuring"], RISQUE, "How do you price a CDS?", r"""
The spread is set so that both legs have the **same present value**:

- **premium leg**: $s \times \sum_i \tau_i\, DF(t_i)\, Q(t_i)$ (premiums paid as long as there has been no default;
  $Q$ = survival probability);
- **protection leg**: $(1 - R) \times \sum_i DF(t_i)\,\big(Q(t_{i-1}) - Q(t_i)\big)$.

With a constant default intensity $\lambda$ ($Q(t) = e^{-\lambda t}$), you get the **credit triangle**:

$$
s \approx \lambda\,(1 - R)
$$

Example: $\lambda = 2\%$, $R = 40\%$: $s \approx 120$ bp. Conversely, $\lambda$ is **calibrated** on market spreads
($\lambda \approx s / (1 - R)$). In practice, standard CDS have a fixed coupon (100 or 500 bp) and an *upfront* payment
offsets the gap with the market spread.
"""),

    # ================================================================ Asset management
    _q("ent-p67", T, ["Asset management"], GESTION, "What is the difference between traditional (benchmarked) and alternative management?", r"""
- **Traditional management**: invests in a defined asset class and compares its performance with a **benchmark index**.
  It can be **passive** (replicating the index) or **active** (stock picking, allocation) to beat it. The market's
  direction explains most of the result.
- **Alternative management**: targets an **absolute** return, with low correlation to markets. It uses a wider toolkit:
  **short selling**, **leverage**, derivatives, arbitrage. The investor is exposed to the **manager's skill** more than
  to the market. Examples: hedge funds, private equity, real estate, infrastructure.

Metrics: tracking error and information ratio for traditional management; Sharpe ratio, drawdown, correlation to
markets for alternatives.
"""),
    _q("ent-p68", T, ["Asset management", "Trading"], GESTION, "What is a hedge fund?", r"""
An **alternative investment fund**, usually reserved for professional investors, that seeks an **absolute** return by
freely using short selling, **leverage** and derivatives. Typical fees: management fee + **performance fee** (historically
"2 and 20").

**Main strategies:**
- **Long/short equity** (and market neutral);
- **Global macro** (bets on rates, currencies, commodities);
- **Event-driven** (mergers, restructurings);
- **Relative value / arbitrage** (convertibles, rates, volatility);
- **CTA / managed futures** (trend following);
- **Quantitative** (statistical models).

Despite the name (*hedge*), many take significant risks: liquidity and leverage are the points to watch (LTCM, Archegos).
"""),
    _q("ent-p69", T, ["Asset management", "Structuring"], GESTION, "What is cushion management? CPPI? OBPI?", r"""
Techniques to **guarantee a minimum capital** (the **floor**) while benefiting from rising risky assets.

**Cushion** = portfolio value − floor (present value of the capital to guarantee).

**CPPI** (*constant proportion portfolio insurance*): invest a **multiple** of the cushion in the risky asset:
$$
\text{exposure} = m \times (V - \text{floor})
$$
Example: $V = 100$, floor $= 85$, $m = 4$: $60$ in equities, $40$ in money market. If equities rise, exposure increases;
if they fall, it decreases. Risks: **cash-lock** (after a sharp fall, the cushion drops to zero and the portfolio stays
in money market until maturity) and **gap risk** (a fall too fast to cut exposure in time).

**OBPI** (*option based portfolio insurance*): a **zero-coupon** guaranteeing the capital + **calls** bought with the rest
(a capital-guaranteed note). Static, no cash-lock risk, but participation depends on option prices.
"""),
    _q("ent-p70", T, ["Asset management", "Sales"], GESTION, "What is a tracker (ETF)?", r"""
An **exchange-traded index fund**: it **replicates an index's performance** (CAC 40, S&P 500, bonds, gold…) and trades on
an exchange like a share.

- **Physical replication** (holding the index's securities) or **synthetic** (through a total return swap with a bank).
- **Very low fees**, instant diversification, liquidity.
- **Authorised participants** create or redeem units to keep the price close to net asset value.
- Quality measures: **tracking error** (how differently it behaves from the index) and **tracking difference** (the
  performance gap, mostly due to fees).

Passive management has taken a major share of global assets.
"""),
    _q("ent-p71", T, ["Asset management", "Sales"], GESTION, "Name different types of funds (UCITS) and leveraged instruments.", r"""
**UCITS funds** (European framework; French "OPCVM"):
- **SICAV** (open-ended investment company): the investor becomes a **shareholder** of the company, with voting rights;
- **FCP** (mutual fund without legal personality): **co-ownership** of securities; the investor holds **units**, without
  voting rights; run by an asset management company;
- **ETF**: an exchange-traded index fund (often structured as a SICAV or an FCP).
They are classified by investment policy: money market, bond, equity, diversified.

**Leveraged instruments**: options and warrants, futures, **CFDs**, turbos and leveraged certificates, margined spot FX
(forex), leveraged ETFs.
"""),
    _q("ent-p72", C, ["Asset management", "Sales", "Trading"], GESTION,
       "Have you ever taken a position in stocks? Which ones and why?", r"""
They are testing your **investor reasoning**, real or hypothetical. Prepare **a long position and, if possible, a short
one**, with:

1. **The thesis** in one sentence (e.g. a new product that will accelerate growth; or steadily declining results, hence a
   short sale).
2. **The arguments**: growth, margins, valuation versus peers, catalyst.
3. **Risk management**: position size, exit level (stop-loss), what would invalidate the thesis.
4. **The outcome**: what happened, what you learned (including from a mistake).

Tip: prepare a one-page **sheet** per position that you can offer the recruiter. See also the question "Pitch me a stock".
"""),

    # ================================================================ Quant and programming (VBA)
    _q("ent-p73", T, ["Quant", "Structuring", "Trading"], QUANT, "In VBA, what do Option Explicit and Option Base 1 mean?", r"""
- **`Option Explicit`** (at the top of a module): forces you to **declare all variables** (`Dim x As Double`). A typo in a
  variable name causes a compile error instead of silently creating a new empty variable: the code is cleaner and errors
  are easier to find.
- **`Option Base 1`**: arrays declared without a lower bound start at index **1** instead of **0** (`Dim t(5)` then
  holds 5 elements, from 1 to 5). You can also write explicitly `Dim t(1 To 5)`.
"""),
    _q("ent-p74", T, ["Quant", "Structuring", "Trading"], QUANT, "In VBA, how do you draw a chart? How do you print?", r"""
**Chart**: create a chart object and give it a data range.

```vb
Sub DrawChart()
    Dim ch As ChartObject
    Set ch = ActiveSheet.ChartObjects.Add(Left:=300, Top:=20, Width:=400, Height:=250)
    ch.Chart.SetSourceData Source:=Range("A1:B20")
    ch.Chart.ChartType = xlLine
    ch.Chart.HasTitle = True
    ch.Chart.ChartTitle.Text = "Option price"
End Sub
```

**Print**: `ActiveSheet.PrintOut` (or `ch.Chart.PrintOut` for the chart alone). You can first set up the page with
`ActiveSheet.PageSetup` (orientation, print area).
"""),
    _q("ent-p75", T, ["Quant", "Structuring"], QUANT, "In VBA, how do you create a structure (user-defined type)?", r"""
With **`Type ... End Type`**, declared at the top of a module (outside any procedure). It groups several fields into a
single variable:

```vb
Type VanillaOption
    Strike As Double
    Maturity As Double
    IsCall As Boolean
End Type

Sub Example()
    Dim opt As VanillaOption
    opt.Strike = 100
    opt.Maturity = 1
    opt.IsCall = True
End Sub
```

⚠️ The source document mentioned "Private Structure": that is **VB.NET** syntax, not VBA.
"""),
    _q("ent-p76", T, ["Quant", "Structuring"], QUANT, "What is a class module in VBA?", r"""
A special kind of module (`.cls` extension) that **defines a class**: its **properties** (data), its **methods**
(procedures and functions) and possibly its **events**. You then create **objects** of that class:

```vb
' Class module named COption
Public Strike As Double
Public Function Payoff(spot As Double) As Double
    Payoff = Application.Max(spot - Strike, 0)
End Function

' In a standard module
Sub Test()
    Dim c As New COption
    c.Strike = 100
    Debug.Print c.Payoff(112)   ' prints 12
End Sub
```

Benefit: organising pricing code (one class per product), reusing it and testing it more easily.
"""),
    _q("ent-p77", T, ["Quant", "Structuring"], QUANT, "What is the difference between a procedure (Sub) and a function (Function)?", r"""
- A **procedure** (`Sub`) **carries out actions** (changing cells, creating a chart) but **returns no value**.
- A **function** (`Function`) **returns a value**: it can be used in another procedure, or directly **in an Excel cell**
  like a formula.

```vb
Function CallIntrinsic(spot As Double, strike As Double) As Double
    CallIntrinsic = Application.Max(spot - strike, 0)
End Function
' In Excel: =CallIntrinsic(A1, B1)
```

Both can take **parameters**.
"""),
    _q("ent-p78", T, ["Quant", "Structuring"], QUANT, "How do you write a While loop and a For loop in VBA?", r"""
**For**: you know the number of iterations ("for i from 1 to n").

```vb
Dim i As Long, total As Double
For i = 1 To 10
    total = total + Cells(i, 1).Value
Next i
```

**While**: you repeat **as long as a condition is true** (the number of iterations is not known in advance).

```vb
Dim row As Long
row = 1
Do While Cells(row, 1).Value <> ""
    row = row + 1
Loop
```

There is also `For Each` (loop over the cells of a range) and `Do ... Loop Until`. Watch out for **infinite loops** if
the condition never becomes false.
"""),
]
