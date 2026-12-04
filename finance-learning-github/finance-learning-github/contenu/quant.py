"""Module : Finance quantitative (calcul stochastique, simulation, séries temporelles, GARCH)."""

MODULE = {
    "id": "quant",
    "titre": "Finance quantitative : calcul stochastique et économétrie",
    "icone": "📐",
    "statut": "complet",
    "resume": "Mouvement brownien, calcul d'Itô, mouvement brownien géométrique, Ornstein-Uhlenbeck, Vasicek, CIR, "
              "Heston, changement de probabilité, Monte-Carlo, séries temporelles (AR, stationnarité, cointégration) "
              "et modèles GARCH.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "qt-c1",
            "titre": "1. Rappels de probabilités pour la finance",
            "contenu": r"""
### Les outils de base

- **Espérance et variance** : $\mathbb{E}[aX + b] = a\,\mathbb{E}[X] + b$, $\mathrm{Var}(aX + b) = a^2\,\mathrm{Var}(X)$.
- **Covariance** : $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)$.
- **Loi normale** $\mathcal N(\mu, \sigma^2)$ : moments centrés $\mathbb{E}[(X-\mu)^3] = 0$, $\mathbb{E}[(X-\mu)^4] = 3\sigma^4$
  (kurtosis de 3). Les rendements financiers ont une kurtosis **supérieure à 3** : queues épaisses.
- **Loi log-normale** : si $X \sim \mathcal N(m, s^2)$, alors $e^X$ est log-normale et
  $$
  \mathbb{E}[e^X] = e^{m + s^2/2}
  $$
  C'est la formule à connaître par cœur : le **terme de convexité** $s^2/2$ vient de l'inégalité de Jensen
  ($\mathbb{E}[e^X] \ge e^{\mathbb{E}[X]}$ car l'exponentielle est convexe).

### Théorèmes limites

- **Loi des grands nombres** : la moyenne empirique converge vers l'espérance (fondement du Monte-Carlo).
- **Théorème central limite** : $\sqrt N (\bar X_N - \mu) / \sigma \to \mathcal N(0, 1)$ ; l'erreur d'une moyenne
  décroît en $\sigma / \sqrt N$.

### Probabilités conditionnelles et martingales

- **Espérance conditionnelle** $\mathbb{E}[X \mid \mathcal F_t]$ : la meilleure prévision de $X$ avec l'information
  disponible en $t$. Propriété de la tour : $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal F_t]\big] = \mathbb{E}[X]$.
- **Martingale** : processus dont la meilleure prévision future est sa valeur actuelle,
  $\mathbb{E}[M_t \mid \mathcal F_s] = M_s$ pour $s \le t$. Un jeu équitable.
- **Idée centrale du pricing** : sous la probabilité risque-neutre, les prix **actualisés** sont des martingales.

### Corréler des variables normales

Pour simuler deux normales de corrélation $\rho$ à partir de deux normales indépendantes $Z_1, Z_2$ :

$$
X_1 = Z_1, \qquad X_2 = \rho\, Z_1 + \sqrt{1 - \rho^2}\, Z_2
$$

En dimension $n$, on utilise la **décomposition de Cholesky** de la matrice de corrélation : $\Sigma = L L^\top$,
puis $X = L Z$.
""",
            "points_cles": [
                "E[e^X] = e^(m + s²/2) pour X normale : terme de convexité.",
                "TCL : erreur d'une moyenne en σ/√N.",
                "Martingale : E[M_t | F_s] = M_s ; prix actualisés = martingales sous Q.",
                "Corrélation : X₂ = ρZ₁ + √(1 − ρ²)Z₂ ; Cholesky en dimension n.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "qt-c2",
            "titre": "2. Le mouvement brownien",
            "widget": "brownien",
            "contenu": r"""
### De la marche aléatoire au brownien

Une marche aléatoire fait des pas de $\pm\sqrt{\Delta t}$ toutes les $\Delta t$. Quand $\Delta t \to 0$, elle converge
(théorème de Donsker) vers le **mouvement brownien standard** $W_t$, défini par :

1. $W_0 = 0$ ;
2. trajectoires **continues** ;
3. accroissements **indépendants** : $W_t - W_s$ est indépendant de tout ce qui s'est passé avant $s$ ;
4. accroissements **gaussiens** : $W_t - W_s \sim \mathcal N(0,\ t - s)$.

### Propriétés à connaître

| Propriété | Formule |
|---|---|
| Moyenne et variance | $\mathbb{E}[W_t] = 0$, $\mathrm{Var}(W_t) = t$ (écart-type $\sqrt t$) |
| Covariance | $\mathrm{Cov}(W_s, W_t) = \min(s, t)$ |
| Moments | $\mathbb{E}[W_t^2] = t$, $\mathbb{E}[W_t^4] = 3t^2$ |
| Martingale | $W_t$, $W_t^2 - t$ et $e^{\sigma W_t - \sigma^2 t/2}$ sont des martingales |
| Invariance d'échelle | $c^{-1/2} W_{ct}$ est encore un brownien |
| Variation quadratique | $\sum (W_{t_{i+1}} - W_{t_i})^2 \to t$, d'où la règle $(dW_t)^2 = dt$ |

Exemple : $\mathrm{Cov}(W_2, W_5) = 2$ ; corrélation $= 2 / \sqrt{2 \times 5} \approx 0{,}63$.

### Des trajectoires très irrégulières

Une trajectoire brownienne est continue mais **dérivable nulle part** ; sa variation totale est infinie. C'est pourquoi
le calcul différentiel classique ne s'applique pas et qu'il faut le **calcul d'Itô** (chapitre suivant).

### Principe de réflexion

Pour $a > 0$, la probabilité que le brownien dépasse $a$ avant $T$ vaut **deux fois** la probabilité de finir au-dessus :

$$
P\Big(\max_{t \le T} W_t \ge a\Big) = 2\,P(W_T \ge a) = 2\Big(1 - N\big(a / \sqrt T\big)\Big)
$$

Exemple : $T = 1$, $a = 1$ : $2(1 - N(1)) \approx 31{,}7\,\%$. C'est la base du pricing des **options à barrière** : une
barrière « observée en continu » est touchée bien plus souvent qu'on ne le croit en ne regardant que le prix final.

### Questions d'entretien classiques

- Quelle est la loi de $W_1 + W_2$ ? $W_1 + W_2 = 2W_1 + (W_2 - W_1) \sim \mathcal N(0,\ 4 + 1) = \mathcal N(0, 5)$.
- $P(W_1 > 0 \text{ et } W_2 > 0)$ ? Avec la corrélation $\rho = 1/\sqrt2$ : $\tfrac14 + \tfrac{\arcsin \rho}{2\pi} = \tfrac38$.
""",
            "points_cles": [
                "W₀ = 0, trajectoires continues, accroissements indépendants N(0, t − s).",
                "Var(W_t) = t ; Cov(W_s, W_t) = min(s, t) ; E[W_t⁴] = 3t².",
                "Variation quadratique : (dW)² = dt ; dérivable nulle part.",
                "Principe de réflexion : P(max ≥ a) = 2P(W_T ≥ a).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "qt-c3",
            "titre": "3. Le calcul d'Itô",
            "contenu": r"""
### L'intégrale d'Itô

Pour un processus $H_t$ **non anticipatif** (qui ne dépend que du passé), $\int_0^T H_t\, dW_t$ est la limite des sommes
$\sum H_{t_i}\,(W_{t_{i+1}} - W_{t_i})$, où $H$ est évalué **au début** de chaque intervalle (comme une stratégie de
trading décidée avant de connaître le mouvement suivant).

Propriétés :
- **martingale** d'espérance nulle : $\mathbb{E}\big[\int_0^T H_t\, dW_t\big] = 0$ ;
- **isométrie d'Itô** : $\mathbb{E}\Big[\big(\int_0^T H_t\, dW_t\big)^2\Big] = \mathbb{E}\Big[\int_0^T H_t^2\, dt\Big]$.

### Le lemme d'Itô

Pour un processus d'Itô $dX_t = \mu_t\, dt + \sigma_t\, dW_t$ et une fonction $f(t, x)$ régulière :

$$
df(t, X_t) = \Big(\partial_t f + \mu_t\, \partial_x f + \tfrac12 \sigma_t^2\, \partial_{xx} f\Big)\, dt + \sigma_t\, \partial_x f\, dW_t
$$

**Règles de calcul** : $(dt)^2 = 0$, $dt\, dW_t = 0$, $(dW_t)^2 = dt$. Le terme $\tfrac12 \sigma^2 f''$ est la
différence avec le calcul classique.

### Exemples à savoir refaire

1. $f(x) = x^2$ appliqué à $W_t$ : $d(W_t^2) = 2W_t\, dW_t + dt$. En intégrant et en prenant l'espérance :
   $\mathbb{E}[W_t^2] = t$. On en déduit aussi
   $$
   \int_0^T W_t\, dW_t = \frac{W_T^2 - T}{2}
   $$
   (et non $W_T^2/2$ comme en calcul classique).
2. Mouvement brownien géométrique $dS = \mu S\, dt + \sigma S\, dW$ avec $f = \ln S$ :
   $$
   d\ln S_t = \big(\mu - \tfrac12 \sigma^2\big)\, dt + \sigma\, dW_t
   \quad\Rightarrow\quad
   S_T = S_0 \exp\Big(\big(\mu - \tfrac12 \sigma^2\big)T + \sigma W_T\Big)
   $$
3. Produit de deux processus : $d(XY) = X\, dY + Y\, dX + dX\, dY$ (le dernier terme vient de la covariation).

### Le lien avec Black-Scholes

On applique Itô au prix d'une option $V(t, S_t)$, on construit le portefeuille $V - \Delta S$ avec $\Delta = \partial_S V$ :
le terme en $dW$ disparaît, le portefeuille est **sans risque** et doit rapporter $r$. On obtient l'EDP :

$$
\partial_t V + r S\, \partial_S V + \tfrac12 \sigma^2 S^2\, \partial_{SS} V = r V
$$

Le rendement attendu $\mu$ a **disparu** : c'est la base de la valorisation risque-neutre.
""",
            "points_cles": [
                "Intégrale d'Itô : intégrande évalué au début de l'intervalle ; espérance nulle.",
                "Isométrie : E[(∫H dW)²] = E[∫H² dt].",
                "Itô : df = (∂ₜf + μ∂ₓf + ½σ²∂ₓₓf)dt + σ∂ₓf dW ; (dW)² = dt.",
                "∫W dW = (W_T² − T)/2 ; d ln S = (μ − σ²/2)dt + σ dW.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "qt-c4",
            "titre": "4. Les modèles de diffusion et le changement de probabilité",
            "contenu": r"""
### Le mouvement brownien géométrique (actions)

$$
dS_t = \mu S_t\, dt + \sigma S_t\, dW_t
\qquad
\mathbb{E}[S_T] = S_0 e^{\mu T},
\qquad
\text{médiane}(S_T) = S_0 e^{(\mu - \sigma^2/2) T}
$$

Exemple : $S_0 = 100$, $\mu = 10\,\%$, $\sigma = 20\,\%$, $T = 1$ : espérance $\approx 110{,}52$, médiane $\approx 108{,}33$.
La moyenne est **au-dessus** de la médiane : la loi log-normale est asymétrique (quelques très gros gains).

### Ornstein-Uhlenbeck et Vasicek (retour à la moyenne)

$$
dr_t = a\,(b - r_t)\, dt + \sigma\, dW_t
$$

- $b$ : niveau de long terme ; $a$ : **vitesse** de retour ; **demi-vie** d'un écart $= \ln 2 / a$.
- Loi stationnaire : $\mathcal N\big(b,\ \sigma^2 / (2a)\big)$.
- Exemple : $a = 0{,}5$ → demi-vie $\approx 1{,}39$ an.
- Défaut du modèle de Vasicek pour les taux : ils peuvent devenir **négatifs** (ce qui s'est d'ailleurs produit).

Le même processus modélise un **spread** entre deux actifs cointégrés (pair trading).

### CIR (Cox-Ingersoll-Ross)

$$
dr_t = a\,(b - r_t)\, dt + \sigma \sqrt{r_t}\, dW_t
$$

La volatilité diminue quand $r$ s'approche de zéro : les taux restent **positifs** si $2ab \ge \sigma^2$ (condition de
Feller).

### Heston (volatilité stochastique)

$$
dS_t = \mu S_t\, dt + \sqrt{v_t}\, S_t\, dW_t^S, \qquad dv_t = \kappa(\theta - v_t)\, dt + \xi \sqrt{v_t}\, dW_t^v,
\qquad d\langle W^S, W^v \rangle_t = \rho\, dt
$$

Une corrélation $\rho < 0$ (la vol monte quand l'action baisse) produit le **skew** des actions. Le modèle a une formule
quasi fermée par transformée de Fourier.

### Les sauts (Merton)

On ajoute des sauts poissonniens au brownien : cela crée des queues épaisses et un smile marqué à **court terme**, que
la diffusion seule ne peut pas produire.

### Changement de probabilité (Girsanov) et valorisation

Le théorème de **Girsanov** permet de changer le drift d'un brownien en changeant de probabilité. Sous la probabilité
**risque-neutre** $\mathbb{Q}$ :

$$
dS_t = r S_t\, dt + \sigma S_t\, dW_t^{\mathbb{Q}}
\qquad
V_0 = e^{-rT}\, \mathbb{E}^{\mathbb{Q}}\big[\text{payoff}(S_T)\big]
$$

Le **théorème de Feynman-Kac** fait le lien : cette espérance est solution de l'EDP de Black-Scholes. Deux façons de
calculer le même prix : résoudre l'EDP (différences finies) ou calculer l'espérance (Monte-Carlo).
""",
            "points_cles": [
                "GBM : E[S_T] = S₀e^(μT), médiane S₀e^((μ − σ²/2)T).",
                "Ornstein-Uhlenbeck : demi-vie ln 2 / a ; loi stationnaire N(b, σ²/(2a)).",
                "CIR : taux positifs si 2ab ≥ σ² ; Heston : vol stochastique, ρ < 0 → skew.",
                "Girsanov : sous Q, le drift devient r ; Feynman-Kac relie espérance et EDP.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "qt-c5",
            "titre": "5. Monte-Carlo et schémas numériques",
            "widget": "monte_carlo",
            "contenu": r"""
### Le principe

$$
V_0 \approx e^{-rT}\, \frac{1}{N} \sum_{i=1}^{N} \text{payoff}\big(S_T^{(i)}\big)
$$

On simule $N$ scénarios sous $\mathbb{Q}$, on calcule le payoff de chacun, on fait la moyenne et on actualise.

### Simuler les trajectoires

- **Schéma exact** pour le brownien géométrique :
  $S_{t+\Delta t} = S_t \exp\big((r - \tfrac12\sigma^2)\Delta t + \sigma\sqrt{\Delta t}\, Z\big)$, $Z \sim \mathcal N(0,1)$.
- **Euler-Maruyama** pour une diffusion générale : $X_{t+\Delta t} = X_t + \mu(X_t)\,\Delta t + \sigma(X_t)\sqrt{\Delta t}\, Z$.
  Simple, mais avec un biais de discrétisation qui diminue avec $\Delta t$.
- **Normales** : générées par la méthode de Box-Muller ou par l'inverse de la fonction de répartition.
- **Plusieurs actifs corrélés** : décomposition de Cholesky (chapitre 1).

### La précision

L'erreur standard vaut $\hat\sigma_{payoff} / \sqrt N$ ; intervalle de confiance à 95 % :
$\hat V \pm 1{,}96\, \hat\sigma / \sqrt N$. Pour **diviser l'erreur par deux**, il faut **quatre fois** plus de
simulations. Exemple : écart-type des payoffs $20$, $N = 10\,000$ : erreur standard $0{,}2$.

### Réduire la variance

| Technique | Principe |
|---|---|
| **Variables antithétiques** | Utiliser $Z$ et $-Z$ : les erreurs se compensent en partie |
| **Variable de contrôle** | Corriger avec un produit proche au prix connu : $\hat V + c\,(\text{prix exact} - \hat V_{contrôle})$ |
| **Échantillonnage préférentiel** | Simuler davantage les scénarios utiles (option très hors de la monnaie) |
| **Quasi-Monte-Carlo** | Suites à faible discrépance (Sobol) au lieu de nombres aléatoires |

### Les grecques par Monte-Carlo

**Différences finies** : $\Delta \approx \big(V(S_0 + h) - V(S_0 - h)\big) / 2h$, avec les **mêmes nombres aléatoires**
pour les deux prix (sinon le bruit domine). Méthodes plus avancées : trajectorielle (*pathwise*), rapport de
vraisemblance, différentiation automatique (AAD), très utilisée dans les banques pour les xVA.

### Quand l'utiliser ?

Options dépendantes du chemin, multi-sous-jacents, modèles complexes (volatilité stochastique, sauts), calculs de
risque (VaR, xVA). Pour les options américaines : régression de Longstaff-Schwartz.
""",
            "points_cles": [
                "V₀ ≈ e^(−rT) × moyenne des payoffs simulés sous Q.",
                "Erreur standard σ/√N : 4 fois plus de simulations pour diviser l'erreur par 2.",
                "Antithétiques, variable de contrôle, importance sampling, quasi-MC.",
                "Grecques : différences finies avec les mêmes nombres aléatoires.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "qt-c6",
            "titre": "6. Séries temporelles : stationnarité, AR, cointégration",
            "contenu": r"""
### Stationnarité

Une série est **stationnaire** (au sens faible) si sa moyenne, sa variance et ses autocovariances ne dépendent pas du
temps. Les **rendements** sont à peu près stationnaires ; les **prix** ne le sont pas (marche aléatoire, racine
unitaire). Régresser deux séries non stationnaires l'une sur l'autre donne des **corrélations fallacieuses**.

### Le processus AR(1)

$$
x_t = c + \phi\, x_{t-1} + \varepsilon_t, \qquad \varepsilon_t \sim \text{bruit blanc}(0, \sigma^2)
$$

- stationnaire si $|\phi| < 1$ ; moyenne $c / (1 - \phi)$ ; variance $\sigma^2 / (1 - \phi^2)$ ;
- autocorrélation d'ordre $k$ : $\phi^k$ ;
- demi-vie d'un choc : $\ln 0{,}5 / \ln \phi$ ;
- $\phi = 1$ : **marche aléatoire** (racine unitaire), non stationnaire.

Exemple : $\phi = 0{,}8$, $\sigma = 1$ : variance $= 1 / 0{,}36 \approx 2{,}78$ ; demi-vie $\approx 3{,}1$ périodes.

Les modèles **MA** (moyenne mobile des chocs passés) et **ARMA** combinent les deux ; on choisit les ordres avec les
autocorrélations (ACF, PACF) et des critères d'information (AIC, BIC).

### Tester une racine unitaire

Le test de **Dickey-Fuller augmenté** (ADF) régresse $\Delta x_t$ sur $x_{t-1}$ : l'hypothèse nulle est « racine
unitaire » (non stationnaire). Rejeter cette hypothèse, c'est conclure à la stationnarité.

### Cointégration et pair trading

Deux prix non stationnaires sont **cointégrés** si une combinaison $x_t - \beta y_t$ est **stationnaire** : ils peuvent
dériver, mais leur écart revient vers sa moyenne. Méthode d'Engle-Granger : régresser $x$ sur $y$, puis tester la
stationnarité des résidus (ADF).

**Pair trading** : quand l'écart s'éloigne de sa moyenne (par exemple au-delà de 2 écarts-types), on vend l'actif cher
et on achète l'actif bon marché, en pariant sur le retour à la moyenne (vitesse mesurée par la demi-vie d'un processus
d'Ornstein-Uhlenbeck ajusté sur l'écart). Risque : la relation se casse (changement de régime).

### Les faits stylisés des rendements

1. Quasi-absence d'autocorrélation des **rendements** (marchés à peu près efficients).
2. Forte autocorrélation des **rendements au carré** ou en valeur absolue : la volatilité est **persistante** (grappes).
3. **Queues épaisses** (kurtosis > 3) et asymétrie négative sur les actions.
4. **Effet de levier** : la volatilité monte davantage après une baisse qu'après une hausse.

Ces faits motivent les modèles GARCH (chapitre suivant).
""",
            "points_cles": [
                "Prix non stationnaires (racine unitaire), rendements ≈ stationnaires.",
                "AR(1) : variance σ²/(1 − φ²), autocorrélation φᵏ, demi-vie ln 0,5 / ln φ.",
                "Test ADF : H₀ = racine unitaire ; cointégration = combinaison stationnaire.",
                "Faits stylisés : rendements peu autocorrélés, volatilité persistante, queues épaisses, effet de levier.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "qt-c7",
            "titre": "7. Modéliser la volatilité : ARCH, GARCH et extensions",
            "widget": "garch",
            "contenu": r"""
### Le modèle GARCH(1,1)

Le rendement s'écrit $r_t = \sigma_t\, z_t$ avec $z_t \sim \mathcal N(0, 1)$, et la variance conditionnelle évolue selon :

$$
\sigma_t^2 = \omega + \alpha\, r_{t-1}^2 + \beta\, \sigma_{t-1}^2, \qquad \omega > 0,\ \alpha, \beta \ge 0,\ \alpha + \beta < 1
$$

- $\alpha$ : **réaction** aux chocs récents ; $\beta$ : **persistance** de la volatilité passée ;
- $\alpha + \beta$ : persistance totale, souvent entre $0{,}95$ et $0{,}99$ en données journalières ;
- variance de **long terme** : $\bar\sigma^2 = \omega / (1 - \alpha - \beta)$.

Exemple : $\omega = 0{,}000002$, $\alpha = 0{,}10$, $\beta = 0{,}85$ : $\bar\sigma^2 = 0{,}000002 / 0{,}05 = 0{,}00004$,
soit une volatilité journalière de $0{,}63\,\%$ et annuelle d'environ $10\,\%$.

L'**ARCH** (Engle, 1982) ne garde que le terme en $r_{t-1}^2$ ; le **GARCH** (Bollerslev, 1986) ajoute $\beta\sigma_{t-1}^2$,
ce qui résume tout le passé en peu de paramètres.

### Prévoir la volatilité

$$
\mathbb{E}_t\big[\sigma_{t+h}^2\big] = \bar\sigma^2 + (\alpha + \beta)^{h}\,\big(\sigma_t^2 - \bar\sigma^2\big)
$$

La prévision **revient vers la variance de long terme** à la vitesse $\alpha + \beta$ ; demi-vie
$= \ln 0{,}5 / \ln(\alpha + \beta)$ ($\approx 13{,}5$ jours pour $0{,}95$). Conséquence : en période de stress, la
volatilité prévue à long terme est plus basse que la volatilité actuelle (structure par terme **inversée**), comme sur
le marché des options.

### Estimer les paramètres : le maximum de vraisemblance

Avec des chocs gaussiens, on maximise :

$$
\ln L = -\frac12 \sum_t \left( \ln(2\pi) + \ln \sigma_t^2 + \frac{r_t^2}{\sigma_t^2} \right)
$$

en calculant $\sigma_t^2$ par récurrence. On vérifie ensuite que les rendements standardisés $r_t / \sigma_t$ n'ont
plus d'autocorrélation au carré. Avec des **queues épaisses**, on remplace la normale par une loi de Student.

### Les extensions

| Modèle | Ce qu'il ajoute |
|---|---|
| **EWMA** (RiskMetrics) | $\omega = 0$, $\alpha + \beta = 1$ ($\lambda = 0{,}94$) : pas de retour à la moyenne (« IGARCH ») |
| **GJR-GARCH** | Un terme supplémentaire pour les chocs **négatifs** : effet de levier |
| **EGARCH** | Modélise $\ln \sigma_t^2$ : pas de contrainte de signe, effet asymétrique |
| **GARCH multivarié** (DCC) | Corrélations dynamiques entre actifs |
| **Volatilité réalisée** (HAR) | Utilise les données intrajournalières ; modèle en moyennes journalière, hebdomadaire, mensuelle |

### Usages

VaR et Expected Shortfall conditionnelles, prévision de volatilité pour le pricing et le trading de volatilité,
dimensionnement des positions (*volatility targeting*), stress tests.
""",
            "points_cles": [
                "GARCH(1,1) : σ²ₜ = ω + αr²ₜ₋₁ + βσ²ₜ₋₁, avec α + β < 1.",
                "Variance de long terme ω/(1 − α − β).",
                "Prévision : σ̄² + (α + β)ʰ(σ²ₜ − σ̄²) ; demi-vie ln 0,5 / ln(α + β).",
                "Estimation par maximum de vraisemblance ; GJR/EGARCH pour l'effet de levier.",
            ],
        },
    ],
    "quiz": [
        {"id": "qt-q01", "type": "nombre", "question": r"$W$ brownien standard. Écart-type de $W_4$ ?",
         "reponse": 2, "tolerance": 0.001, "explication": r"$\mathrm{Var}(W_4) = 4$, écart-type $= 2$."},
        {"id": "qt-q02", "type": "nombre", "question": r"$\mathrm{Cov}(W_2, W_5)$ ?",
         "reponse": 2, "tolerance": 0.001, "explication": r"$\mathrm{Cov}(W_s, W_t) = \min(s, t) = 2$."},
        {"id": "qt-q03", "type": "nombre", "question": r"$\mathbb{E}[W_2^4]$ ?",
         "reponse": 12, "tolerance": 0.001, "explication": r"$\mathbb{E}[W_t^4] = 3t^2 = 12$."},
        {"id": "qt-q04", "type": "nombre", "question": r"Variance de $W_1 + W_2$ ?",
         "reponse": 5, "tolerance": 0.001,
         "explication": r"$W_1 + W_2 = 2W_1 + (W_2 - W_1)$ : variance $4 + 1 = 5$."},
        {"id": "qt-q05", "type": "nombre",
         "question": r"Probabilité (en %, 1 décimale) que $\max_{t \le 1} W_t$ dépasse $1$ ? ($N(1) \approx 0{,}8413$)",
         "reponse": 31.7, "tolerance": 0.1,
         "explication": r"Principe de réflexion : $2(1 - 0{,}8413) \approx 31{,}7\,\%$."},
        {"id": "qt-q06", "type": "qcm", "question": r"Que vaut $\int_0^T W_t\, dW_t$ ?",
         "choix": [r"$W_T^2 / 2$", r"$(W_T^2 - T)/2$", r"$T/2$", r"$0$"], "reponse": 1,
         "explication": r"Par Itô, $d(W^2) = 2W\,dW + dt$, donc $\int W\,dW = (W_T^2 - T)/2$."},
        {"id": "qt-q07", "type": "qcm", "question": "Dans le calcul d'Itô, à quoi est égal (dW)² ?",
         "choix": ["0", "dt", "dW", "1"], "reponse": 1,
         "explication": "C'est la variation quadratique du brownien ; dt·dW et (dt)² valent 0."},
        {"id": "qt-q08", "type": "nombre",
         "question": r"GBM avec $\mu = 8\,\%$ et $\sigma = 20\,\%$. Drift de $\ln S_t$, en % ?",
         "reponse": 6, "tolerance": 0.001, "explication": r"$\mu - \sigma^2/2 = 8 - 2 = 6\,\%$."},
        {"id": "qt-q09", "type": "nombre",
         "question": r"GBM : $S_0 = 100$, $\mu = 10\,\%$, $\sigma = 20\,\%$, $T = 1$. Espérance de $S_T$ (2 décimales) ?",
         "reponse": 110.52, "tolerance": 0.02, "explication": r"$100\, e^{0{,}1} \approx 110{,}52$."},
        {"id": "qt-q10", "type": "nombre", "question": r"Même GBM. Médiane de $S_T$ (2 décimales) ?",
         "reponse": 108.33, "tolerance": 0.02, "explication": r"$100\, e^{0{,}1 - 0{,}02} = 100\, e^{0{,}08} \approx 108{,}33$."},
        {"id": "qt-q11", "type": "nombre",
         "question": r"Ornstein-Uhlenbeck avec vitesse de retour $a = 0{,}5$ par an. Demi-vie en années (2 décimales) ?",
         "reponse": 1.39, "tolerance": 0.01, "explication": r"$\ln 2 / 0{,}5 \approx 1{,}39$ an."},
        {"id": "qt-q12", "type": "qcm", "question": "Quel est le principal défaut du modèle de Vasicek pour les taux ?",
         "choix": ["Il n'a pas de retour à la moyenne", "Les taux peuvent devenir négatifs",
                   "Il n'a pas de formule fermée", "La volatilité est nulle"], "reponse": 1,
         "explication": "Le bruit gaussien autorise des taux négatifs ; le modèle CIR (racine de r) les évite."},
        {"id": "qt-q13", "type": "qcm", "question": "Sous la probabilité risque-neutre, quel est le drift d'une action sans dividende ?",
         "choix": ["Son rendement espéré μ", "Le taux sans risque r", "Zéro", "La volatilité σ"], "reponse": 1,
         "explication": "Par Girsanov, le drift μ est remplacé par r : les prix actualisés deviennent des martingales."},
        {"id": "qt-q14", "type": "nombre",
         "question": r"Monte-Carlo : écart-type des payoffs $20$, $N = 10\,000$ simulations. Erreur standard ?",
         "reponse": 0.2, "tolerance": 0.001, "explication": r"$20 / \sqrt{10\,000} = 0{,}2$."},
        {"id": "qt-q15", "type": "nombre",
         "question": "Par combien faut-il multiplier le nombre de simulations pour diviser l'erreur Monte-Carlo par 2 ?",
         "reponse": 4, "tolerance": 0.001, "explication": r"Erreur en $1/\sqrt N$ : $\sqrt 4 = 2$."},
        {"id": "qt-q16", "type": "nombre",
         "question": r"Pour corréler $X_2$ avec $Z_1$ à $\rho = 0{,}6$ : $X_2 = 0{,}6\,Z_1 + c\,Z_2$. Que vaut $c$ ?",
         "reponse": 0.8, "tolerance": 0.001, "explication": r"$c = \sqrt{1 - 0{,}36} = 0{,}8$."},
        {"id": "qt-q17", "type": "nombre",
         "question": r"AR(1) avec $\phi = 0{,}8$ et bruit de variance $1$. Variance stationnaire (2 décimales) ?",
         "reponse": 2.78, "tolerance": 0.01, "explication": r"$1 / (1 - 0{,}64) \approx 2{,}78$."},
        {"id": "qt-q18", "type": "qcm", "question": "Dans le test de Dickey-Fuller augmenté, l'hypothèse nulle est…",
         "choix": ["la série est stationnaire", "la série a une racine unitaire (non stationnaire)",
                   "les résidus sont normaux", "il n'y a pas d'autocorrélation"], "reponse": 1,
         "explication": "Rejeter H₀, c'est conclure à la stationnarité."},
        {"id": "qt-q19", "type": "qcm", "question": "Deux prix sont cointégrés si…",
         "choix": ["leur corrélation dépasse 0,9", "une combinaison linéaire des deux est stationnaire",
                   "leurs rendements sont égaux", "ils ont la même volatilité"], "reponse": 1,
         "explication": "Leur écart revient vers sa moyenne : c'est la base du pair trading."},
        {"id": "qt-q20", "type": "nombre",
         "question": r"GARCH(1,1) : $\omega = 0{,}000002$, $\alpha = 0{,}10$, $\beta = 0{,}85$. Volatilité journalière de long terme en % (2 décimales) ?",
         "reponse": 0.63, "tolerance": 0.01,
         "explication": r"$\bar\sigma^2 = 0{,}000002 / 0{,}05 = 0{,}00004$, $\bar\sigma \approx 0{,}63\,\%$."},
        {"id": "qt-q21", "type": "nombre",
         "question": r"GARCH avec $\alpha + \beta = 0{,}95$. Demi-vie d'un choc de volatilité, en jours (1 décimale) ?",
         "reponse": 13.5, "tolerance": 0.1, "explication": r"$\ln 0{,}5 / \ln 0{,}95 \approx 13{,}5$ jours."},
        {"id": "qt-q22", "type": "nombre",
         "question": r"GARCH : $\bar\sigma^2 = 0{,}0001$, $\sigma_t^2 = 0{,}0004$, $\alpha + \beta = 0{,}9$. Variance prévue dans 2 jours (en $10^{-4}$, 2 décimales) ?",
         "reponse": 3.43, "tolerance": 0.01,
         "explication": r"$0{,}0001 + 0{,}9^2 \times 0{,}0003 = 0{,}000343$."},
        {"id": "qt-q23", "type": "qcm", "question": "Quel fait stylisé justifie les modèles GARCH ?",
         "choix": ["Les rendements sont très autocorrélés", "Les rendements au carré sont autocorrélés (volatilité en grappes)",
                   "Les prix sont stationnaires", "La volatilité est constante"], "reponse": 1,
         "explication": "Les journées agitées se suivent : la variance conditionnelle dépend du passé."},
        {"id": "qt-q24", "type": "qcm", "question": "L'EWMA de RiskMetrics est un GARCH(1,1) particulier avec…",
         "choix": ["ω > 0 et α + β < 1", "ω = 0 et α + β = 1", "β = 0", "α = 0"], "reponse": 1,
         "explication": "Pas de variance de long terme : la volatilité ne revient pas vers une moyenne."},
    ],
    "flashcards": [
        {"id": "qt-f01", "recto": "Définition du mouvement brownien", "verso": "W₀ = 0, trajectoires continues, accroissements indépendants et gaussiens N(0, t − s)."},
        {"id": "qt-f02", "recto": "Covariance du brownien", "verso": r"$\mathrm{Cov}(W_s, W_t) = \min(s, t)$"},
        {"id": "qt-f03", "recto": "Principe de réflexion", "verso": r"$P(\max_{t\le T} W_t \ge a) = 2P(W_T \ge a)$"},
        {"id": "qt-f04", "recto": "Espérance d'une log-normale", "verso": r"$\mathbb{E}[e^X] = e^{m + s^2/2}$ si $X \sim \mathcal N(m, s^2)$"},
        {"id": "qt-f05", "recto": "Lemme d'Itô", "verso": r"$df = (\partial_t f + \mu\partial_x f + \tfrac12\sigma^2\partial_{xx}f)dt + \sigma\partial_x f\,dW$"},
        {"id": "qt-f06", "recto": "Isométrie d'Itô", "verso": r"$\mathbb{E}[(\int H\,dW)^2] = \mathbb{E}[\int H^2\,dt]$"},
        {"id": "qt-f07", "recto": r"$\int_0^T W\,dW$", "verso": r"$(W_T^2 - T)/2$"},
        {"id": "qt-f08", "recto": "Solution du GBM", "verso": r"$S_T = S_0\exp((\mu - \sigma^2/2)T + \sigma W_T)$"},
        {"id": "qt-f09", "recto": "Ornstein-Uhlenbeck / Vasicek", "verso": r"$dr = a(b - r)dt + \sigma dW$ ; demi-vie $\ln 2/a$ ; loi stationnaire $\mathcal N(b, \sigma^2/2a)$"},
        {"id": "qt-f10", "recto": "Condition de Feller (CIR)", "verso": r"$2ab \ge \sigma^2$ : le taux reste strictement positif."},
        {"id": "qt-f11", "recto": "Girsanov", "verso": "Changer de probabilité change le drift : sous Q, une action rapporte r en moyenne."},
        {"id": "qt-f12", "recto": "Erreur Monte-Carlo", "verso": r"$\hat\sigma/\sqrt N$ ; IC 95 % : $\pm 1{,}96\,\hat\sigma/\sqrt N$."},
        {"id": "qt-f13", "recto": "AR(1)", "verso": r"$x_t = c + \phi x_{t-1} + \varepsilon_t$ ; variance $\sigma^2/(1-\phi^2)$ ; autocorrélation $\phi^k$."},
        {"id": "qt-f14", "recto": "Cointégration", "verso": "Deux séries non stationnaires dont une combinaison linéaire est stationnaire."},
        {"id": "qt-f15", "recto": "GARCH(1,1)", "verso": r"$\sigma_t^2 = \omega + \alpha r_{t-1}^2 + \beta\sigma_{t-1}^2$ ; long terme $\omega/(1-\alpha-\beta)$."},
        {"id": "qt-f16", "recto": "Prévision GARCH", "verso": r"$\mathbb{E}_t[\sigma_{t+h}^2] = \bar\sigma^2 + (\alpha+\beta)^h(\sigma_t^2 - \bar\sigma^2)$"},
    ],
}
