import streamlit as st

from contenu import get_module
from i18n import t
from ui import WIDGETS, render_course

st.title(t("⚠️ Risques", "⚠️ Risk"))
st.caption(t("Tout le risque en finance au même endroit : risque de marché, crédit, contrepartie, liquidité, taux du bilan, "
             "opérationnel, modèle et réglementation, avec les calculateurs et un formulaire.",
             "All of financial risk in one place: market, credit, counterparty, liquidity, banking book rates, operational, "
             "model risk and regulation, with calculators and a formula sheet."))

SECTIONS = {
    "marche": t("📉 Risque de marché", "📉 Market risk"),
    "banque": t("🛡️ Crédit, liquidité, opérationnel, réglementation", "🛡️ Credit, liquidity, operational, regulation"),
    "calculs": t("🧮 Calculateurs", "🧮 Calculators"),
    "formules": t("📐 Formulaire", "📐 Formula sheet"),
}
section = st.segmented_control(t("Partie", "Section"), list(SECTIONS), format_func=SECTIONS.get, key="risk_section",
                               default="marche") or "marche"
st.divider()

if section == "marche":
    render_course(get_module("risque"), key_prefix="risk_")
elif section == "banque":
    render_course(get_module("gestion_risques"), key_prefix="risk_")
elif section == "calculs":
    CALCS = {
        "var": t("VaR et Expected Shortfall", "VaR and Expected Shortfall"),
        "perte_attendue": t("Perte attendue d'un crédit (PD, LGD, EAD)", "Expected loss on a loan (PD, LGD, EAD)"),
        "capital_irb": t("Capital réglementaire IRB et RWA", "IRB regulatory capital and RWA"),
        "ratios_capital": t("Ratios de solvabilité (CET1, Tier 1, levier)", "Solvency ratios (CET1, Tier 1, leverage)"),
        "lcr": t("Ratio de liquidité LCR", "LCR liquidity ratio"),
        "duration_gap": t("Choc de taux sur le bilan (gap de duration)", "Rate shock on the balance sheet (duration gap)"),
    }
    choice = st.radio(t("Calculateur", "Calculator"), list(CALCS), format_func=CALCS.get, key="risk_calc")
    with st.container(border=True):
        WIDGETS[choice]()
else:
    st.markdown(t(r"""
### Risque de marché

| Mesure | Formule |
|---|---|
| Volatilité annualisée | $\sigma_{an} = \sigma_{jour}\sqrt{252}$ |
| EWMA | $\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$, $\lambda \approx 0{,}94$ |
| GARCH(1,1), variance de long terme | $\omega / (1 - \alpha - \beta)$ |
| VaR gaussienne | $VaR_\alpha = z_\alpha\,\sigma\,V$ ; $z_{95} \approx 1{,}645$, $z_{99} \approx 2{,}326$ |
| VaR sur $h$ jours | $VaR_h \approx VaR_1\sqrt h$ |
| Expected Shortfall gaussien | $ES_\alpha = \sigma V\, n(z_\alpha)/(1-\alpha)$ |
| Volatilité de deux actifs | $\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\rho\sigma_1\sigma_2$ |
| P&L d'options (delta-gamma-vega) | $\Delta V \approx \Delta\,\Delta S + \tfrac12\Gamma(\Delta S)^2 + \mathcal V\Delta\sigma$ |
| Backtesting (VaR 99 %, 250 j) | 2,5 exceptions attendues ; vert 0-4, orange 5-9, rouge ≥ 10 |
| DV01 | $D_{mod} \times V \times 0{,}0001$ |
| Ratio de Sharpe / d'information | $(R_p - r_f)/\sigma_p$ ; $(R_p - R_b)/TE$ |
| Couverture du bêta | $N = \beta V / (\text{indice} \times \text{multiplicateur})$ |

### Crédit et contrepartie

| Mesure | Formule |
|---|---|
| Perte attendue | $EL = PD \times LGD \times EAD$ |
| LGD | $1 - \text{taux de recouvrement}$ |
| EAD d'une ligne | $\text{tiré} + CCF \times \text{non tiré}$ |
| Triangle du crédit | $s \approx \lambda(1 - R)$ |
| Probabilité de survie | $e^{-\lambda T}$ |
| PD conditionnelle (Vasicek) | $N\big((N^{-1}(PD) + \sqrt R N^{-1}(0{,}999))/\sqrt{1-R}\big)$ |
| Capital IRB et RWA | $K = LGD(PD_{99{,}9} - PD)\times MA$ ; $RWA = 12{,}5\,K\,EAD$ |
| Exposition avec netting | $\max(\sum_i V_i, 0)$ |
| CVA | $LGD \times \sum EE(t_i)\,PD(t_{i-1},t_i)\,DF(t_i)$ |
| Concentration | $HHI = \sum w_i^2$ |

### Liquidité, bilan, capital

| Mesure | Formule |
|---|---|
| LCR | $HQLA / (\text{sorties} - \min(\text{entrées}, 75\,\%\ \text{sorties})) \ge 100\,\%$ |
| NSFR | $ASF / RSF \ge 100\,\%$ |
| Marge d'intérêt | $\Delta NII \approx \text{gap de révision} \times \Delta r$ |
| Gap de duration | $D_A - (L/A)D_L$ ; $\Delta E \approx -\text{gap}\times A \times \Delta y/(1+y)$ |
| Ratio CET1 | $CET1 / RWA \ge 4{,}5\,\% + 2{,}5\,\%$ + coussins |
| Ratio de levier | $\text{Tier 1} / \text{exposition} \ge 3\,\%$ |
| Risque opérationnel | $EL_{op} = \text{fréquence} \times \text{sévérité moyenne}$ |
""", r"""
### Market risk

| Measure | Formula |
|---|---|
| Annualised volatility | $\sigma_{ann} = \sigma_{day}\sqrt{252}$ |
| EWMA | $\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$, $\lambda \approx 0.94$ |
| GARCH(1,1), long-term variance | $\omega / (1 - \alpha - \beta)$ |
| Gaussian VaR | $VaR_\alpha = z_\alpha\,\sigma\,V$; $z_{95} \approx 1.645$, $z_{99} \approx 2.326$ |
| $h$-day VaR | $VaR_h \approx VaR_1\sqrt h$ |
| Gaussian Expected Shortfall | $ES_\alpha = \sigma V\, n(z_\alpha)/(1-\alpha)$ |
| Two-asset volatility | $\sigma_p^2 = w_1^2\sigma_1^2 + w_2^2\sigma_2^2 + 2w_1w_2\rho\sigma_1\sigma_2$ |
| Option P&L (delta-gamma-vega) | $\Delta V \approx \Delta\,\Delta S + \tfrac12\Gamma(\Delta S)^2 + \mathcal V\Delta\sigma$ |
| Backtesting (99% VaR, 250 d) | 2.5 exceptions expected; green 0-4, amber 5-9, red ≥ 10 |
| DV01 | $D_{mod} \times V \times 0.0001$ |
| Sharpe / information ratio | $(R_p - r_f)/\sigma_p$; $(R_p - R_b)/TE$ |
| Beta hedge | $N = \beta V / (\text{index} \times \text{multiplier})$ |

### Credit and counterparty

| Measure | Formula |
|---|---|
| Expected loss | $EL = PD \times LGD \times EAD$ |
| LGD | $1 - \text{recovery rate}$ |
| EAD of a line | $\text{drawn} + CCF \times \text{undrawn}$ |
| Credit triangle | $s \approx \lambda(1 - R)$ |
| Survival probability | $e^{-\lambda T}$ |
| Conditional PD (Vasicek) | $N\big((N^{-1}(PD) + \sqrt R N^{-1}(0.999))/\sqrt{1-R}\big)$ |
| IRB capital and RWA | $K = LGD(PD_{99.9} - PD)\times MA$; $RWA = 12.5\,K\,EAD$ |
| Exposure with netting | $\max(\sum_i V_i, 0)$ |
| CVA | $LGD \times \sum EE(t_i)\,PD(t_{i-1},t_i)\,DF(t_i)$ |
| Concentration | $HHI = \sum w_i^2$ |

### Liquidity, balance sheet, capital

| Measure | Formula |
|---|---|
| LCR | $HQLA / (\text{outflows} - \min(\text{inflows}, 75\%\ \text{outflows})) \ge 100\%$ |
| NSFR | $ASF / RSF \ge 100\%$ |
| Net interest income | $\Delta NII \approx \text{repricing gap} \times \Delta r$ |
| Duration gap | $D_A - (L/A)D_L$; $\Delta E \approx -\text{gap}\times A \times \Delta y/(1+y)$ |
| CET1 ratio | $CET1 / RWA \ge 4.5\% + 2.5\%$ + buffers |
| Leverage ratio | $\text{Tier 1} / \text{exposure} \ge 3\%$ |
| Operational risk | $EL_{op} = \text{frequency} \times \text{average severity}$ |
"""))
