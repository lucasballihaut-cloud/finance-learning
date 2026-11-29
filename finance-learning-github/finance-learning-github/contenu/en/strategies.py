"""Sheets for the 30 option strategies ("Trading strategies" tab), same ids as contenu/strategies.py."""

LANG = "en"
CATEGORIES = {"haussiere": "📈 Bullish", "baissiere": "📉 Bearish", "neutre": "↔️ Neutral"}

INTRO = r"""
The 30 classic option strategies, grouped by **market view**: bullish, bearish or neutral (a bet on a quiet
market or, on the contrary, on a big move). For each one: construction, maximum gain, maximum loss, breakevens,
Greeks, a worked example, the payoff chart and the Greek charts.

**Premium table used in every example** (spot $100$, 3-month expiry, zero rates):

| Strike | 80 | 90 | 95 | 100 | 105 | 110 | 120 |
|---|---|---|---|---|---|---|---|
| Call | 20.6 | 12 | 9 | 6 | 4 | 2.5 | 0.8 |
| Put | 0.6 | 2 | 4 | 6 | 9 | 12.5 | 20.8 |

For calendar spreads: 6-month 100 call and put at $8.5$; 6-month 95 put and 105 call at $6$.

These premiums match (to within a few cents) Black-Scholes prices with 30% volatility: the sheets' tables and charts use those exact prices.
"""


def _f(nom, vue, quand, construction, gain, perte, pm, grecques, exemple, retenir):
    return {"nom": nom, "vue": vue, "quand": quand, "construction": construction, "gain_max": gain,
            "perte_max": perte, "point_mort": pm, "grecques": grecques, "exemple": exemple, "a_retenir": retenir}


FICHES = {
    # ================================================================ BULLISH
    "long_call": _f(
        "Long call", "Strongly bullish",
        "You expect a clear rise and want to limit your loss to the amount invested, with leverage.",
        r"Buy a call with strike $K$.",
        "Unlimited.", "The premium paid.", r"$K + \text{premium}$.",
        "Δ + · Γ + · Vega + · Θ −",
        r"Buy the 100 call at $6$. If the stock ends at $115$: $15 - 6 = +9$. Below $100$: $-6$. Breakeven $106$.",
        "The simplest way to play a rise; time works against you (theta)."),
    "short_put": _f(
        "Short put", "Moderately bullish or flat",
        "You think the stock will not fall below the strike, or you would be happy to buy it at that price.",
        r"Sell a put with strike $K$.",
        "The premium received.", r"$K - \text{premium}$ (if the stock goes to zero).", r"$K - \text{premium}$.",
        "Δ + · Γ − · Vega − · Θ +",
        r"Sell the 95 put at $4$. Stock at $100$ or above at expiry: $+4$. At $85$: $-(95 - 85) + 4 = -6$. Breakeven $91$.",
        "You are paid to agree to buy the stock at the strike; a large loss in a crash."),
    "long_synthetic": _f(
        "Long synthetic", "Bullish",
        "You want the exposure of owning a stock without tying up the capital.",
        r"Buy a call and sell a put, same strike $K$ and same expiry.",
        "Unlimited.", r"Up to $K$ + net cost (if the stock goes to zero).", r"$K$ + net cost (≈ the forward).",
        "Δ ≈ +1 · Γ ≈ 0 · Vega ≈ 0 · Θ ≈ 0",
        r"100 call bought at $6$, 100 put sold at $6$: zero cost. At $110$: $+10$; at $90$: $-10$, just like the stock.",
        "By put-call parity, call − put = stock − discounted strike: a stock \"built\" from options."),
    "call_backspread": _f(
        "Call backspread", "Very bullish (big rise expected)",
        "You expect a strong rise without wanting to lose much if the market falls.",
        r"Sell one call $K_1$ and buy two calls $K_2 > K_1$ (often for a credit or a small cost).",
        "Unlimited on the upside; on the downside, the credit received.",
        r"$(K_2 - K_1) - \text{credit}$, reached if the stock ends exactly at $K_2$.",
        r"$K_1 + \text{credit}$ and $K_2 + (K_2 - K_1) - \text{credit}$.",
        "Δ + (on the upside) · Γ + · Vega + · Θ −",
        r"Sell the 100 call ($+6$), buy 2 calls at 110 ($-5$): credit $1$. Below $100$: $+1$. At $110$: $-9$ (worst case). "
        r"At $130$: $-30 + 40 + 1 = +11$. Breakevens $101$ and $119$.",
        "The danger zone is a moderate rise that stops near the strike of the calls bought."),
    "call_bull_spread": _f(
        "Call bull spread (bull call spread)", "Moderately bullish",
        "You expect a rise up to a specific level and want to reduce the cost of a call.",
        r"Buy a call $K_1$ and sell a call $K_2 > K_1$.",
        r"$(K_2 - K_1) - \text{net cost}$.", "The net cost.", r"$K_1 + \text{net cost}$.",
        "Δ + · Γ small · Vega small · Θ small",
        r"100 call bought at $6$, 110 call sold at $2.5$: cost $3.5$. Max gain $6.5$ above $110$, breakeven $103.5$.",
        "You give up the upside beyond $K_2$ to pay less."),
    "put_bull_spread": _f(
        "Put bull spread (bull put spread)", "Moderately bullish",
        "Same view as the call bull spread, but collecting a premium up front.",
        r"Buy a put $K_1$ and sell a put $K_2 > K_1$ (credit).",
        "The credit received.", r"$(K_2 - K_1) - \text{credit}$.", r"$K_2 - \text{credit}$.",
        "Δ + · Γ − (near K₂) · Vega − · Θ +",
        r"90 put bought at $2$, 100 put sold at $6$: credit $4$. Above $100$: $+4$. Below $90$: $-6$. Breakeven $96$.",
        "The \"credit\" version of the bull spread: you gain if the stock does not fall, even without a rise."),
    "covered_call": _f(
        "Covered call", "Flat or slightly bullish",
        "You own the stock and want extra income, accepting to sell it at the strike.",
        r"Hold the stock and sell a call $K$ (often out of the money).",
        r"$(K - S_0) + \text{premium}$.", r"$S_0 - \text{premium}$ (if the stock goes to zero).", r"$S_0 - \text{premium}$.",
        "Δ + · Γ − · Vega − · Θ +",
        r"Stock at $100$, 110 call sold at $2.5$: max gain $12.5$ above $110$, breakeven $97.5$.",
        "The premium cushions the fall a little, but the strong upside is given up."),
    "protective_put": _f(
        "Protective put", "Bullish, with insurance",
        "You own the stock, remain optimistic, but want protection against a sharp fall.",
        r"Hold the stock and buy a put $K$.",
        "Unlimited.", r"$(S_0 - K) + \text{premium}$.", r"$S_0 + \text{premium}$.",
        "Δ + · Γ + · Vega + · Θ −",
        r"Stock at $100$ + 90 put at $2$: max loss $12$, breakeven $102$, upside kept.",
        "It is insurance: the premium is the price of peace of mind."),
    "collar": _f(
        "Collar", "Slightly bullish, with protection",
        "You own the stock and want cheap protection, accepting a capped gain.",
        r"Hold the stock, buy a put $K_1$ and sell a call $K_2 > K_1$.",
        r"$(K_2 - S_0)$ + net credit (or − net cost).", r"$(S_0 - K_1)$ − net credit (or + net cost).",
        r"$S_0$ − net credit (or + net cost).",
        "Δ + · Γ small · Vega small · Θ small",
        r"Stock at $100$, 90 put bought at $2$, 110 call sold at $2.5$: credit $0.5$. Result between $-9.5$ and "
        r"$+10.5$, breakeven $99.5$.",
        "A \"zero-cost collar\" picks the strikes so that the two premiums offset each other."),

    # ================================================================ BEARISH
    "short_call": _f(
        "Short call", "Bearish or flat",
        "You think the stock will not rise above the strike before expiry.",
        r"Sell a call with strike $K$ (without owning the stock: \"naked\").",
        "The premium received.", "Unlimited.", r"$K + \text{premium}$.",
        "Δ − · Γ − · Vega − · Θ +",
        r"Sell the 105 call at $4$. Below $105$: $+4$. At $120$: $-15 + 4 = -11$. Breakeven $109$.",
        "Limited gain, unlimited loss: for traders who actively manage their risk."),
    "long_put": _f(
        "Long put", "Strongly bearish",
        "You expect a clear fall and want to limit your loss to the premium.",
        r"Buy a put with strike $K$.",
        r"$K - \text{premium}$ (if the stock goes to zero).", "The premium paid.", r"$K - \text{premium}$.",
        "Δ − · Γ + · Vega + · Θ −",
        r"Buy the 100 put at $6$. At $85$: $15 - 6 = +9$. Above $100$: $-6$. Breakeven $94$.",
        "An alternative to short selling, with a limited loss."),
    "short_synthetic": _f(
        "Short synthetic", "Bearish",
        "You want the equivalent of shorting the stock, using options.",
        r"Sell a call and buy a put, same strike $K$ and same expiry.",
        r"Up to $K$ − net cost (if the stock goes to zero).", "Unlimited.", r"$K$ − net cost.",
        "Δ ≈ −1 · Γ ≈ 0 · Vega ≈ 0 · Θ ≈ 0",
        r"100 call sold at $6$, 100 put bought at $6$: zero cost. At $90$: $+10$; at $110$: $-10$.",
        "Mirror image of the long synthetic: a \"short stock\" position without borrowing shares."),
    "put_backspread": _f(
        "Put backspread", "Very bearish (big fall expected)",
        "You expect a sharp fall without wanting to lose much if the market rises.",
        r"Sell one put $K_2$ and buy two puts $K_1 < K_2$.",
        r"$2K_1 - K_2$ + credit (if the stock goes to zero); on the upside, the credit received.",
        r"$(K_2 - K_1) - \text{credit}$, reached if the stock ends exactly at $K_1$.",
        r"$K_2 - \text{credit}$ and $K_1 - (K_2 - K_1) + \text{credit}$.",
        "Δ − (on the downside) · Γ + · Vega + · Θ −",
        r"Sell the 100 put ($+6$), buy 2 puts at 90 ($-4$): credit $2$. Above $100$: $+2$. At $90$: $-8$. "
        r"At $70$: $-30 + 40 + 2 = +12$. Breakevens $98$ and $82$.",
        "The profile of a bet on a crash: it earns a lot if the fall is large."),
    "call_bear_spread": _f(
        "Call bear spread (bear call spread)", "Moderately bearish",
        "You think the stock will not rise beyond a certain level and want to collect a premium.",
        r"Sell a call $K_1$ and buy a call $K_2 > K_1$ (credit).",
        "The credit received.", r"$(K_2 - K_1) - \text{credit}$.", r"$K_1 + \text{credit}$.",
        "Δ − · Γ − (near K₁) · Vega − · Θ +",
        r"100 call sold at $6$, 110 call bought at $2.5$: credit $3.5$. Below $100$: $+3.5$. Above $110$: $-6.5$. "
        r"Breakeven $103.5$.",
        "The call bought turns an unlimited loss (short call) into a limited one."),
    "put_bear_spread": _f(
        "Put bear spread (bear put spread)", "Moderately bearish",
        "You expect a fall down to a specific level and want to reduce the cost of a put.",
        r"Buy a put $K_2$ and sell a put $K_1 < K_2$.",
        r"$(K_2 - K_1) - \text{net cost}$.", "The net cost.", r"$K_2 - \text{net cost}$.",
        "Δ − · Γ small · Vega small · Θ small",
        r"100 put bought at $6$, 90 put sold at $2$: cost $4$. Max gain $6$ below $90$, breakeven $96$.",
        "Cheaper than a put on its own, but the gain stops below $K_1$."),

    # ================================================================ NEUTRAL
    "iron_condor": _f(
        "Iron condor", "Neutral (range-bound market)",
        "You think the stock will stay between two levels until expiry.",
        r"Buy a put $K_1$, sell a put $K_2$, sell a call $K_3$, buy a call $K_4$ ($K_1 < K_2 < K_3 < K_4$): "
        r"a short strangle protected by a wider long strangle.",
        r"The net credit, if the stock ends between $K_2$ and $K_3$.", r"Gap between the two strikes of one wing − credit.",
        r"$K_2 - \text{credit}$ and $K_3 + \text{credit}$.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"80 put ($-0.6$), 90 put ($+2$), 110 call ($+2.5$), 120 call ($-0.8$): credit $3.1$. Max gain $3.1$ "
        r"between $90$ and $110$, max loss $6.9$, breakevens $86.9$ and $113.1$.",
        "Selling volatility with limited risk: very popular, but the max loss often exceeds the max gain."),
    "long_straddle": _f(
        "Long straddle", "Neutral, big move expected (either way)",
        "You expect a big move (earnings, an announcement) without knowing the direction.",
        r"Buy a call and a put with the same strike $K$ (often at the money).",
        "Unlimited on the upside, large on the downside.", "The sum of the two premiums.", r"$K \pm$ (sum of premiums).",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"100 call and put at $6$ each: cost $12$. Breakevens $88$ and $112$; max loss $12$ if the stock ends at $100$.",
        "Buying volatility: you gain if realised volatility exceeds the implied volatility paid."),
    "short_straddle": _f(
        "Short straddle", "Neutral, quiet market",
        "You think the stock will barely move and that implied volatility is too expensive.",
        r"Sell a call and a put with the same strike $K$.",
        "The sum of the two premiums (if the stock ends at the strike).", "Unlimited.", r"$K \pm$ (sum of premiums).",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Sell the 100 call and put: credit $12$. Breakevens $88$ and $112$. At $125$: $-25 + 12 = -13$.",
        "Selling volatility: steady gains, potentially very heavy losses."),
    "long_strangle": _f(
        "Long strangle", "Neutral, very big move expected",
        "Like the straddle, but cheaper: it needs a bigger move.",
        r"Buy a put $K_1$ and a call $K_2 > K_1$, both out of the money.",
        "Unlimited on the upside, large on the downside.", "The sum of the two premiums.",
        r"$K_1 - \text{premiums}$ and $K_2 + \text{premiums}$.",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"90 put ($2$) + 110 call ($2.5$): cost $4.5$. Breakevens $85.5$ and $114.5$.",
        "Cheaper than the straddle, but loses everything if the stock stays between the two strikes."),
    "short_strangle": _f(
        "Short strangle", "Neutral, quiet market",
        "You think the stock will stay within a wide range.",
        r"Sell a put $K_1$ and a call $K_2 > K_1$, out of the money.",
        "The sum of the two premiums.", "Unlimited.", r"$K_1 - \text{premiums}$ and $K_2 + \text{premiums}$.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Sell the 90 put and the 110 call: credit $4.5$, kept in full between $90$ and $110$. Breakevens $85.5$ and $114.5$.",
        "A wider range than the short straddle, but a smaller credit."),
    "long_guts": _f(
        "Long guts", "Neutral, big move expected",
        "A variant of the strangle using in-the-money options.",
        r"Buy a call $K_1$ and a put $K_2 > K_1$, both in the money.",
        "Unlimited on the upside, large on the downside.", r"Net cost − $(K_2 - K_1)$.",
        r"$K_1$ − (net cost − $(K_2 - K_1)$) and $K_2$ + (net cost − $(K_2 - K_1)$).",
        "Δ ≈ 0 · Γ + · Vega + · Θ −",
        r"90 call ($12$) + 110 put ($12.5$): cost $24.5$, but the payoff is at least $20$. Max loss $4.5$, "
        r"breakevens $85.5$ and $114.5$.",
        "Same profile as the 90/110 long strangle (put-call parity), for a much larger initial outlay."),
    "short_guts": _f(
        "Short guts", "Neutral, quiet market",
        "A variant of the short strangle using in-the-money options.",
        r"Sell a call $K_1$ and a put $K_2 > K_1$, in the money.",
        r"Net credit − $(K_2 - K_1)$.", "Unlimited.", r"The same as the long guts.",
        "Δ ≈ 0 · Γ − · Vega − · Θ +",
        r"Sell the 90 call and the 110 put: credit $24.5$, of which $20$ will almost certainly be paid back. Max gain $4.5$.",
        "A short strangle profile, sometimes with more liquid options, but with early exercise risk."),
    "call_time_spread": _f(
        "Call time spread (call calendar spread)", "Neutral, spot stable near the strike",
        "You think the stock will stay near the strike in the short term and that volatility will not fall.",
        r"Sell a short-dated call and buy a longer-dated call with the same strike.",
        "Reached if the stock is at the strike at the short expiry (depends on volatility at that time).",
        "About the net cost (if the stock moves far from the strike).",
        "Two breakevens around the strike, which depend on volatility (see the chart).",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"3-month 100 call sold at $6$, 6-month 100 call bought at $8.5$: cost $2.5$. If the stock is at $100$ in 3 months, "
        r"the long call is still worth about $6$: a gain of about $3.5$.",
        "You benefit from the faster time decay of the short option; long vega, short gamma."),
    "put_time_spread": _f(
        "Put time spread (put calendar spread)", "Neutral, spot stable near the strike",
        "Same idea as the call time spread, with puts.",
        r"Sell a short-dated put and buy a longer-dated put with the same strike.",
        "Reached if the stock is at the strike at the short expiry.",
        "About the net cost.", "Two breakevens around the strike, depending on volatility.",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"3-month 100 put sold at $6$, 6-month 100 put bought at $8.5$: cost $2.5$; same profile as the call version.",
        "With zero rates and no dividends, the call and put versions have the same profile (put-call parity)."),
    "call_ratio_spread": _f(
        "Call ratio vertical spread", "Neutral to slightly bullish",
        "You expect a moderate rise up to a level, but not beyond.",
        r"Buy one call $K_1$ and sell two calls $K_2 > K_1$.",
        r"$(K_2 - K_1)$ − net cost, if the stock ends at $K_2$.", "Unlimited on the upside.",
        r"$K_1$ + net cost, and $K_2 + (K_2 - K_1)$ − net cost.",
        "Δ ≈ 0 to + · Γ − · Vega − · Θ +",
        r"100 call bought at $6$, 2 calls at 110 sold for $5$: cost $1$. Max gain $9$ at $110$, breakevens $101$ and $119$, "
        r"loss beyond $119$.",
        "One call sold is uncovered: beware of strong rallies."),
    "put_ratio_spread": _f(
        "Put ratio vertical spread", "Neutral to slightly bearish",
        "You expect a moderate fall down to a level, but not beyond.",
        r"Buy one put $K_2$ and sell two puts $K_1 < K_2$.",
        r"$(K_2 - K_1)$ − net cost, if the stock ends at $K_1$.",
        r"Large on the downside (up to $2K_1 - K_2$ + net cost if the stock goes to zero).",
        r"$K_2$ − net cost, and $K_1 - (K_2 - K_1)$ + net cost.",
        "Δ ≈ 0 to − · Γ − · Vega − · Θ +",
        r"100 put bought at $6$, 2 puts at 90 sold for $4$: cost $2$. Max gain $8$ at $90$, breakevens $98$ and $82$, "
        r"loss below $82$.",
        "One put sold is uncovered: risk in a crash."),
    "long_call_butterfly": _f(
        "Long call butterfly", "Neutral, spot at the centre at expiry",
        "You think the stock will end near a specific level, with a limited loss.",
        r"Buy a call $K_1$, sell two calls $K_2$, buy a call $K_3$ (equally spaced strikes).",
        r"$(K_2 - K_1)$ − net cost, if the stock ends at $K_2$.", "The net cost.",
        r"$K_1$ + net cost and $K_3$ − net cost.",
        "Δ ≈ 0 · Γ − (at the centre) · Vega − · Θ + (at the centre)",
        r"90 call ($12$), 2 calls at 100 ($-12$), 110 call ($2.5$): cost $2.5$. Max gain $7.5$ at $100$, breakevens "
        r"$92.5$ and $107.5$.",
        "A cheap bet on a quiet market, with limited loss."),
    "short_call_butterfly": _f(
        "Short call butterfly", "Neutral, move expected",
        "You expect the stock to move away from the centre, with limited risk.",
        r"Sell a call $K_1$, buy two calls $K_2$, sell a call $K_3$.",
        "The net credit (if the stock ends outside the range).", r"$(K_2 - K_1)$ − credit, if the stock ends at $K_2$.",
        r"$K_1$ + credit and $K_3$ − credit.",
        "Δ ≈ 0 · Γ + (at the centre) · Vega + · Θ − (at the centre)",
        r"Credit $2.5$; max loss $7.5$ at $100$; breakevens $92.5$ and $107.5$.",
        "A limited-risk way to bet on volatility, but with a very capped gain."),
    "long_put_butterfly": _f(
        "Long put butterfly", "Neutral, spot at the centre at expiry",
        "Same view as the long call butterfly, built with puts.",
        r"Buy a put $K_1$, sell two puts $K_2$, buy a put $K_3$.",
        r"$(K_2 - K_1)$ − net cost, if the stock ends at $K_2$.", "The net cost.",
        r"$K_1$ + net cost and $K_3$ − net cost.",
        "Δ ≈ 0 · Γ − (at the centre) · Vega − · Θ + (at the centre)",
        r"90 put ($2$), 2 puts at 100 ($-12$), 110 put ($12.5$): cost $2.5$, exactly like the call version.",
        "Calls or puts: same payoff; the choice depends on liquidity and quoted prices."),
    "double_calendar": _f(
        "Double calendar spread", "Neutral, range around the spot",
        "You think the stock will stay between two levels in the short term, with stable or rising volatility.",
        r"A put time spread on $K_1$ and a call time spread on $K_2 > K_1$: sell the short-dated options, buy the "
        r"longer-dated options with the same strikes.",
        r"Reached if the stock is near $K_1$ or $K_2$ at the short expiry.",
        "About the net cost (if the stock moves far away).",
        "Two breakevens on either side of the range, depending on volatility.",
        "Δ ≈ 0 · Γ − · Vega + · Θ +",
        r"3-month 95 put and 105 call sold ($4$ each), the same 6-month options bought ($6$ each): cost $4$. "
        r"Profit if the stock stays between about $90$ and $112$ in 3 months (volatility unchanged).",
        "Widens the profit zone of a single calendar; still long vega."),
}
