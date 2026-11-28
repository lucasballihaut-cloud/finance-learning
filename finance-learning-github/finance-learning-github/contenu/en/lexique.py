"""Capital markets glossary: short definitions with an example.

Each entry: term, category, definition (Markdown + LaTeX), example (optional).
The entries are in the same order as contenu/lexique.py (flashcard progress is shared between the two languages).
"""

CATEGORIES = [
    "Options: the basics", "Moneyness", "Greeks", "Volatility", "Barriers and exotics",
    "Structured products", "Equities", "Commodities", "Rates and credit", "Markets and trading", "Risk", "Macro",
]


def _t(terme, categorie, definition, exemple=""):
    return {"terme": terme, "categorie": categorie, "definition": definition, "exemple": exemple}


B, M, G, V, X, S, EQ, CO, T, MT, R, MA = CATEGORIES

LEXIQUE = [
    # ---------------------------------------------------------------- Options: the basics
    _t("Option", B, "A contract that gives its buyer a **right**, not an obligation, to buy or sell an asset at a fixed "
       "price (the strike) on a given date or up to that date. The buyer pays a premium to the seller."),
    _t("Call", B, r"An option to **buy**. Payoff at maturity: $(S_T - K)^+ = \max(S_T - K, 0)$. You buy a call when you "
       "expect a rise.", "Call with strike 100: if the stock ends at 112, it pays 12; at 95, it pays 0."),
    _t("Put", B, r"An option to **sell**. Payoff at maturity: $(K - S_T)^+$. You buy a put to bet on a fall or to "
       "**protect yourself** (portfolio insurance).",
       "Put with strike 100: if the stock ends at 80, it pays 20; at 105, it pays 0."),
    _t("Strike (exercise price)", B, r"The price $K$ at which the option lets you buy (call) or sell (put) the underlying. "
       "It is often expressed as a % of the initial spot (100% strike = at the money)."),
    _t("Premium", B, "The price paid by the option buyer to the seller at inception. The buyer's maximum loss, the "
       "seller's maximum gain."),
    _t("Underlying", B, "The asset the derivative is based on: a stock, an index, a rate, a currency, a commodity, a basket…"),
    _t("Maturity (expiry)", B, r"The date $T$ on which the option expires. The **time remaining** $T - t$ strongly "
       "affects the price (time value)."),
    _t("Payoff", B, "What a product pays at maturity as a function of the final price of the underlying, before deducting the premium."),
    _t("European / American / Bermudan option", B, "European: exercise only at maturity. American: at any time up to "
       "maturity. Bermudan: on certain fixed dates."),
    _t("Intrinsic value", B, r"What immediate exercise would pay: $(S - K)^+$ for a call, $(K - S)^+$ for a put. "
       "Zero for an out-of-the-money option.", "Call strike 100, spot 110: intrinsic value 10."),
    _t("Time value", B, "The option price minus its intrinsic value. It pays for the chance that the underlying moves "
       "favourably before maturity. Largest at the money, zero at expiry.",
       "Call strike 100, spot 110, price 14: time value 4."),
    _t("Long / short", B, "Being **long** means holding (buyer): you gain if the value rises. Being **short** means having "
       "sold: you gain if the value falls. You can be long or short an option, a stock, volatility…"),
    _t("Naked selling", B, "Selling an option without holding a hedge. A naked short call has a potentially unlimited loss."),

    # ---------------------------------------------------------------- Moneyness
    _t("Moneyness", M, r"Where the strike sits relative to the underlying's price, often measured by $K / S$ or by delta. "
       "It determines whether the option has intrinsic value."),
    _t("ITM — In the money", M, r"An option with **positive intrinsic value**: a call with $S > K$, a put with $S < K$. "
       "Its delta is high in absolute value (close to 1 for a deep ITM call).",
       "Spot 110: the 100 call is ITM, the 100 put is not."),
    _t("ATM — At the money", M, r"Strike equal (or very close) to spot: $K \approx S$. Zero intrinsic value, maximum time "
       "value, delta close to 0.5 for a call. Gamma and vega are highest there.",
       "Spot 100: the 100 call and the 100 put are ATM."),
    _t("OTM — Out of the money", M, r"An option with no intrinsic value: a call with $S < K$, a put with $S > K$. "
       "Its price is pure time value; it is cheap but has a low probability of finishing in the money.",
       "Spot 100: an 80 put and a 120 call are OTM."),
    _t("Deep ITM / deep OTM", M, "Far in or far out of the money. A deep ITM option behaves almost like the underlying "
       "(delta ≈ ±1); a deep OTM option is worth almost zero (delta ≈ 0)."),
    _t("ATMF — at the money forward", M, r"Strike equal to the **forward price** $F = S e^{(r-q)T}$ rather than the spot. "
       "A common convention on desks because it is the strike where call and put have the same value (put-call parity)."),
    _t("25-delta option", M, "An option with a delta of 0.25 (call) or −0.25 (put): a benchmark OTM option. FX markets quote "
       "the smile using 25-delta and 10-delta options."),

    # ---------------------------------------------------------------- Greeks
    _t("Delta (Δ)", G, r"Sensitivity of the option price to the underlying: $\partial V / \partial S$. Call: between 0 and 1, "
       "put: between −1 and 0. It is also the number of shares to hold to hedge the option.",
       "Delta 0.6: if the stock rises €1, the option gains about €0.60."),
    _t("Gamma (Γ)", G, r"Change in delta when the underlying moves: $\partial^2 V / \partial S^2$. Positive for a long option, "
       "highest ATM close to expiry. Being long gamma means gaining on large moves."),
    _t("Vega", G, r"Sensitivity to implied volatility: $\partial V / \partial \sigma$, usually per +1 vol point. "
       "Positive for any long vanilla option, highest ATM and increasing with maturity.",
       "Vega 0.25: if vol goes from 20% to 21%, the option gains 0.25."),
    _t("Theta (Θ)", G, r"Change in price as time passes: $\partial V / \partial t$, often per day. Usually negative for a "
       "long option: it is the cost of gamma."),
    _t("Rho (ρ)", G, r"Sensitivity to the interest rate: $\partial V / \partial r$. Positive for a call, negative for a put."),
    _t("Vanna", G, r"A cross-sensitivity: change in delta when vol moves, or in vega when spot moves "
       r"($\partial^2 V / \partial S \partial \sigma$). Important for managing skew."),
    _t("Volga (vomma)", G, r"Change in vega when vol moves: $\partial^2 V / \partial \sigma^2$. A long volga position gains "
       "when the volatility of volatility is high."),
    _t("Delta-neutral / delta hedging", G, "A position whose total delta is zero: insensitive to small moves in the "
       "underlying. Delta hedging means regularly adjusting the quantity of underlying to stay delta-neutral."),

    # ---------------------------------------------------------------- Volatility
    _t("Realised (historical) volatility", V, r"The standard deviation of returns observed over a period, annualised "
       r"($\sigma_{day}\sqrt{252}$). It measures what actually happened.", "1% a day ≈ 16% a year."),
    _t("Implied volatility", V, "The volatility which, plugged into Black-Scholes, gives back the option's market price. It "
       "reflects market expectations and demand; options are often quoted directly in vol."),
    _t("Volatility smile", V, "The curve of implied volatility as a function of strike, shaped like a smile: OTM options on "
       "both sides have higher vol than ATM. Typical of FX."),
    _t("Volatility skew", V, "The asymmetry of the smile. On equities, implied vol is **higher for low strikes**: OTM puts are "
       "expensive because investors buy protection and crashes are more frequent than the normal distribution predicts. "
       "This is called negative skew or *put skew*.",
       "Index at 100: 90 put vol at 24%, ATM vol at 18%, 110 call vol at 15%."),
    _t("Volatility term structure", V, "Implied volatility as a function of maturity. Usually upward-sloping in calm periods, "
       "inverted (short-dated vol higher) in times of stress."),
    _t("Volatility surface", V, "Implied volatility as a function of strike **and** maturity. It is what options traders "
       "manage and quants calibrate."),
    _t("Risk reversal (in vol)", V, "The vol gap between an OTM call and an OTM put with the same delta (e.g. 25-delta). It "
       "measures the **skew**: negative on equities. As a strategy, it is also buying an OTM call financed by selling an OTM put."),
    _t("Butterfly (in vol)", V, "The average of the 25-delta call and put vols minus the ATM vol. It measures the smile's "
       "**curvature** (tail thickness). As a strategy: long the wings, short 2 × the centre."),
    _t("Vol of vol", V, "The volatility of implied volatility itself. Products sensitive to volga (barriers, cliquets) depend on it."),
    _t("VIX", V, "The 30-day implied volatility index of the S&P 500, computed from option prices. Nicknamed the \"fear "
       "index\": it rises when markets fall."),

    # ---------------------------------------------------------------- Barriers and exotics
    _t("Barrier", X, "A level of the underlying which, if hit, **activates** (knock-in) or **deactivates** (knock-out) an "
       "option. Observed continuously, daily or only at maturity depending on the contract."),
    _t("Knock-in", X, "An option that only exists if the barrier is hit. Cheaper than the vanilla.",
       "100 put knock-in at 70: it only becomes a real put if the spot falls below 70."),
    _t("Knock-out", X, "An option that disappears if the barrier is hit (sometimes with a rebate). Cheaper than the vanilla. "
       "Relationship: knock-in + knock-out = vanilla."),
    _t("Up-and-in / up-and-out", X, "Barrier **above** the spot: the option activates (up-and-in) or deactivates "
       "(up-and-out) if the underlying **rises** to the barrier.",
       "100 call up-and-out at 130: pays up to 30, but is worth 0 (or the rebate) if the spot hits 130. A building block of the Shark."),
    _t("Down-and-in / down-and-out", X, "Barrier **below** the spot: the option activates (down-and-in) or deactivates "
       "(down-and-out) if the underlying **falls** to the barrier."),
    _t("Down-and-in put", X, "A put that only activates if the underlying falls to the barrier. If the barrier is never hit, "
       "it is worthless; if it is, it becomes a normal put (often with a 100% strike). It is the option **sold by the "
       "investor** in an autocall or a barrier reverse convertible: it explains the capital loss below the barrier and "
       "the cliff effect.",
       "100 put down-and-in at 60: final spot 55 and barrier hit → pays 45, i.e. the whole fall from 100."),
    _t("Down-and-out put", X, "A put that disappears if the underlying falls to the barrier. A building block of the Twin Win "
       "and the Bonus: the protection works as long as the barrier is not hit."),
    _t("Rebate", X, "A fixed amount paid when a knock-out option is knocked out (or when a knock-in is not activated).",
       "Shark: 5% rebate if the upper barrier is hit."),
    _t("Digital (binary)", X, r"An option that pays a fixed amount if a condition is met at maturity (e.g. $S_T > K$). "
       r"Black-Scholes price: $Q\,e^{-rT}N(d_2)$. The conditional coupons of autocalls are digitals."),
    _t("Asian option", X, "Payoff computed on the **average** price. Cheaper than a vanilla because the average is less volatile."),
    _t("Lookback", X, "Payoff computed on the maximum or minimum reached. Always more expensive than a vanilla."),
    _t("Worst-of / best-of", X, "An option on several underlyings whose payoff depends on the **worst** (worst-of) or **best** "
       "(best-of) performer. A worst-of put is more expensive when correlation is low."),
    _t("Quanto", X, "An option on a foreign underlying paid in another currency at a fixed exchange rate: removes FX risk, "
       "but depends on the correlation between the underlying and the currency."),
    _t("Cliquet", X, "A sum of periodic performances, each capped and floored, with the strike reset every period."),

    # ---------------------------------------------------------------- Structured products
    _t("Structured product", S, "A combination of a fixed-income investment (zero-coupon) and options, issued by a bank as "
       "debt (EMTN, certificate). Decomposition: zero-coupon + options + margin."),
    _t("Issuer and issuer risk", S, "The bank that issues the product. If it defaults, the investor can lose their capital, "
       "even on a \"guaranteed\" product."),
    _t("Term sheet", S, "A product's fact sheet: underlying, dates, triggers, barriers, coupons, redemption formula."),
    _t("KID", S, "Key Information Document required by the PRIIPs regulation: risk indicator from 1 to 7, performance "
       "scenarios, costs."),
    _t("Participation rate", S, "The share of the underlying's rise paid to the investor in a capital-guaranteed note.",
       "60% participation, index +30%: an 18% gain."),
    _t("Autocall", S, "A product redeemed early (with a coupon) as soon as the underlying is above an autocall trigger on an "
       "observation date. Capital at risk below a barrier at maturity."),
    _t("Autocall trigger", S, "The level (often 100% of the initial level) above which an autocall is redeemed early."),
    _t("Protection barrier", S, "The level below which, at maturity, the investor loses capital (e.g. 60%)."),
    _t("Coupon barrier", S, "The level above which a Phoenix pays its conditional coupon (e.g. 70%)."),
    _t("Cliff effect", S, "Below the protection barrier, the investor bears the whole fall from 100%, not just the part "
       "below the barrier.", "60% barrier, final index at 55%: redemption 55, not 95."),
    _t("Athena", S, "An autocall whose accumulated coupon is only paid on early redemption or at maturity."),
    _t("Phoenix", S, "An autocall that pays a conditional coupon on each date if the underlying is above the coupon barrier."),
    _t("Memory effect", S, "Unpaid coupons are caught up as soon as an observation date meets the condition again."),
    _t("Step-down", S, "An autocall trigger that falls on each observation date: call more likely, lower coupon."),
    _t("Airbag", S, "A mechanism that cushions the loss below the barrier instead of the cliff effect. The formula varies by issuer."),
    _t("Decrement index", S, "An index that deducts a fixed dividend every year: lower forward, higher coupons, "
       "but a structurally handicapped index."),
    _t("Reverse convertible", S, "Zero-coupon + coupons − put: a high guaranteed coupon, capital at risk if the stock falls."),
    _t("Twin Win", S, "A gain equal to the absolute value of the performance as long as the lower barrier is never hit."),
    _t("Bonus", S, "Redemption at least equal to the bonus level as long as the lower barrier is never hit."),
    _t("Shark", S, "Capital guaranteed with upside participation as long as an upper barrier is not hit, otherwise a rebate."),
    _t("Capital guaranteed / protected", S, "Guaranteed: 100% returned at maturity (excluding issuer default). Protected: "
       "only part of it (e.g. 90%)."),

    # ---------------------------------------------------------------- Equities
    _t("Market capitalisation", EQ, "Share price × number of shares: the market value of the equity."),
    _t("Enterprise value (EV)", EQ, "Market cap + net debt (+ minorities…): the value of the business for all providers of capital.",
       "Market cap 800, net debt 200: EV 1,000."),
    _t("EBITDA", EQ, "Earnings before interest, taxes, depreciation and amortisation; the basis of the EV/EBITDA multiple."),
    _t("Free cash flow", EQ, "The cash actually available: ≈ EBITDA − taxes − capex − change in working capital."),
    _t("Working capital", EQ, "Inventories + trade receivables − trade payables."),
    _t("P/E", EQ, "Price-to-earnings ratio: share price / earnings per share. Its inverse is the earnings yield.",
       "Price €50, EPS €2.5: P/E 20, earnings yield 5%."),
    _t("ROE / ROCE", EQ, "ROE: net income / equity. ROCE: after-tax operating profit / capital employed."),
    _t("DCF", EQ, "Discounted cash flows: the present value of future free cash flows, plus a terminal value, discounted at the WACC."),
    _t("WACC", EQ, r"Weighted average cost of capital: $\frac{E}{E+D}k_e + \frac{D}{E+D}k_d(1-t)$."),
    _t("Terminal value", EQ, r"The value of cash flows beyond the explicit horizon: $FCF_n(1+g)/(WACC-g)$."),
    _t("Comparables", EQ, "Valuation using the multiples of similar listed companies (or recent transactions)."),
    _t("Alpha", EQ, "A portfolio's return beyond what its market exposure (beta) explains."),
    _t("Long/short, market neutral", EQ, "Buying undervalued stocks and selling overvalued ones; market neutral if the net beta exposure is zero."),
    _t("Merger arbitrage", EQ, "Buying the target of a takeover below the offer price, betting that the deal will complete."),
    _t("Short squeeze", EQ, "A sharp rise in a heavily shorted stock, which forces short sellers to buy back."),
    _t("Delta one", EQ, "Products with a delta of 1: futures, TRS, ETFs, securities lending."),
    _t("ECM", EQ, "Equity Capital Markets: IPOs, capital increases, block trades."),
    _t("Catalyst", EQ, "An event expected to move the share price towards its estimated value (results, buyback, disposal…)."),

    # ---------------------------------------------------------------- Commodities
    _t("Brent / WTI", CO, "The two benchmark crudes: Brent (North Sea, ICE) and WTI (Texas, delivered at Cushing, NYMEX)."),
    _t("Convenience yield", CO, "The benefit of holding the physical good right away; high when inventories are low."),
    _t("Roll yield", CO, "The gain or loss from rolling a futures position: negative in contango, positive in backwardation."),
    _t("Crack spread", CO, "The refining margin: value of refined products minus the cost of crude (often 3:2:1).",
       "Crude USD 80, gasoline USD 100, diesel USD 110: 3:2:1 crack ≈ USD 23.3/barrel."),
    _t("Spark spread / dark spread", CO, "The margin of a gas-fired (spark) or coal-fired (dark) power plant; \"clean\" if the CO₂ cost is deducted."),
    _t("Crush spread", CO, "The soybean crushing margin: meal + oil − beans."),
    _t("Heat rate", CO, "The amount of fuel needed to produce 1 MWh of electricity."),
    _t("Troy ounce", CO, "31.1035 g: the unit for quoting precious metals."),
    _t("LME", CO, "London Metal Exchange: the benchmark exchange for base metals."),
    _t("OPEC+", CO, "The Organization of the Petroleum Exporting Countries and its allies (including Russia), which set production quotas."),
    _t("Physical delivery / cash settlement", CO, "A future can be settled by delivering the good or by simply paying the difference."),
    _t("Trading house", CO, "A commodity trader (Vitol, Trafigura, Glencore…) that buys, transports, stores and resells."),

    # ---------------------------------------------------------------- Rates and credit
    _t("Basis point (bp)", T, "One hundredth of a percent: 0.01%. 50 bp = 0.50%."),
    _t("Yield to maturity", T, "The single rate that equates the present value of a bond's cash flows with its price."),
    _t("Duration", T, r"The average maturity of the cash flows weighted by their present value. Modified duration gives the "
       r"sensitivity: $\Delta P / P \approx -D_{mod}\,\Delta y$.", "Duration 7: +1% in rates ≈ −7% in price."),
    _t("Convexity", T, "The curvature of the price-yield relationship. Positive for a standard bond: you gain more when rates "
       "fall than you lose when they rise."),
    _t("DV01", T, "The change in value of a position for +1 bp in rates, in euros."),
    _t("Yield curve", T, "Rates as a function of maturity. Steep, flat or inverted."),
    _t("Forward rate", T, "The rate on a future loan fixed today, derived from the curve by no arbitrage."),
    _t("Interest rate swap", T, "An exchange of a fixed rate against a floating rate on a notional, without exchanging the notional."),
    _t("Credit spread", T, "The yield gap between a corporate bond and a government bond of the same maturity: "
       "compensates for default risk and illiquidity."),
    _t("CDS", T, "Credit Default Swap: insurance against an issuer's default, paid for with a periodic premium."),
    _t("€STR / SOFR", T, "The benchmark overnight rates of the euro area (€STR) and the United States (SOFR)."),
    _t("Repo", T, "A loan secured by securities: you sell a security and agree to buy it back later. Used to fund positions."),

    # ---------------------------------------------------------------- Markets and trading
    _t("Bid / ask", MT, "Bid: the price at which the market maker buys. Ask (offer): the price at which it sells. The gap is "
       "the bid-ask spread."),
    _t("Market making", MT, "Continuously quoting a buy and a sell price to provide liquidity."),
    _t("Liquidity", MT, "The ability to trade a large size quickly without moving the price much."),
    _t("Hedge", MT, "A position taken to reduce an existing risk."),
    _t("Book", MT, "All the positions of a trader or a desk, with their risks (delta, vega, DV01…)."),
    _t("P&L", MT, "Profit and Loss: the gain or loss of a position or a desk."),
    _t("Carry", MT, "The gain (or cost) from holding a position if prices do not move: coupons, rate differential, theta…"),
    _t("Flow / exotic", MT, "Flow: standard products, large volumes. Exotic: complex, tailor-made products."),
    _t("OTC", MT, "Over the counter: a contract negotiated bilaterally, off-exchange."),
    _t("Clearing house", MT, "A central counterparty between buyer and seller, which requires margin to reduce "
       "counterparty risk."),
    _t("Contango / backwardation", MT, "Contango: futures above spot. Backwardation: futures below."),

    # ---------------------------------------------------------------- Risk
    _t("VaR", R, "Value at Risk: the loss that will only be exceeded with a given probability over a given horizon.",
       "1-day 99% VaR of €1m: you lose more than €1m roughly one day in a hundred."),
    _t("Expected Shortfall", R, "The average loss beyond the VaR. A coherent risk measure, used by regulation."),
    _t("Stress test", R, "Applying an extreme scenario (historical or hypothetical) to the portfolio."),
    _t("Correlation", R, "A measure, between −1 and 1, of how much two assets tend to move together."),
    _t("Beta", R, "An asset's sensitivity to the market: a beta of 1.2 means +1.2% on average when the market does +1%."),
    _t("Sharpe ratio", R, r"Return in excess of the risk-free rate divided by volatility: $(R_p - r_f)/\sigma_p$."),
    _t("Drawdown", R, "The fall from a high to the following low. The maximum drawdown is the worst of these falls."),

    # ---------------------------------------------------------------- Macro
    _t("Hawkish / dovish", MA, "Hawkish: priority on fighting inflation (higher rates). Dovish: supporting activity "
       "(lower rates)."),
    _t("QE / QT", MA, "Quantitative easing: large-scale purchases of securities by the central bank to push long-term rates "
       "down. Quantitative tightening: shrinking that balance sheet."),
    _t("Core inflation", MA, "Inflation excluding energy and food."),
    _t("Breakeven inflation", MA, "Nominal yield minus the real yield of an inflation-linked bond: the inflation expected by the market."),
    _t("PMI", MA, "A survey of purchasing managers: above 50, expansion; below, contraction."),
    _t("Risk-on / risk-off", MA, "Risk-on: appetite for risk (equities, credit). Risk-off: flight to safe havens."),
]
