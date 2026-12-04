"""Module: Commodities."""

MODULE = {
    "id": "commodities",
    "titre": "Commodities",
    "icone": "🛢️",
    "statut": "complet",
    "resume": "Energy, metals, agriculture: participants and exchanges, price formation, the futures curve "
              "(contango, backwardation, roll yield), spreads (crack, spark, crush), hedging, gold, investing.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "com-c1",
            "titre": "1. Overview: products, exchanges, participants",
            "contenu": r"""
### The main families

| Family | Examples | Benchmark exchanges and contracts | Units |
|---|---|---|---|
| **Energy** | Crude oil, refined products (gasoline, diesel, jet fuel), natural gas, power, coal | Brent (ICE), WTI (NYMEX), TTF gas (Europe), Henry Hub (United States) | Barrel ($\approx 159$ litres), MMBtu, MWh |
| **Precious metals** | Gold, silver, platinum, palladium | COMEX, London over-the-counter market | Troy ounce ($31.1$ g) |
| **Base metals** | Copper, aluminium, nickel, zinc | **LME** (London Metal Exchange), COMEX | Tonne |
| **Agriculture: grains and oilseeds** | Wheat, corn, soybeans, rapeseed | CBOT (Chicago), Euronext (milling wheat) | Bushel, tonne |
| **Agriculture: *softs*** | Coffee, cocoa, sugar, cotton | ICE | Pound, tonne |
| **Livestock** | Cattle, hogs | CME | Pound |
| **Emissions** | CO₂ allowances (EU ETS) | ICE Endex | Tonne of CO₂ |

The two benchmark crudes: **Brent** (North Sea, the benchmark for most of the world's oil) and **WTI**
(*West Texas Intermediate*, delivered at Cushing, in the United States).

### Physical versus financial

Commodities are **physical** goods: they have to be produced, transported, stored and insured. Many futures
provide for **physical delivery**, so financial investors must close or roll their positions before expiry.

### Participants

- **Producers** (oil companies, miners, farmers): sell forward to secure their revenue.
- **Consumers** (airlines, refiners, manufacturers, food companies): buy forward to secure their costs.
- **Traders** (*trading houses* such as Vitol, Trafigura, Glencore, Gunvor, Cargill): buy, transport, store
  and resell; they profit from differences in location, time and quality.
- **Banks**: hedging for clients, trade finance, derivatives.
- **Investors**: index funds, systematic funds (CTAs), specialist hedge funds.

### Roles in a bank

Commodities sales and traders (often split by energy, metals and agriculture), structurers of hedging
solutions for corporates, trade finance, commodity analysts and strategists.
""",
            "points_cles": [
                "Energy, precious metals, base metals, agriculture, livestock, emissions.",
                "Benchmarks: Brent and WTI (oil), TTF and Henry Hub (gas), LME (metals).",
                "Physical goods: storage, transport, delivery.",
                "Producers sell forward, consumers buy forward, traders connect the two.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "com-c2",
            "titre": "2. What moves prices",
            "contenu": r"""
Commodity prices are set first and foremost by **physical supply and demand**, with one particular feature:
in the short term, both react very little to price (you cannot build a mine or change your boiler in a
month). Hence **very volatile** prices.

### Supply side

- **Producer decisions**: for oil, the quotas of **OPEC+** (OPEC and allies, including Russia).
- **Geopolitics**: conflicts, sanctions, shipping routes (straits, canals).
- **Weather and climate**: harvests, droughts, frost; cold snaps for gas.
- **Production costs**: in the long run, the price tends towards the **marginal cost** of the most
  expensive producer that is needed (the "cost curve").
- **Past investment**: years of underinvestment reduce future supply.

### Demand side

- **Global growth**, especially Chinese growth for metals (China consumes a major share of the world's copper).
- **Seasonality**: heating in winter (gas), driving in summer (gasoline), harvests.
- **Energy transition**: growing demand for copper, lithium, nickel; uncertainty about oil in the long term.
- **Substitution**: switching from gas to coal when gas is too expensive, for example.

### Inventories, the key variable

**Low** inventories make the market tight: spot prices rise more than forward prices (the curve moves into
**backwardation**). **High** inventories weigh on prices and put the curve in **contango**. Traders follow
weekly inventory releases (e.g. US oil inventories).

### The dollar and rates

Most commodities are priced in **dollars**: a weak dollar makes them cheaper for other countries and supports
demand (a frequent but not systematic inverse relationship). High real rates increase the cost of holding
inventories and weigh especially on **gold**.

### Scenarios

| Event | Typical effect |
|---|---|
| OPEC+ announces a surprise production cut | Oil ↑, curve further into backwardation |
| Slowdown in the Chinese economy | Copper and iron ore ↓ |
| Drought in a major producing region | The grains concerned ↑ |
| Mild winter in Europe | European gas ↓, high inventories |
| Sharp fall in the dollar | Support for most commodities |
| Geopolitical crisis on a major shipping route | Oil and freight ↑, risk premia |
""",
            "points_cles": [
                "Supply and demand barely react in the short term ⇒ high volatility.",
                "Low inventories ⇒ backwardation; high inventories ⇒ contango.",
                "Long term: the price tends towards the marginal cost of production.",
                "Weak dollar ⇒ frequent support for commodities.",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "com-c3",
            "titre": "3. The futures curve: contango, backwardation and roll yield",
            "widget": "courbe_commodity",
            "contenu": r"""
### The forward price

Holding a commodity costs **funding** ($r$) and **storage** ($u$), but earns a **convenience yield** ($y$):
the benefit of having the physical good at hand (avoiding a supply disruption). Hence:

$$
F = S\, e^{(r + u - y)\,T}
$$

- **Contango**: $F > S$ ($r + u > y$). A well-supplied market, high inventories.
- **Backwardation**: $F < S$ ($y > r + u$). A tight market, immediate physical supply is worth more.

Example: oil at USD $80$, $r = 4\%$, storage $2\%$, convenience yield $1\%$: 1-year future
$= 80\, e^{0.05} \approx$ USD $84.10$ (contango).

### The return of a futures investor

An investor who keeps a long position by **rolling** futures earns:

$$
\text{Total return} \approx \text{change in spot price} + \text{roll yield} + \text{collateral return}
$$

- The **roll yield** is **negative in contango** (you sell the front contract cheaper than you buy the
  next one) and **positive in backwardation**.
- The **collateral return**: unused cash (only the margin is posted) is invested at the short-term rate.

Example: spot stable at $80$, 1-month future at $81$. Every month, the long investor sells the contract,
which converges to $80$, and buys the next one at $81$: they lose about USD $1$ a month, i.e. more than
$14\%$ a year, **without the spot price moving**.

### An extreme case: negative WTI (April 2020)

On 20 April 2020, the day before expiry, the May WTI contract settled at USD $-37.63$ a barrel. With demand
collapsing (the pandemic) and storage at Cushing almost full, holders of long contracts who could not take
delivery had to pay to get rid of them. Lesson: a physically delivered future is **not** a financial asset
like any other, and storage can become the decisive constraint ("super-contango").

### Reading a curve in an interview

- Steep positive slope: oversupply, storage is profitable (*cash-and-carry*: buy spot, store, sell forward).
- Negative slope: tightness, the market pays to get the product right away.
- Gas and power curves also have strong **seasonality** (winter is more expensive).
""",
            "points_cles": [
                "F = S·e^((r + u − y)T): funding + storage − convenience yield.",
                "Contango: F > S, high inventories; backwardation: F < S, tight market.",
                "Return = spot + roll yield + collateral; roll yield < 0 in contango.",
                "WTI at −37.63 USD on 20 April 2020: storage full.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "com-c4",
            "titre": "4. Spreads: refining, power, crushing, location",
            "contenu": r"""
Many participants are not exposed to **one** price but to a **gap** between prices: a refiner buys crude and
sells products, a power plant buys gas and sells electricity.

### Crack spread: the refining margin

The **3:2:1 crack spread** assumes that 3 barrels of crude produce 2 barrels of gasoline and 1 barrel of
diesel:

$$
\text{Crack 3:2:1} = \frac{2 \times P_{gasoline} + 1 \times P_{diesel} - 3 \times P_{crude}}{3}
\quad \text{(in USD per barrel)}
$$

Example: crude USD $80$, gasoline USD $100$, diesel USD $110$ (per barrel):
$(200 + 110 - 240) / 3 \approx 23.3$ USD per barrel of gross margin.

### Spark spread: the margin of a gas-fired plant

$$
\text{Spark spread} = P_{power} - \text{heat rate} \times P_{gas}
$$

The *heat rate* is the amount of gas needed to produce 1 MWh of electricity (2 for $50\%$ efficiency).
Example: power €$90$/MWh, gas €$35$/MWh, heat rate $2$: $90 - 70 = 20$ €/MWh.

The **clean spark spread** also deducts the cost of CO₂: with $0.37$ t of CO₂ emitted per MWh and an
allowance at €$70$/t, the cost is about €$26$/MWh, so the plant then **loses** about €$6$/MWh. The **dark
spread** is the equivalent for a coal-fired plant.

### Crush spread: soybean crushing

The gap between the value of the products (soybean meal and oil) and that of the soybeans: the margin of
crushing plants.

### Location, quality and time spreads

- **Location**: Brent versus WTI (transport cost, export constraints).
- **Quality**: light sweet crude versus heavy sour crude.
- **Time** (*calendar spread*): the gap between two maturities, a bet on the slope of the curve; for example
  long December, short June on gas to bet on a tight winter.

Trading houses and traders live largely off these spreads: they arbitrage across space (transport), time
(storage) and quality (blending, processing).
""",
            "points_cles": [
                "Crack 3:2:1 = (2·gasoline + diesel − 3·crude)/3.",
                "Spark spread = power − heat rate × gas; clean = − CO₂ cost.",
                "Location (Brent/WTI), quality and time (calendar) spreads.",
                "Refiners and power plants are exposed to spreads, not to a single price.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "com-c5",
            "titre": "5. Hedging a commodity risk",
            "contenu": r"""
### The tools

| Tool | How it works | Feature |
|---|---|---|
| **Futures** | Standardised forward purchase / sale | Liquid, daily margins, basis risk if the product differs |
| **Swaps** | Fixed price against floating price, cash-settled | Tailor-made, often on a monthly **average price** |
| **Options** | Calls (ceiling), puts (floor) | Often **Asian** (on the monthly average), cheaper |
| **Collars** | Buying one option financed by selling another | Low or zero net premium |
| **Indexed physical contracts** | Delivery price set by a formula | Combined with financial derivatives |

Asian options dominate because companies buy or sell **continuously**: what matters to them is the average
price, not the price on a single day.

### Example: a copper producer

A mine will produce $10{,}000$ tonnes next year and fears a fall in prices.
- **Forward sale or swap** at USD $9{,}000$ a tonne: revenue locked at USD $90$m.
- **Buying puts** struck at USD $8{,}500$: a revenue floor, the producer keeps the upside but pays a premium.
- **Collar**: buy the $8{,}500$ put, sell the $10{,}000$ call: effective price between USD $8{,}500$ and $10{,}000$.

| Average copper price | Unhedged | Forward sale at 9,000 | Collar 8,500 / 10,000 |
|---|---|---|---|
| USD 7,500 | USD 75m | USD 90m | USD 85m |
| USD 9,000 | USD 90m | USD 90m | USD 90m |
| USD 11,000 | USD 110m | USD 90m | USD 100m |

### Example: an airline

It often hedges part of its jet fuel consumption over 12 to 24 months with swaps and options on **crude**
or **gasoil**, which are more liquid than jet fuel: **basis risk** remains. It never hedges 100%: if prices
collapse, an overly large hedge makes it pay more for fuel than unhedged competitors.

### Pitfalls

- **Basis risk**: the hedged product and the instrument do not move exactly together.
- **Liquidity**: a futures hedge can trigger large margin calls if prices move against the position, even
  if it offsets a physical exposure. Famous loss cases often come from a **cash flow mismatch**, not from a
  bad hedging idea.
- **Uncertain volume**: a failed harvest leaves a farmer "over-hedged".
""",
            "points_cles": [
                "Futures, swaps (often on an average price), Asian options, collars.",
                "Producer: sells forward or buys puts; consumer: buys forward or buys calls.",
                "Basis risk, margin calls, uncertain volume.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "com-c6",
            "titre": "6. Gold and precious metals",
            "contenu": r"""
Gold is different: it is barely consumed, and it is held mainly as a **store of value** (central banks,
investors, jewellery).

### What moves gold

- **Real rates**: gold pays no coupon or dividend. When real rates fall, the opportunity cost of holding it
  falls: it tends to rise. A historically strong inverse relationship, but not always borne out.
- **The dollar**: since gold is priced in dollars, a weak dollar often supports it.
- **Safe haven**: demand during geopolitical and financial crises.
- **Central bank buying**: many emerging-market central banks diversify their reserves away from the dollar
  by buying gold.
- **Inflation**: an imperfect long-term hedge.

### Market features

- Priced in dollars per **troy ounce** ($31.1035$ g).
- Benchmark over-the-counter market in **London** (reference prices set twice a day) and futures on COMEX.
- **ETFs backed by physical gold**: they store bars for their holders.
- The **gold/silver ratio** (how many ounces of silver for one ounce of gold) is watched by traders.

### Other precious metals

- **Silver**: both a precious and an industrial metal (electronics, solar panels), more volatile than gold.
- **Platinum and palladium**: mainly industrial (catalytic converters), dependent on the car industry and on
  geographically very concentrated supply.

### Classic interview question

"US real rates rise sharply: what does gold do?" → It tends to fall (higher opportunity cost, often a
stronger dollar), unless a crisis triggers safe-haven demand that outweighs it.
""",
            "points_cles": [
                "Gold: a store of value, sensitive to real rates (inverse relationship) and the dollar.",
                "Safe haven and central bank buying.",
                "Troy ounce = 31.1 g; London market and COMEX.",
                "Silver, platinum, palladium: more industrial and more volatile.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "com-c7",
            "titre": "7. Investing in commodities and preparing for the interview",
            "contenu": r"""
### How to get exposure

| Route | Advantage | Drawback |
|---|---|---|
| Futures | Liquid, leverage | Rolling (roll yield), margins |
| ETFs / ETCs on futures indices | Easy to access | Suffer roll yield in contango |
| Physically backed ETCs (gold) | No rolling | Storage cost, few metals covered |
| Producer shares (oil companies, miners) | Dividends | Company-specific risk, operating leverage |
| Systematic funds (CTAs) | Follow trends across many markets | Suffer in trendless markets |

### Indices

- **S&P GSCI**: weighted by **world production**, so very heavy in **energy**.
- **Bloomberg Commodity Index**: sector weights capped, more diversified.

### Why hold commodities in a portfolio

- **Diversification**: often low correlation with equities and bonds over long periods.
- **Inflation hedge**, especially during supply shocks (energy).
- But no intrinsic cash flow: the long-term return comes mainly from roll yield and collateral, not from
  any "growth" of the commodity.

### "Commodity" currencies

The **Australian dollar** (metals, iron ore), the **Canadian dollar** and the **Norwegian krone** (oil) are
often correlated with the prices of the commodities their countries export.

### Common interview questions

1. *"What is contango? Why can an oil ETF lose money even if the oil price does not fall?"* → Negative roll yield.
2. *"OPEC+ announces a production cut: effects on Brent, the curve, the Canadian dollar, airline stocks?"*
   → Brent ↑, backwardation ↑, CAD often ↑, airlines ↓.
3. *"How does an airline hedge its fuel?"* → Swaps and options on crude or gasoil, collars, partial
   hedging, basis risk.
4. *"What is a crack spread? A spark spread?"*
5. *"What happened to WTI on 20 April 2020?"*
6. *"Why does gold rise when real rates fall?"*

Also prepare **a market you follow** (oil, European gas, copper or gold): recent drivers, the shape of the
curve and a reasoned view.
""",
            "points_cles": [
                "ETFs on futures: exposed to roll yield.",
                "S&P GSCI very energy-heavy; Bloomberg Commodity Index more diversified.",
                "Commodity currencies: AUD, CAD, NOK.",
                "Prepare a market you follow, including the shape of its curve.",
            ],
        },
    ],
    "quiz": [
        {"id": "com-q01", "type": "qcm",
         "question": "Where are base metals such as copper and aluminium mainly traded?",
         "choix": ["The CBOT", "The London Metal Exchange (LME)", "Euronext", "The Nasdaq"],
         "reponse": 1,
         "explication": "The LME is the global benchmark for base metals (COMEX too for copper)."},
        {"id": "com-q02", "type": "qcm",
         "question": "What are the two global crude oil benchmarks?",
         "choix": ["TTF and Henry Hub", "Brent and WTI", "LME and COMEX", "GSCI and BCOM"],
         "reponse": 1,
         "explication": "TTF and Henry Hub are gas benchmarks; GSCI and BCOM are indices."},
        {"id": "com-q03", "type": "nombre",
         "question": r"Oil spot USD $80$, $r = 4\%$, storage $2\%$, convenience yield $1\%$ (continuous). 1-year future (2 decimals)?",
         "reponse": 84.10, "tolerance": 0.02,
         "explication": r"$80\, e^{0.05} \approx 84.10$: contango."},
        {"id": "com-q04", "type": "qcm",
         "question": "An oil market is in steep backwardation. What does this most often indicate?",
         "choix": ["High inventories", "A tight market, with low inventories", "Very high interest rates", "A weak dollar"],
         "reponse": 1,
         "explication": "Physical supply available now is worth more than supply delivered later: high convenience yield."},
        {"id": "com-q05", "type": "qcm",
         "question": "An ETF that rolls oil futures loses money while the spot price is stable. Why?",
         "choix": ["Management fees only", "The curve is in contango: roll yield is negative",
                   "The curve is in backwardation", "The dollar has risen"],
         "reponse": 1,
         "explication": "It sells the front contract cheaper than it buys the next one."},
        {"id": "com-q06", "type": "nombre",
         "question": r"Spot stable at $80$, the 1-month future always trades at $81$. Approximate roll loss over a year "
                     r"for a long investor, in USD per barrel?",
         "reponse": 12, "tolerance": 0.001,
         "explication": "About USD 1 a month × 12 months."},
        {"id": "com-q07", "type": "nombre",
         "question": r"Crude USD $80$, gasoline USD $100$, diesel USD $110$ (per barrel). 3:2:1 crack spread in USD per barrel (1 decimal)?",
         "reponse": 23.3, "tolerance": 0.05,
         "explication": r"$(2 \times 100 + 110 - 3 \times 80) / 3 = 70 / 3 \approx 23.3$."},
        {"id": "com-q08", "type": "nombre",
         "question": r"Power €$90$/MWh, gas €$35$/MWh, heat rate $2$. Spark spread in €/MWh?",
         "reponse": 20, "tolerance": 0.001,
         "explication": r"$90 - 2 \times 35 = 20$."},
        {"id": "com-q09", "type": "nombre",
         "question": r"Same plant, with $0.37$ t of CO₂ per MWh and an allowance at €$70$/t. Clean spark spread in €/MWh (1 decimal)?",
         "reponse": -5.9, "tolerance": 0.05,
         "explication": r"$20 - 0.37 \times 70 = 20 - 25.9 = -5.9$: the plant loses money."},
        {"id": "com-q10", "type": "qcm",
         "question": "Why do commodity hedges often use Asian options?",
         "choix": ["They trade in Asia", "Companies buy or sell continuously: the average price is what matters",
                   "They have no premium", "They are always physically delivered"],
         "reponse": 1,
         "explication": "Also, since the average is less volatile, the option is cheaper."},
        {"id": "com-q11", "type": "nombre",
         "question": r"A mine sells $10{,}000$ t of copper forward at USD $9{,}000$/t. The average price ends at USD $7{,}500$/t. "
                     r"Total revenue in USD m (physical sale + hedge)?",
         "reponse": 90, "tolerance": 0.001,
         "explication": "The hedge exactly offsets the fall: 10,000 × 9,000 = USD 90m."},
        {"id": "com-q12", "type": "nombre",
         "question": r"Same mine with a $8{,}500$ put / $10{,}000$ call collar (zero premium). Final average price USD $11{,}000$/t. Revenue in USD m?",
         "reponse": 100, "tolerance": 0.001,
         "explication": "The call sold caps the price at USD 10,000/t: 10,000 × 10,000 = USD 100m."},
        {"id": "com-q13", "type": "qcm",
         "question": "US real rates rise sharply. Most likely effect on gold?",
         "choix": ["It rises", "It falls: the opportunity cost of holding gold increases", "No effect", "It rises in euros only"],
         "reponse": 1,
         "explication": "Gold yields nothing: higher real rates make it less attractive (unless there is safe-haven demand)."},
        {"id": "com-q14", "type": "qcm",
         "question": "What happened to the May WTI contract on 20 April 2020?",
         "choix": ["It hit an all-time high", "It settled in negative territory (−37.63 USD)",
                   "Trading was suspended for a month", "It was replaced by Brent"],
         "reponse": 1,
         "explication": "Collapsed demand and full storage at Cushing: long holders paid to get out."},
        {"id": "com-q15", "type": "qcm",
         "question": "Which commodity index is the most energy-heavy?",
         "choix": ["The Bloomberg Commodity Index", "The S&P GSCI, weighted by world production", "The CAC 40", "The VIX"],
         "reponse": 1,
         "explication": "Production weighting gives oil and gas a dominant weight."},
        {"id": "com-q16", "type": "qcm",
         "question": "OPEC+ announces a surprise production cut. Which currency tends to appreciate?",
         "choix": ["The yen", "The Canadian dollar or the Norwegian krone", "The Swiss franc", "The euro only"],
         "reponse": 1,
         "explication": "They are currencies of oil-exporting countries."},
        {"id": "com-q17", "type": "qcm",
         "question": "What is the convenience yield?",
         "choix": ["The cost of storage", "The benefit of holding the physical good right away", "The risk-free rate",
                   "An option premium"],
         "reponse": 1,
         "explication": "It is high when the market is tight, which can push the curve into backwardation."},
    ],
    "flashcards": [
        {"id": "com-f01", "recto": "Forward price of a commodity", "verso": r"$F = S\,e^{(r + u - y)T}$"},
        {"id": "com-f02", "recto": "Contango / backwardation", "verso": "Contango: F > S, high inventories. Backwardation: F < S, tight market."},
        {"id": "com-f03", "recto": "Breakdown of the return on a futures position", "verso": "Change in spot + roll yield + collateral return."},
        {"id": "com-f04", "recto": "Convenience yield", "verso": "The benefit of holding the physical good right away; high when inventories are low."},
        {"id": "com-f05", "recto": "3:2:1 crack spread", "verso": "(2 × gasoline + 1 × diesel − 3 × crude) / 3: the refining margin."},
        {"id": "com-f06", "recto": "Spark spread", "verso": "Power − heat rate × gas; clean spark spread: − CO₂ cost."},
        {"id": "com-f07", "recto": "Brent and WTI", "verso": "Brent: North Sea, global benchmark (ICE). WTI: Texas, delivered at Cushing (NYMEX)."},
        {"id": "com-f08", "recto": "LME", "verso": "London Metal Exchange: the benchmark for base metals (copper, aluminium, nickel, zinc)."},
        {"id": "com-f09", "recto": "Gold and real rates", "verso": "A frequent inverse relationship: gold yields nothing, so its opportunity cost follows real rates."},
        {"id": "com-f10", "recto": "Troy ounce", "verso": "31.1035 grams: the unit for quoting precious metals."},
        {"id": "com-f11", "recto": "WTI on 20 April 2020", "verso": "May contract settled at −37.63 USD: collapsed demand, full storage."},
        {"id": "com-f12", "recto": "Why Asian options in commodities?", "verso": "Companies are exposed to the average price; averaging makes the option cheaper."},
        {"id": "com-f13", "recto": "S&P GSCI vs Bloomberg Commodity Index", "verso": "GSCI: production-weighted, very energy-heavy. BCOM: sector caps, more diversified."},
        {"id": "com-f14", "recto": "Commodity currencies", "verso": "AUD (metals), CAD and NOK (oil)."},
    ],
}
