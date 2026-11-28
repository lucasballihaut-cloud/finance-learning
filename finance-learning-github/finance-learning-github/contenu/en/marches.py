"""Module: Markets, roles and linear products."""

MODULE = {
    "id": "marches",
    "titre": "Markets, roles and linear products",
    "icone": "🌍",
    "statut": "complet",
    "resume": "Who does what on a trading floor, asset classes, exchange-traded and OTC markets, "
              "forwards, futures and swaps.",
    "chapitres": [
        {
            "id": "mar-c1",
            "titre": "1. Market participants and roles",
            "contenu": r"""
**Sell side and buy side.**
- The **sell side** (investment banks, brokers) provides services and liquidity:
  it quotes prices, executes orders and creates products.
- The **buy side** (asset managers, pension funds, insurers, hedge funds) invests
  its clients' money or its own.

**Front-office roles** (the ones targeted by internships and apprenticeships):

| Role | What they do | Key qualities |
|---|---|---|
| **Sales** | Manage relationships with institutional clients: understand their needs, pitch ideas and products, pass price requests to traders | Communication, market understanding, commercial sense |
| **Trader** | Manage a risk book: quote prices (*market making*), hedge positions, drive the P&L | Speed, risk management, mental maths, composure |
| **Structurer** | Design tailor-made products (structured products, hedging solutions) by combining simple building blocks | Creativity, command of derivatives, rigour |
| **Quant** | Pricing and risk models, trading tools, strategy research | Mathematics, probability, programming |
| **Portfolio manager / analyst (AM)** | Build and run portfolios for clients, analyse securities | Fundamental analysis, conviction, discipline |

People often distinguish **flow** trading (standard products, large volumes, thin margins) from
**exotic** trading (complex products, risks that are harder to hedge).

**Middle and back office**: risk control, official P&L, compliance, settlement.
They make sure the front office takes controlled risks and that trades are booked correctly.
""",
            "points_cles": [
                "Sell side = provides liquidity; buy side = invests.",
                "Sales ↔ clients, trader ↔ risk, structurer ↔ product, quant ↔ models.",
                "Flow: volume and speed; exotics: complex risks.",
            ],
        },
        {
            "id": "mar-c2",
            "titre": "2. Asset classes and market structure",
            "contenu": r"""
**Main asset classes**: equities, rates (government bonds, swaps), credit (corporate debt, CDS),
foreign exchange (FX), commodities. Each has its "cash" products (the asset itself) and its derivatives.

**Primary / secondary market.** On the primary market, an issuer raises money (IPO, bond issue).
On the secondary market, investors then trade existing securities with each other; this is where
day-to-day prices are formed.

**Exchange or OTC.**
- On an **exchange**, contracts are standardised and a **clearing house** stands between buyer and
  seller: it becomes the counterparty of each and requires **margin deposits**, which greatly
  reduces counterparty risk.
- **Over the counter (OTC)**, contracts are negotiated bilaterally and can be customised. Since the
  2008 crisis, a large share of standard OTC derivatives must also be centrally cleared.

**Bid-ask spread.** A market maker quotes a buying price (*bid*) and a selling price (*ask*).
The spread pays for the liquidity service and the risk taken; it is tight for very liquid assets
and wide for complex products.

**Liquidity and volatility** are two words you will be asked to define clearly:
liquidity is the ability to trade a large size quickly without moving the price much;
volatility measures how much prices move (annualised standard deviation of returns).
""",
            "points_cles": [
                "Clearing house: central counterparty + margin calls.",
                "OTC = tailor-made, bilateral.",
                "Bid-ask = the market maker's compensation.",
            ],
        },
        {
            "id": "mar-c3",
            "titre": "3. Forwards and futures",
            "contenu": r"""
A **forward** is a firm commitment to buy (or sell) an asset at a future date $T$ at a price $F_0$
set today. It costs nothing to enter. Buyer's payoff at maturity: $S_T - F_0$.

**Forward price by cash-and-carry.** Buying the asset today with money borrowed at rate $r$ and
holding it until $T$ replicates the forward. With $q$ the asset's yield (dividends):

$$
F_0 = S_0\, e^{(r - q)T}
$$

If $F_0$ were higher, you would sell the forward and buy the asset with borrowed money: a riskless
profit. If it were lower, you would do the opposite.

**FX.** For a pair quoted in domestic currency per unit of foreign currency
(e.g. EUR/USD in dollars per euro, domestic = USD):

$$
F_0 = S_0\, e^{(r_{dom} - r_{for})T}
$$

The currency with the higher interest rate trades at a forward discount: this is **covered interest
rate parity**.

**Futures.** Same logic as a forward, but a standardised, exchange-traded contract with a clearing
house and **daily margin calls**: gains and losses are settled every day (*mark-to-market*).
Counterparty risk is therefore very low.

**Contango / backwardation.** A market is in *contango* when futures trade above spot (positive cost
of carry: funding, storage), and in *backwardation* when they trade below (for example when holding
the physical asset brings a benefit, the *convenience yield*).
""",
            "points_cles": [
                "F₀ = S₀·e^((r − q)T).",
                "Futures: standardised + daily margin calls.",
                "Contango: futures > spot.",
            ],
        },
        {
            "id": "mar-c4",
            "titre": "4. Interest rate swaps",
            "contenu": r"""
An **interest rate swap** (IRS) is an exchange of cash flows: one party pays a **fixed rate** $K$,
the other pays a **floating rate** (e.g. €STR or Euribor) on the same notional for a given period.
The notional itself is not exchanged.

- The **fixed payer** gains if rates rise (pays a fixed rate and receives a floating rate that goes up).
- The **fixed receiver** gains if rates fall; the position looks like holding a fixed-rate bond.

**Swap rate.** At inception, $K$ is chosen so that the swap is worth zero: the present value of the
fixed leg equals that of the floating leg. With discount factors $DF(t_i)$ and year fractions $\tau_i$:

$$
K = \frac{1 - DF(t_n)}{\sum_{i=1}^{n} \tau_i\, DF(t_i)}
$$

(formula in the simple setting where the same curve is used for projection and discounting).

**What is it for?** A company with floating-rate debt can pay fixed on a swap to lock in its funding
cost. An investor can adjust portfolio duration without buying or selling bonds. A swap's DV01 is
close to that of a bond with the same maturity.
""",
            "points_cles": [
                "Par swap: zero value at inception.",
                "The fixed payer gains when rates rise.",
                "Fixed receiver ≈ long a bond.",
            ],
        },
        {
            "id": "mar-c5",
            "titre": "5. The equity market",
            "contenu": r"""
### Issuing and trading shares

- **Initial public offering (IPO)**: the company sells shares to the public on the primary market,
  with the help of banks (*Equity Capital Markets*). A **capital increase** issues new shares later.
- **Indices**: a representative basket (CAC 40, Euro Stoxx 50, S&P 500…), usually weighted by
  **free-float market capitalisation** (only shares that can actually be traded count).
- **ETF**: an exchange-traded fund that tracks an index; you buy it like a share.

### Orders

| Order | How it works | Risk |
|---|---|---|
| Market | Executed immediately at the best available price | Uncertain execution price if liquidity is thin |
| Limit | Executed only at a price equal to or better than the limit | May never be executed |
| Stop | Becomes a market order once a threshold is crossed | Used to cut a loss; execution can be far from the threshold |

Large institutional orders are often sliced by **algorithms** (VWAP, TWAP…) to limit their
**market impact**.

### Dividends and corporate actions

On the **ex-dividend date**, the share price drops by roughly the dividend amount: a share at $50$ €
paying a $2$ € dividend opens around $48$ € (all else equal). A 2-for-1 **stock split** halves the price
without changing the company's value.

### Short selling

Selling a share you do not own, after **borrowing** it (securities lending, against a fee). You buy it
back later to return it. Example: sell at $50$, buy back at $45$, borrowing fee $0.5$: profit $4.5$ per
share. The potential loss is unlimited if the price rises.

### Valuing a share (the basics)

- **P/E** (*price-to-earnings ratio*) $=$ price / earnings per share: how many years of earnings you pay.
- **Dividend yield** $=$ dividend / price.
- **EV/EBITDA**: enterprise value (market cap + net debt) divided by operating profit before
  depreciation and amortisation; lets you compare companies with different levels of debt.
- **Gordon growth model**: with an expected dividend $D_1$, a required return $r$ and a perpetual
  growth rate $g < r$:

$$
P_0 = \frac{D_1}{r - g}
$$

Example: $D_1 = 2$ €, $r = 8\%$, $g = 3\%$: $P_0 = 2 / 0.05 = 40$ €. The price is very sensitive to
$r - g$, which is why growth stocks react strongly to interest rates.
""",
            "points_cles": [
                "Ex-date: the price drops by roughly the dividend.",
                "Short selling: borrow the shares; potentially unlimited loss.",
                "Gordon: P = D₁/(r − g).",
                "Limit order: price guaranteed, execution not guaranteed.",
            ],
        },
        {
            "id": "mar-c6",
            "titre": "6. The foreign exchange market",
            "contenu": r"""
### Reading a quote

$\text{EUR/USD} = 1.1000$ means that **one euro is worth 1.10 dollars**. The euro is the **base**
currency, the dollar the **quote** currency. If EUR/USD goes up, the euro appreciates against the dollar.

- **Pip**: the fourth decimal ($0.0001$) for most pairs, the second ($0.01$) for yen pairs.
- **Spot**: delivery in 2 business days (T+2) for most pairs.
- **Cross rate**: $\text{EUR/JPY} = \text{EUR/USD} \times \text{USD/JPY}$, e.g. $1.10 \times 150 = 165$.

### Forwards and forward points

By covered interest parity, $F = S\, e^{(r_{quote} - r_{base})T}$ (quote-currency rate minus
base-currency rate). Desks quote **forward points** $F - S$, in pips.

Example: EUR/USD spot $1.1000$, $r_{USD} = 4\%$, $r_{EUR} = 2\%$, 1 year: $F \approx 1.1222$, i.e.
$+222$ pips. This is **not** a forecast that the euro will rise: it is the interest rate differential.

### Products

- **FX swap**: a simultaneous spot purchase and forward sale. Used to manage foreign-currency cash;
  it is one of the most traded instruments in the world.
- **NDF** (*non-deliverable forward*): a cash-settled forward (often in dollars) for currencies with
  restricted convertibility.
- **FX options**: quoted in volatility, with 25-delta risk reversals and butterflies.

### Client scenario: an exporter

A French company will receive $10$ M USD in 3 months and fears a fall in the dollar (a rise in
EUR/USD). The salesperson suggests it **sells the dollars forward** (buys euros forward) at the forward
rate, say $1.1000$:

| EUR/USD in 3 months | Unhedged | With the forward |
|---|---|---|
| $1.05$ | €$9.52$ m | €$9.09$ m |
| $1.10$ | €$9.09$ m | €$9.09$ m |
| $1.20$ | €$8.33$ m | €$9.09$ m |

The forward removes the risk, but also the potential gain. An **option** (buying a EUR call/USD put)
protects while keeping the upside, in exchange for a premium.
""",
            "points_cles": [
                "EUR/USD = 1.10: 1 euro is worth 1.10 dollars.",
                "Forward points = F − S, reflecting the rate differential.",
                "Cross rate: EUR/JPY = EUR/USD × USD/JPY.",
                "An exporter receiving USD sells the USD forward.",
            ],
        },
        {
            "id": "mar-c7",
            "titre": "7. Commodities and a day on the trading floor",
            "contenu": r"""
### What makes commodities special

- Futures are often **physically delivered**: a financial investor has to **roll** the position (sell
  the expiring contract, buy the next one) before delivery.
- **Roll yield**: in **contango** (futures above spot), rolling a long position costs money at each
  expiry; in **backwardation**, it earns money. Example: oil at $80$, 1-month future at $81$, 2-month
  at $82$: a buyer who rolls every month "loses" about $1$ per month if prices do not move.
- Prices are driven by physical supply and demand: inventories, weather, geopolitics, seasonality.

### A typical day on the trading floor

| When | What happens |
|---|---|
| Before the open | Reading the news and Asian markets, **morning meeting**: strategists' views, positions, the day's focus |
| Open | Sales call clients with ideas; traders adjust their hedges |
| During the day | Client price requests (**RFQ**), macro releases, continuous risk management |
| Close | **P&L** calculation, risk and limit checks by the middle office, preparing for the next day |

### Example of a price request

1. A client calls their salesperson: "Price to sell 10 M USD against EUR in 3 months?"
2. The salesperson asks the FX forwards trader for a quote.
3. The trader quotes a price (spot + forward points, plus a margin), taking into account their
   position and the size.
4. The salesperson passes it on; the client accepts ("done") or declines.
5. The trader hedges the new risk (for example by selling dollars spot and doing an FX swap).

Remember that **sales** owns the client relationship and information, and the **trader** owns the
price and the risk: in an interview, show that you understand how they work together.
""",
            "points_cles": [
                "Rolling a long position costs money in contango and earns in backwardation.",
                "RFQ: client → sales → trader → price → hedge.",
                "Morning meeting, the day's flow, P&L and risk control in the evening.",
            ],
        },
    ],
    "quiz": [
        {"id": "mar-q01", "type": "nombre",
         "question": r"$S_0 = 100$, $r = 3\%$, continuous dividend yield $q = 1\%$, $T = 1$ year. Forward price? (2 decimals)",
         "reponse": 102.02, "tolerance": 0.05,
         "explication": r"$100\, e^{0.02} \approx 102.02$."},
        {"id": "mar-q02", "type": "nombre",
         "question": r"EUR/USD spot $1.10$ (dollars per euro), $r_{USD} = 4\%$, $r_{EUR} = 2\%$ (continuous). "
                     r"1-year forward? (4 decimals)",
         "reponse": 1.1222, "tolerance": 0.001,
         "explication": r"Domestic = USD: $F = 1.10\, e^{0.04 - 0.02} \approx 1.1222$."},
        {"id": "mar-q03", "type": "qcm",
         "question": "What is the main difference between a future and a forward?",
         "choix": ["A future has no maturity date",
                   "A future is standardised, exchange-traded and subject to daily margin calls",
                   "A forward is always cash-settled", "A future costs a premium to buy"],
         "reponse": 1,
         "explication": "A future goes through a clearing house and settles gains and losses every day."},
        {"id": "mar-q04", "type": "qcm",
         "question": "What is the role of a clearing house?",
         "choix": ["To set asset prices", "To become the counterparty of every buyer and seller",
                   "To advise investors", "To issue bonds"],
         "reponse": 1,
         "explication": "By standing in the middle and requiring margin, it reduces counterparty risk."},
        {"id": "mar-q05", "type": "qcm",
         "question": "What is a par interest rate swap worth when it is signed?",
         "choix": ["The notional", "Zero", "The sum of the fixed coupons", "The DV01"],
         "reponse": 1,
         "explication": "The fixed rate is chosen so that both legs have the same value."},
        {"id": "mar-q06", "type": "qcm",
         "question": "A client thinks rates will rise. Which swap position should you suggest?",
         "choix": ["Receive fixed", "Pay fixed", "None, a swap does not depend on rates",
                   "Buy a long zero-coupon bond"],
         "reponse": 1,
         "explication": "Pay fixed and receive floating: the floating leg rises with rates."},
        {"id": "mar-q07", "type": "qcm",
         "question": "A market is in contango when…",
         "choix": ["futures trade above spot", "futures trade below spot",
                   "volatility is negative", "the yield curve is inverted"],
         "reponse": 0,
         "explication": "The cost of carry (funding, storage) pushes futures above spot."},
        {"id": "mar-q08", "type": "qcm",
         "question": "Which of these is on the buy side?",
         "choix": ["A bank market maker", "An asset management firm",
                   "A broker", "A clearing house"],
         "reponse": 1,
         "explication": "The buy side invests for its clients; the sell side provides them with liquidity and services."},
        {"id": "mar-q09", "type": "nombre",
         "question": r"A share trades at $50$ € the day before going ex-dividend on a $2$ € dividend. Theoretical opening price?",
         "reponse": 48, "tolerance": 0.001,
         "explication": "The dividend leaves the share's value: 50 − 2 = 48 (all else equal)."},
        {"id": "mar-q10", "type": "nombre",
         "question": r"Gordon model: expected dividend $2$ €, required return $8\%$, growth $3\%$. Share price?",
         "reponse": 40, "tolerance": 0.001,
         "explication": r"$2 / (0.08 - 0.03) = 40$ €."},
        {"id": "mar-q11", "type": "nombre",
         "question": r"Short sale at $50$ €, buyback at $45$ €, borrowing fee $0.5$ € per share. Profit per share?",
         "reponse": 4.5, "tolerance": 0.001,
         "explication": "50 − 45 − 0.5 = 4.5 €."},
        {"id": "mar-q12", "type": "nombre",
         "question": r"EUR/USD spot $1.1000$, $r_{USD} = 4\%$, $r_{EUR} = 2\%$ (continuous), 1 year. Forward points in pips?",
         "reponse": 222, "tolerance": 2,
         "explication": r"$F = 1.1\,e^{0.02} \approx 1.1222$: $+0.0222$, i.e. 222 pips."},
        {"id": "mar-q13", "type": "nombre",
         "question": r"EUR/USD $= 1.10$ and USD/JPY $= 150$. What is EUR/JPY?",
         "reponse": 165, "tolerance": 0.01,
         "explication": r"$1.10 \times 150 = 165$."},
        {"id": "mar-q14", "type": "qcm",
         "question": "A French exporter will receive 10 M USD in 3 months. How should it hedge its FX risk?",
         "choix": ["Buy USD forward", "Sell the USD forward against EUR", "Buy a EUR/USD put", "Do nothing"],
         "reponse": 1,
         "explication": "It is naturally long USD: it sells them forward to lock in its amount in euros."},
        {"id": "mar-q15", "type": "nombre",
         "question": r"The same exporter sold 10 M USD forward at $1.10$. How many euros does it receive (in €m, 2 decimals)?",
         "reponse": 9.09, "tolerance": 0.01,
         "explication": r"$10 / 1.10 \approx 9.09$ €m, whatever the exchange rate in 3 months."},
        {"id": "mar-q16", "type": "qcm",
         "question": "An investor long oil futures rolls the position every month in a contango market. If prices do not move…",
         "choix": ["they make money", "they lose money on every roll", "they break even", "they receive the oil"],
         "reponse": 1,
         "explication": "They sell the front contract cheaper than they buy the next one: the roll yield is negative."},
        {"id": "mar-q17", "type": "qcm",
         "question": "What is an NDF?",
         "choix": ["An FX option", "A cash-settled FX forward, with no delivery of the currencies",
                   "An index future", "An interest rate swap"],
         "reponse": 1,
         "explication": "Used for currencies with restricted convertibility: only the difference is settled, often in USD."},
    ],
    "flashcards": [
        {"id": "mar-f01", "recto": "Forward price of a stock with continuous dividend yield q",
         "verso": r"$F_0 = S_0\, e^{(r - q)T}$"},
        {"id": "mar-f02", "recto": "FX forward (covered interest parity)",
         "verso": r"$F_0 = S_0\, e^{(r_{dom} - r_{for})T}$"},
        {"id": "mar-f03", "recto": "Sell side vs buy side",
         "verso": "Sell side: banks and brokers providing liquidity and products. Buy side: managers who invest."},
        {"id": "mar-f04", "recto": "Contango and backwardation",
         "verso": "Contango: futures > spot. Backwardation: futures < spot."},
        {"id": "mar-f05", "recto": "Who gains on a swap when rates rise?",
         "verso": "The fixed-rate payer."},
        {"id": "mar-f06", "recto": "Definition of liquidity",
         "verso": "The ability to trade a large size quickly without moving the price much."},
        {"id": "mar-f07", "recto": "Effect of a dividend going ex", "verso": "The price drops by roughly the dividend amount on the ex-date."},
        {"id": "mar-f08", "recto": "Gordon growth model", "verso": r"$P_0 = D_1 / (r - g)$"},
        {"id": "mar-f09", "recto": "Limit order", "verso": "Price guaranteed (or better), execution not guaranteed."},
        {"id": "mar-f10", "recto": "Reading EUR/USD = 1.10", "verso": "1 euro (base currency) is worth 1.10 dollars (quote currency)."},
        {"id": "mar-f11", "recto": "Forward points", "verso": "F − S in pips; they reflect the rate differential, not a forecast."},
        {"id": "mar-f12", "recto": "Roll yield", "verso": "Cost (contango) or gain (backwardation) from rolling a long futures position."},
        {"id": "mar-f13", "recto": "RFQ", "verso": "Request for quote: the client asks for a price, sales passes it to the trader, who quotes and then hedges."},
    ],
}
