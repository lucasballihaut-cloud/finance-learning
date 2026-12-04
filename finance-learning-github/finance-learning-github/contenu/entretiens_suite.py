"""Questions d'entretien issues du document « Questions d'entretien d'embauche finance de marché » (2021).

Les réponses du document ont été reprises, corrigées quand elles étaient fausses, mises à jour (fin du LIBOR et de
l'EONIA, DAX à 40 valeurs…) et complétées quand elles manquaient.
Le champ "theme" est un indice dans la liste THEMES de contenu/entretiens.py.
"""

# Indices des thèmes (voir THEMES dans contenu/entretiens.py)
COMPORTEMENTAL, DERIVES, OPTIONS, STRATEGIES, GRECQUES, TAUX, STRUCTURES, MARCHES, RISQUE, GESTION, QUANT = range(11)


def _q(qid, typ, metiers, theme, question, corrige):
    return {"id": qid, "type": typ, "metiers": metiers, "theme": theme, "question": question, "corrige": corrige}


T, C = "Technique", "Comportemental"
TOUS = ["Tous"]

QUESTIONS_SUITE = [
    # ================================================================ Dérivés et produits linéaires
    _q("ent-p01", T, TOUS, DERIVES, "Qu'est-ce qu'un contrat à terme ? Quel est le prix à terme ?", r"""
Un **contrat à terme** est un accord entre deux parties pour acheter ou vendre un actif à une **date future**, à un
**prix fixé aujourd'hui** (le prix à terme). Contrairement à une option, c'est un **engagement ferme** : les deux
parties sont obligées d'exécuter l'échange.

Le **prix à terme** n'est pas une prévision : il découle de l'absence d'arbitrage (cash-and-carry). Sans dividende,
$F_0 = S_0 e^{rT}$ ; il vaut le spot augmenté du coût de portage. Le contrat ne coûte rien à la signature.
"""),
    _q("ent-p02", T, ["Sales", "Trading"], DERIVES, "Qu'est-ce qu'un forward ? Donnez un exemple d'utilisation.", r"""
Un **forward** est un engagement ferme, négocié **de gré à gré** (OTC), d'acheter ou de vendre un actif à une date
future à un prix convenu $K$. Payoff à maturité : acheteur $S_T - K$, vendeur $K - S_T$.

**Exemple** : un trésorier américain devra payer $1$ M€ dans 6 mois. Il craint une hausse de l'euro. Il **achète
des euros à terme** à 6 mois, par exemple à $1{,}1000$ dollar par euro : quel que soit le cours dans 6 mois, il paiera
$1{,}1$ million de dollars. Il supprime le risque de change, mais renonce au gain si l'euro baisse.
"""),
    _q("ent-p03", T, TOUS, DERIVES, "Quelle différence entre un forward et un future ?", r"""
| | Forward | Future |
|---|---|---|
| Marché | De gré à gré (OTC) | Organisé (bourse) |
| Contrat | Sur mesure | Standardisé (taille, échéances) |
| Contrepartie | La banque en face | La chambre de compensation |
| Règlement | À maturité | Appels de marge **quotidiens** |
| Risque de contrepartie | Oui | Très faible |
| Sortie avant terme | Difficile | Facile (on revend le contrat) |

Avec des taux déterministes, les deux ont le même prix théorique.
"""),
    _q("ent-p04", T, ["Trading", "Structuration", "Sales"], DERIVES,
       "Comment calcule-t-on un prix forward : action sans dividende, avec dividende, devise ?", r"""
Par **cash-and-carry** (acheter le sous-jacent en empruntant, le porter jusqu'à $T$) :

- action sans dividende : $F_0 = S_0\, e^{rT}$ ;
- action avec un rendement de dividende continu $q$ : $F_0 = S_0\, e^{(r - q)T}$ ;
- devise (cotation en devise domestique par unité de devise étrangère) : $F_0 = S_0\, e^{(r_{dom} - r_{étr})T}$.

Exemple : EUR/USD à $1{,}10$ (dollars par euro), taux américain $4\,\%$, taux euro $2\,\%$, 1 an :
$F = 1{,}10\, e^{0{,}02} \approx 1{,}1222$. La devise au taux le plus élevé cote en déport à terme.
"""),
    _q("ent-p05", T, ["Trading", "Sales"], DERIVES, "Qu'est-ce que le cash-and-carry ?", r"""
C'est la stratégie qui **réplique un forward** : acheter le sous-jacent **au comptant** en empruntant l'argent, le
porter (stockage, dividendes encaissés) et le **vendre à terme**.

- Si le future cote **au-dessus** de son prix théorique : on achète le comptant, on vend le future, gain sans risque
  (*cash-and-carry*).
- S'il cote **en dessous** : on vend le comptant (à découvert), on achète le future (*reverse cash-and-carry*).

C'est ce qui maintient la **base** (future − spot) proche de sa valeur théorique.
"""),
    _q("ent-p06", T, ["Trading", "Structuration"], DERIVES,
       "Qu'est-ce qu'un taux repo ? Et quel est le rôle des dividendes dans le prix d'un forward ?", r"""
**Repo** (pension livrée) : on vend un titre en s'engageant à le racheter plus tard ; c'est un **prêt garanti** par
ce titre. Le **taux repo** est le taux de ce financement.

- Sur les dérivés actions, le « repo » d'une action est le **coût (ou le revenu) du prêt de titres** : il s'ajoute au
  dividende dans le portage, $F = S\, e^{(r - q - \text{repo})T}$ (une action difficile à emprunter a un repo élevé et
  un forward plus bas).
- Attention à la confusion fréquente : le **taux de refinancement** de la BCE (le « refi ») est le taux auquel elle
  prête aux banques contre collatéral, via des opérations de type repo, mais ce n'est pas « le » taux repo du marché.

**Dividende** : part du bénéfice versée aux actionnaires. Le jour du détachement, le cours baisse d'environ le
dividende. Des dividendes attendus plus élevés **baissent le forward**, donc le prix des calls, et augmentent celui
des puts.
"""),
    _q("ent-p07", T, TOUS, DERIVES, "Que signifient report et déport (contango et backwardation) ?", r"""
- **Report / contango** : le **future cote au-dessus du spot**. Cas normal quand le portage est positif (taux,
  stockage) : marché bien approvisionné.
- **Déport / backwardation** : le **future cote en dessous du spot**. Cas d'un marché tendu (stocks bas, fort
  *convenience yield*) ou d'un actif à fort rendement (dividendes élevés).

Conséquence pour un investisseur qui **roule** des futures longs : il perd en contango (roll yield négatif) et gagne
en backwardation.

⚠️ Le document source définissait la backwardation à l'envers : en backwardation, le prix **comptant est supérieur**
au prix futur.
"""),
    _q("ent-p08", T, ["Sales", "Trading"], DERIVES, "Qu'est-ce qu'un CFD ?", r"""
Un **CFD** (*contract for difference*) est un contrat entre un client et un courtier qui échange la **différence de
prix** d'un sous-jacent (action, indice, devise, matière première) entre l'ouverture et la fermeture de la position,
**sans détenir l'actif**.

- Effet de levier : on ne dépose qu'une marge.
- On peut être acheteur ou vendeur.
- Coûts : fourchette, financement quotidien des positions.
- Produit très risqué pour les particuliers : en Europe, l'ESMA en limite le levier et impose des avertissements
  (une majorité de comptes particuliers perdent de l'argent).
"""),
    _q("ent-p09", T, ["Sales", "Structuration"], DERIVES, "Qu'est-ce qu'un warrant ? En quoi diffère-t-il d'une option ?", r"""
Un **warrant** est un titre qui donne, contre une prime, le droit d'acheter (call) ou de vendre (put) un actif à un
prix fixé, jusqu'à ou à une date donnée.

| | Warrant | Option listée |
|---|---|---|
| Émetteur | Une **banque** (ou l'entreprise elle-même) | Contrat standardisé de la bourse, entre investisseurs |
| Vente | L'investisseur **ne peut qu'acheter** (pas de vente à découvert du warrant) | On peut acheter ou vendre |
| Risque | Risque de crédit de l'émetteur | Chambre de compensation |
| Liquidité | Assurée par l'émetteur (teneur de marché) | Carnet d'ordres |

Les warrants émis par une entreprise sur ses propres actions créent de **nouvelles actions** à l'exercice (dilution).
"""),
    _q("ent-p10", T, ["Sales", "Trading"], DERIVES, "Qu'est-ce que l'effet de levier d'une option ?", r"""
L'**effet de levier** (ou élasticité) mesure de combien de % varie le prix de l'option quand le sous-jacent varie de
$1\,\%$ :

$$
\text{élasticité} = \Delta \times \frac{S}{\text{prix de l'option}}
$$

Exemple : action à $100$, call à $5$, delta $0{,}5$ : élasticité $= 0{,}5 \times 100 / 5 = 10$. Si l'action monte de
$1\,\%$, le call gagne environ $10\,\%$.

Elle est **positive pour un call**, **négative pour un put** (le put gagne quand l'action baisse). Le levier est plus
fort pour les options hors de la monnaie et à courte échéance, mais la probabilité de tout perdre aussi.
"""),

    # ================================================================ Options et pricing
    _q("ent-p11", T, TOUS, OPTIONS, "Qu'est-ce qu'une option ? Donnez les payoffs d'un call et d'un put, achetés et vendus.", r"""
Une **option** donne le **droit, et non l'obligation**, d'acheter (call) ou de vendre (put) un sous-jacent à un prix
fixé (le strike $K$), à ou jusqu'à une date donnée, contre une **prime**.

| Position | Payoff à maturité |
|---|---|
| Long call | $\max(S_T - K, 0)$ : exercé si $S_T > K$ |
| Short call | $-\max(S_T - K, 0) = \min(K - S_T, 0)$ |
| Long put | $\max(K - S_T, 0)$ : exercé si $S_T < K$ |
| Short put | $-\max(K - S_T, 0) = \min(S_T - K, 0)$ |

Le P&L retire (acheteur) ou ajoute (vendeur) la prime. L'acheteur perd au maximum la prime ; un vendeur de call nu a
une perte potentiellement illimitée.
"""),
    _q("ent-p12", T, TOUS, OPTIONS, "Qu'est-ce qu'une option vanille ? Une option exotique ?", r"""
- **Vanille** : call ou put standard, européen ou américain, dont le payoff ne dépend que du prix final du sous-jacent.
- **Exotique** : tout ce qui est plus complexe : payoff qui dépend du **chemin** (barrière, asiatique, lookback), d'un
  **montant fixe** (digitale), de **plusieurs sous-jacents** (worst-of, best-of, panier), d'une **autre devise**
  (quanto), de dates multiples (cliquet, autocall).

Les exotiques sont surtout traités de gré à gré et sont les briques des produits structurés.
"""),
    _q("ent-p13", T, TOUS, OPTIONS, "Que représente la prime d'une option ?", r"""
$$
\text{prime} = \text{valeur intrinsèque} + \text{valeur temps}
$$

- **Valeur intrinsèque** : ce que rapporterait un exercice **immédiat** : $\max(S - K, 0)$ pour un call,
  $\max(K - S, 0)$ pour un put. Nulle pour une option hors de la monnaie.
- **Valeur temps** : le reste. Elle rémunère la possibilité que le sous-jacent bouge favorablement d'ici
  l'échéance ; elle est maximale **à la monnaie**, augmente avec la volatilité et la durée, et tend vers zéro à
  l'échéance (theta).

Exemple : call 100, spot 110, prime 14 : valeur intrinsèque 10, valeur temps 4.
"""),
    _q("ent-p14", T, TOUS, OPTIONS, "Option européenne, américaine, bermudéenne : quelles différences ?", r"""
- **Européenne** : exercice **uniquement à l'échéance**.
- **Américaine** : exercice **à tout moment** jusqu'à l'échéance.
- **Bermudéenne** : exercice à **certaines dates** fixées (par exemple chaque trimestre) ; fréquente sur les
  swaptions et les obligations callables.

Valeur : américaine $\ge$ bermudéenne $\ge$ européenne (plus de droits). Mais un **call américain sur une action sans
dividende** vaut exactement le call européen : l'exercer avant l'échéance n'est jamais optimal.
"""),
    _q("ent-p15", T, ["Structuration", "Trading"], OPTIONS, "Qu'est-ce qu'une option asiatique ?", r"""
Une option dont le payoff dépend de la **moyenne** des cours du sous-jacent sur une période, par exemple
$\max(\bar S - K, 0)$ (ou, variante, un strike égal à la moyenne).

- **Moins chère** qu'une vanille : la moyenne est moins volatile que le cours final.
- Moins sensible à une manipulation ou à un pic de prix le dernier jour.
- Très utilisée en **matières premières** (une compagnie aérienne achète du carburant tout le mois : c'est le prix
  moyen qui la concerne) et dans certains produits structurés.
"""),
    _q("ent-p16", T, ["Structuration", "Trading", "Quant"], OPTIONS,
       "Qu'est-ce qu'une option path-dependent ? Une option lookback ?", r"""
**Path-dependent** : la valeur à l'échéance dépend du **chemin** suivi par le sous-jacent, pas seulement de son prix
final. Exemples : barrières, asiatiques, lookbacks, cliquets, autocalls.

**Lookback** : le payoff dépend du **maximum ou du minimum** atteint pendant la vie de l'option.
- à **strike fixe** : $\max(S_{max} - K, 0)$ ;
- à **strike flottant** : $S_T - S_{min}$ (on achète « au plus bas »).

Toujours **plus chère** qu'une vanille, puisqu'elle paie au moins autant dans tous les scénarios.
"""),
    _q("ent-p17", T, ["Structuration", "Trading", "Quant"], OPTIONS, "Qu'est-ce qu'une option barrière ?", r"""
Une option qui **apparaît** (*knock-in*) ou **disparaît** (*knock-out*) si le sous-jacent touche un niveau $B$
pendant sa vie : up-and-in, up-and-out, down-and-in, down-and-out.

- Relation : **knock-in + knock-out = vanille** (même strike, barrière et maturité, sans rebate).
- Une barrière rend donc l'option **moins chère**.
- Près de la barrière, le delta et le gamma peuvent devenir très grands : difficile à couvrir.
- C'est la brique des produits structurés : le put **down-and-in** vendu par l'investisseur dans un autocall ou un
  reverse convertible à barrière.
"""),
    _q("ent-p18", T, ["Structuration", "Quant"], OPTIONS, "Qu'est-ce qu'une option digitale ?", r"""
Une option qui paie un **montant fixe** si une condition est remplie à l'échéance, sinon rien :
- *cash-or-nothing* : paie $Q$ si $S_T > K$ ; prix Black-Scholes $Q\, e^{-rT} N(d_2)$ ;
- *asset-or-nothing* : paie le sous-jacent si $S_T > K$.

En pratique, on la couvre avec un **call spread serré** autour du strike, ce qui la rend sensible au **skew**. Près
de l'échéance et du strike, son delta explose : risque important pour le vendeur. Les coupons conditionnels des
autocalls sont des digitales.
"""),
    _q("ent-p19", T, ["Trading", "Structuration", "Quant"], OPTIONS,
       "Présentez le modèle de Black-Scholes : formule, hypothèses et limites.", r"""
Publié en **1973** par Fischer Black et Myron Scholes, complété par Robert Merton.

$$
C = S_0 N(d_1) - K e^{-rT} N(d_2), \qquad P = K e^{-rT} N(-d_2) - S_0 N(-d_1)
$$
$$
d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt T}, \qquad d_2 = d_1 - \sigma\sqrt T
$$

**Cinq paramètres** : spot $S_0$, strike $K$, maturité $T$, taux sans risque $r$, volatilité $\sigma$ (le seul non
observable).

**Hypothèses** : mouvement brownien géométrique (rendements log-normaux), volatilité et taux constants, pas de
frais, trading continu, vente à découvert possible, absence d'arbitrage.

**Limites** : la volatilité n'est pas constante (smile, skew), les rendements ont des **queues épaisses** et des
sauts (krachs), il y a des coûts de transaction. Le modèle reste le **langage** du marché : on cote les options en
volatilité implicite.
"""),
    _q("ent-p20", T, ["Trading", "Quant"], OPTIONS, "Quel est le delta d'un call à la monnaie ?", r"""
**Environ 0,5**, et un peu **plus** de 0,5.

$\Delta = N(d_1)$ et, à la monnaie ($S = K$), $d_1 = \dfrac{(r + \sigma^2/2)\,T}{\sigma\sqrt T} > 0$, donc
$N(d_1) > 0{,}5$. Exemple : $\sigma = 20\,\%$, $T = 1$, $r = 0$ : $d_1 = 0{,}1$ et $\Delta \approx 0{,}54$.

Le delta d'un put à la monnaie vaut donc environ $-0{,}46$ (delta du put $=$ delta du call $- 1$).
Interprétation pratique : il faut environ une demi-action par call pour couvrir le risque de petit mouvement.
"""),
    _q("ent-p21", T, ["Quant", "Trading"], OPTIONS, "Quelles sont les trois grandes méthodes de pricing d'une option ?", r"""
1. **Formules fermées** : Black-Scholes et ses variantes (Black pour les taux, Garman-Kohlhagen pour le change).
   Instantanées, mais seulement pour des payoffs simples.
2. **Arbres et équations aux dérivées partielles** : arbre binomial ou trinomial, différences finies sur l'EDP de
   Black-Scholes. Bien adaptés aux options **américaines** (on compare à chaque nœud continuation et exercice).
3. **Monte-Carlo** : simuler des milliers de trajectoires sous la probabilité risque-neutre, faire la moyenne des
   payoffs actualisés. Idéal pour les options **dépendantes du chemin** et **multi-sous-jacents** ; erreur en
   $1/\sqrt N$.

Pour une option américaine dépendante du chemin, on combine : Monte-Carlo avec régression (méthode de
Longstaff-Schwartz).
"""),
    _q("ent-p22", T, ["Quant"], OPTIONS, "Qu'est-ce que le lemme d'Itô ?", r"""
C'est la « règle de dérivation » du calcul stochastique. Si $dS_t = \mu\,dt + \sigma\,dW_t$ et $f(t, S)$ est une
fonction régulière :

$$
df = \left(\frac{\partial f}{\partial t} + \mu \frac{\partial f}{\partial S} + \frac12 \sigma^2 \frac{\partial^2 f}{\partial S^2}\right) dt + \sigma \frac{\partial f}{\partial S}\, dW_t
$$

Le terme en $\tfrac12 \sigma^2 f''$ n'existe pas en calcul classique : il vient de $(dW_t)^2 = dt$.

**Exemple classique** : pour $dS = \mu S\,dt + \sigma S\,dW$, avec $f = \ln S$ :
$d\ln S = (\mu - \tfrac12\sigma^2)\,dt + \sigma\,dW$, d'où $S_T = S_0 \exp\big((\mu - \tfrac12\sigma^2)T + \sigma W_T\big)$.
C'est l'outil qui permet d'établir l'EDP de Black-Scholes.
"""),

    # ================================================================ Stratégies d'options
    _q("ent-p23", T, ["Trading", "Sales", "Structuration"], STRATEGIES, "Qu'est-ce qu'un straddle ? Quand l'acheter, quand le vendre ?", r"""
Un **straddle** = un call et un put de **même strike** et même échéance.

- **Achat** : on parie sur un **grand mouvement**, dans un sens ou dans l'autre (résultats, annonce). Perte maximale
  = somme des primes si le spot finit au strike. Long gamma, long vega, theta négatif : on gagne si la volatilité
  **réalisée** dépasse la volatilité implicite payée.
- **Vente** : on parie sur un marché **calme** ; on encaisse les primes et le passage du temps (theta), mais la perte
  est potentiellement illimitée.

Exemple : call et put 100 à $6$ chacun : points morts $88$ et $112$.
"""),
    _q("ent-p24", T, ["Trading", "Sales"], STRATEGIES, "Qu'est-ce qu'un strangle ?", r"""
Un **strangle** = un put de strike $K_1$ et un call de strike $K_2 > K_1$, en général tous deux **hors de la
monnaie**.

- **Achat** : comme le straddle, pari sur un grand mouvement, mais **moins cher** ; il faut un mouvement plus fort pour
  gagner. Plus les strikes sont écartés, moins on paie et plus il faut que le cours bouge.
- **Vente** : pari sur un cours qui reste **dans la fourchette** $[K_1, K_2]$ ; gain limité aux primes, perte
  potentiellement illimitée.

Exemple : put 90 ($2$) + call 110 ($2{,}5$) : coût $4{,}5$, points morts $85{,}5$ et $114{,}5$.
"""),
    _q("ent-p25", T, ["Trading", "Sales", "Structuration"], STRATEGIES, "Qu'est-ce qu'un risk reversal ?", r"""
Deux sens, à bien distinguer :

1. **En volatilité** (mesure de marché) : écart de volatilité implicite entre un call et un put **de même delta**,
   par exemple 25-delta : $RR = \sigma_{call\,25\Delta} - \sigma_{put\,25\Delta}$. Il mesure le **skew** : négatif sur
   les indices actions (les puts sont plus chers).
2. **En stratégie** : achat d'un call hors de la monnaie financé par la vente d'un put hors de la monnaie. Position
   haussière, peu ou pas de prime, mais risque de baisse.

⚠️ Le document source écrivait « vol call + vol put » : c'est une **différence**, pas une somme.
"""),
    _q("ent-p26", T, ["Trading", "Structuration"], STRATEGIES, "Comment répliquer un future (ou un forward) avec des options ?", r"""
Par la **parité call-put** : $C - P = S_0 - K e^{-rT}$.

- **Long call + short put** de même strike $K$ et même échéance $T$ : à maturité, on gagne $S_T - K$ dans tous les
  cas, comme un **acheteur de forward** au prix $K$.
- **Short call + long put** : position de **vendeur** de forward.

C'est le **synthétique** (*long / short synthetic*). Si $K$ est égal au prix forward, le coût net est nul. Les
traders s'en servent pour arbitrer options et futures (conversions, reversals).
"""),
    _q("ent-p27", T, ["Trading", "Sales"], STRATEGIES, "Qu'est-ce qu'un call spread ? Un put spread ?", r"""
**Call spread (bull spread)** : achat d'un call $K_1$ et vente d'un call $K_2 > K_1$. Vue **modérément haussière**.
Coût réduit par rapport au call seul ; gain plafonné à $K_2 - K_1 - \text{coût}$.
Exemple : call 100 à $6$, call 110 à $2{,}5$ : coût $3{,}5$, gain max $6{,}5$, point mort $103{,}5$.

**Put spread (bear spread)** : achat d'un put $K_2$ et vente d'un put $K_1 < K_2$. Vue **modérément baissière**.
Exemple : put 100 à $6$, put 90 à $2$ : coût $4$, gain max $6$, point mort $96$.

Dans les deux cas : on obtient la même performance que l'option seule jusqu'au second strike, pour un investissement
bien moindre.
"""),
    _q("ent-p28", T, ["Trading"], STRATEGIES, "Qu'est-ce qu'un calendar spread ?", r"""
Achat et vente d'options de **même type et même strike**, mais d'**échéances différentes**.

**Long calendar** : vente de l'option courte, achat de l'option longue.
- On gagne si le spot reste **près du strike** à l'échéance courte (l'option courte perd vite sa valeur temps) ;
- **long vega** (on profite d'une hausse de la vol longue) et **short gamma** (on perd sur un grand mouvement).

C'est aussi un trade de **structure par terme** de la volatilité : acheter la vol longue et vendre la vol courte quand
la courbe est inversée, en pariant sur un retour à la normale.
"""),
    _q("ent-p29", T, ["Trading"], STRATEGIES, "Qu'est-ce qu'un iron condor ? Un iron butterfly ?", r"""
**Iron condor** : quatre options, même échéance, strikes $K_1 < K_2 < K_3 < K_4$ :
achat put $K_1$, vente put $K_2$, vente call $K_3$, achat call $K_4$. C'est un **short strangle** protégé par un long
strangle plus large (ou un bull put spread + un bear call spread). Gain maximal = crédit encaissé, en **plateau** entre
$K_2$ et $K_3$ ; perte limitée.

**Iron butterfly** : même idée, mais le put et le call vendus ont le **même strike** (à la monnaie) : c'est un **short
straddle** protégé. Le gain maximal est un **pic** au strike central, plus élevé mais atteint sur une zone plus étroite.

Les deux sont des paris sur un **marché calme** : short vega, short gamma, theta positif, risque limité.
"""),

    # ================================================================ Volatilité et grecques
    _q("ent-p30", T, TOUS, GRECQUES, "Volatilité historique et volatilité implicite : quelle différence ?", r"""
- **Volatilité historique (réalisée)** : écart-type annualisé des rendements **passés** ($\sigma_{jour}\sqrt{252}$).
  Elle mesure ce qui s'est passé.
- **Volatilité implicite** : la volatilité qui, mise dans Black-Scholes, **redonne le prix de marché** d'une option.
  Elle reflète l'anticipation du marché **et** l'offre et la demande d'options (prime de risque).

En général, la vol implicite est un peu **supérieure** à la vol réalisée ensuite (les vendeurs d'options demandent une
prime). Elle a tendance à **revenir vers sa moyenne** et monte fortement quand les marchés actions baissent.
Un trader long gamma gagne si la réalisée dépasse l'implicite payée.
"""),
    _q("ent-p31", T, ["Trading", "Structuration", "Quant"], GRECQUES, "Qu'est-ce que le smile et le skew de volatilité ?", r"""
Si Black-Scholes était exact, toutes les options d'un même sous-jacent et d'une même échéance auraient la même
volatilité implicite. En pratique, elle **dépend du strike** :

- **Smile** : les options hors de la monnaie des **deux côtés** ont une vol plus élevée que l'ATM ; la courbe a la
  forme d'un sourire. Typique du **change**.
- **Skew** : courbe **asymétrique**. Sur les **indices actions**, la vol est plus élevée pour les **strikes bas** :
  forte demande de puts de protection et krachs plus fréquents que ne le prévoit la loi normale (queues épaisses).
  On parle de skew négatif.

Avec la maturité, on obtient la **surface de volatilité**.
"""),
    _q("ent-p32", T, TOUS, GRECQUES, "Que sont les grecques ?", r"""
Les sensibilités du prix d'une option (ou d'un portefeuille) à ses paramètres :

| Grecque | Sensibilité à | Long call | Long put |
|---|---|---|---|
| **Delta** $\partial V/\partial S$ | spot (vitesse) | $0$ à $1$ | $-1$ à $0$ |
| **Gamma** $\partial^2 V/\partial S^2$ | variation du delta (accélération) | $+$ | $+$ |
| **Vega** $\partial V/\partial \sigma$ | volatilité | $+$ | $+$ |
| **Theta** $\partial V/\partial t$ | temps qui passe | $-$ (en général) | $-$ (en général) |
| **Rho** $\partial V/\partial r$ | taux | $+$ | $-$ |

Un acheteur d'options est **long gamma et long vega**, et paie du **theta** ; un vendeur, l'inverse. Le gamma est
maximal à la monnaie près de l'échéance ; le vega à la monnaie et pour les longues maturités. Les grecques d'un
portefeuille sont la **somme** de celles des options.
"""),
    _q("ent-p33", T, ["Trading", "Quant"], GRECQUES, "Comment couvrir un portefeuille d'options ? Dans quel ordre ?", r"""
**L'ordre : vega et gamma d'abord avec des options, delta ensuite avec le sous-jacent.**

1. **Vega et gamma** : seules des **options** en ont. On achète ou vend des options (souvent de maturités
   différentes, car le vega augmente avec la maturité et le gamma diminue) pour neutraliser les deux.
2. **Delta** : en dernier, avec le **sous-jacent** ou des futures (qui n'ont ni gamma ni vega). Si on le faisait en
   premier, les options ajoutées ensuite modifieraient le delta.
3. **Theta** : on ne le couvre pas séparément. Il est lié au gamma : $\Theta + \tfrac12\sigma^2S^2\Gamma \approx rV$
   pour une position delta-neutre. Un portefeuille gamma-neutre a donc un theta faible.

⚠️ Le document source proposait de « se vega-hedger en vendant des actions » : c'est impossible, une action n'a pas de
vega.
"""),
    _q("ent-p34", T, ["Trading", "Quant"], GRECQUES, "Pourquoi une couverture en delta seule ne suffit-elle pas ? Pourquoi viser un gamma neutre ?", r"""
Le delta change quand le spot bouge (c'est le gamma). Un vendeur d'options est **short gamma** : pour rester
delta-neutre, il doit **acheter quand le marché monte et vendre quand il baisse**, toujours en retard sur les grands
mouvements. Sur un saut (krach, annonce), la couverture n'a pas le temps de s'ajuster : la perte vaut environ
$\tfrac12 \Gamma (\Delta S)^2$.

Avec un **gamma proche de zéro**, le delta reste stable : la couverture tient même sur des mouvements plus grands et
doit être rééquilibrée moins souvent (moins de frais). D'où l'intérêt de neutraliser aussi le gamma, avec des options.
"""),

    # ================================================================ Taux et obligations
    _q("ent-p35", T, TOUS, TAUX, "Qu'est-ce qu'une obligation ?", r"""
Un **titre de dette** émis par un État, une entreprise ou une collectivité pour emprunter sur les marchés.
L'investisseur prête un **nominal** et reçoit des **coupons** (fixes ou variables) puis le remboursement à
l'**échéance**.

- Prix et taux évoluent **en sens inverse** : si les taux montent, le prix d'une obligation à taux fixe baisse.
- Risques : **taux** (mesuré par la duration), **crédit** (défaut de l'émetteur, mesuré par le spread), liquidité,
  inflation.
- Coupon = rendement ⇒ l'obligation cote au pair.
"""),
    _q("ent-p36", T, ["Sales", "Trading", "Asset management"], TAUX, "Qu'est-ce qu'une obligation convertible ?", r"""
Une obligation que le porteur peut **convertir en actions** de l'émetteur, pendant certaines périodes, selon une
**parité** fixée à l'avance.

$$
\text{convertible} \approx \text{obligation classique} + \text{call sur l'action de l'émetteur}
$$

- Pour l'émetteur : un coupon **plus faible** qu'une obligation classique (l'investisseur paie l'option).
- Pour l'investisseur : un **plancher obligataire** (si l'action chute, il reste une obligation) et une participation
  à la hausse de l'action.
- Sensibilités : taux, spread de crédit, cours de l'action, volatilité. L'**arbitrage de convertibles** (hedge funds)
  achète la convertible et vend l'action à découvert pour isoler la volatilité bon marché.
"""),
    _q("ent-p37", T, TOUS, TAUX, "Qu'est-ce qu'un swap de taux ? À quoi sert-il ?", r"""
Un contrat de gré à gré où deux parties échangent, sur un même **nominal** (non échangé), des intérêts à **taux fixe**
contre des intérêts à **taux variable** (€STR, Euribor, SOFR), dans la même devise.

- **Payeur** (du fixe) : paie le taux de swap, reçoit le variable ; gagne si les taux **montent**.
- **Receveur** : l'inverse ; gagne si les taux **baissent** (position proche d'une obligation à taux fixe).

**Usages** : une entreprise endettée à taux fixe qui anticipe une **baisse des taux** entre en swap **receveur** du fixe :
sa dette devient synthétiquement variable. À l'inverse, une dette variable devient fixe avec un swap payeur. Le swap
sert aussi à piloter la duration d'un portefeuille ou à spéculer.
"""),
    _q("ent-p38", T, ["Trading", "Sales", "Structuration"], TAUX, "Qu'est-ce qu'un cross-currency swap ? En quoi diffère-t-il d'un FX swap ?", r"""
**Cross-currency swap** : échange d'**intérêts et de nominaux** dans deux devises : échange des nominaux au début, des
intérêts pendant la vie du swap, et des nominaux à nouveau à la fin (au même taux de change). C'est un dérivé de
**taux et de change**, sur plusieurs années. Usage : une entreprise européenne qui émet en dollars le transforme en
dette synthétique en euros.

**FX swap** : achat au comptant et revente à terme simultanés d'une devise, **sans échange d'intérêts** périodiques ;
le différentiel de taux est intégré dans le prix à terme (points de terme). C'est un instrument de **trésorerie**, en
général de court terme.
"""),
    _q("ent-p39", T, ["Trading", "Sales"], TAUX, "Qu'est-ce qu'un OIS (overnight indexed swap) ?", r"""
Un swap de taux dont la jambe variable est le **taux au jour le jour composé** sur la période : **€STR** en euro
(qui a remplacé l'EONIA, supprimé en janvier 2022), **SOFR** en dollar, **SONIA** en livre.

- Durées souvent courtes (quelques mois à quelques années), mais il en existe de longs.
- Le taux OIS reflète les **anticipations de taux directeurs** : c'est l'outil pour lire ce que le marché attend de
  la banque centrale.
- C'est la courbe d'**actualisation sans risque** des dérivés collatéralisés.
"""),
    _q("ent-p40", T, ["Trading", "Structuration"], TAUX, "Qu'est-ce qu'une swaption ?", r"""
Une **option sur un swap** : le droit, contre une prime, d'entrer à une date future dans un swap de caractéristiques
fixées (taux fixe $K$, maturité).

- **Swaption payeuse** : droit de **payer** le fixe $K$ ; gagne si les taux **montent** (équivalent d'un put sur une
  obligation).
- **Swaption receveuse** : droit de **recevoir** le fixe ; gagne si les taux **baissent**.

Notation « 1y10y » : option d'un an sur un swap de dix ans. Usages : couverture d'une dette future, assureurs et
fonds de pension (protection contre la baisse des taux), obligations callables. On les price avec le modèle de Black
ou de Bachelier (volatilité normale).
"""),
    _q("ent-p41", T, ["Trading", "Structuration", "Sales"], TAUX, "Que sont un cap, un floor, un caplet, un floorlet et un collar de taux ?", r"""
- **Caplet** : option qui paie $\max(L - K, 0) \times$ nominal $\times$ durée sur une période ($L$ = taux variable) :
  un **call sur taux**.
- **Cap** : série de caplets ; il **plafonne** le taux payé par un emprunteur à taux variable.
- **Floorlet** : $\max(K - L, 0)$, un **put sur taux** ; **floor** : série de floorlets, il garantit un **taux minimum**
  à un prêteur.
- **Collar** : achat d'un cap et vente d'un floor (pour un emprunteur) : le taux payé reste dans une **fourchette**,
  et la prime du floor finance celle du cap.

Parité : cap − floor (même strike) = swap payeur au taux $K$.
"""),
    _q("ent-p42", T, TOUS, TAUX, "Qu'est-ce que le LIBOR ? L'Euribor ? Par quoi le LIBOR a-t-il été remplacé ?", r"""
- **LIBOR** (*London Interbank Offered Rate*) : taux auquel de grandes banques déclaraient pouvoir emprunter sans
  garantie sur le marché interbancaire de Londres, dans plusieurs devises. Après le **scandale de manipulation**
  (2012), il a été arrêté : la dernière publication en dollar date de **juin 2023**.
- Remplaçants : des **taux au jour le jour fondés sur des transactions** : **SOFR** (dollar), **SONIA** (livre),
  **€STR** (euro), **SARON** (franc suisse), **TONA** (yen).
- **Euribor** (*Euro Interbank Offered Rate*) : taux interbancaire de la zone euro (1, 3, 6, 12 mois), **toujours
  publié** après une réforme de sa méthode ; il sert de référence à beaucoup de crédits immobiliers et de swaps.
"""),
    _q("ent-p43", T, ["Trading", "Asset management", "Sales"], TAUX, "Comment fonctionne une obligation indexée sur l'inflation ?", r"""
Son **nominal est indexé** sur un indice de prix (IPC américain pour les **TIPS**, inflation française ou de la zone
euro pour les **OATi / OAT€i**, RPI pour les *linkers* britanniques). Le coupon, fixe en %, s'applique au nominal
réévalué : coupons et remboursement suivent l'inflation.

**Exemple** : TIPS de $1\,000$ dollars à 20 ans, coupon $2{,}5\,\%$ ($1{,}25\,\%$ par semestre), inflation $4\,\%$ par an.
Le nominal atteint $1\,000 \times 1{,}02^{40} \approx 2\,208$ dollars à l'échéance. Premier coupon : $1{,}25\,\% \times 1\,020
= 12{,}75$ dollars ; dernier : $1{,}25\,\% \times 2\,208 \approx 27{,}60$ dollars.

**Plancher de déflation** : la plupart des émetteurs (États-Unis, France, Allemagne…) remboursent **au moins le
nominal initial** à l'échéance, même après une période de déflation.

Son rendement est un **rendement réel** ; son prix baisse quand les **taux réels** montent.
"""),
    _q("ent-p44", T, ["Asset management", "Sales"], TAUX, "Quel est l'impact de l'inflation sur un portefeuille ?", r"""
L'inflation **érode le pouvoir d'achat** : ce qui compte est le **rendement réel** $\approx$ rendement nominal −
inflation (équation de Fisher).

- Un portefeuille qui rapporte $4\,\%$ avec une inflation de $2{,}5\,\%$ n'enrichit que de $1{,}5\,\%$ par an.
- Avec $2{,}5\,\%$ d'inflation, un panier de 100 coûte $100 \times 1{,}025^{10} \approx 128$ dix ans plus tard.
- Un placement monétaire ou un livret qui rapporte moins que l'inflation **appauvrit**.

**Effets par classe d'actifs** : obligations à taux fixe pénalisées (taux en hausse) ; actions mitigées (hausse des
coûts, taux plus hauts) ; protection par les obligations indexées, l'immobilier, les matières premières. Quand
l'inflation domine, actions et obligations peuvent baisser **ensemble** (2022).
"""),
    _q("ent-p45", T, ["Trading", "Asset management", "Sales"], TAUX,
       "Comment choisir entre une obligation indexée et une obligation nominale ? Quels sont les risques des obligations indexées ?", r"""
On compare avec le **point mort d'inflation** (breakeven) :

$$
\text{breakeven} \approx y_{nominal} - y_{réel}
$$

Exemple : gilt britannique 10 ans à $2{,}5\,\%$, indexé 10 ans à $0{,}25\,\%$ : breakeven $= 2{,}25\,\%$. Si vous pensez
que l'inflation moyenne dépassera $2{,}25\,\%$ sur 10 ans, l'**indexée** est plus intéressante ; sinon la **nominale**.

**Risques** des indexées : hausse des **taux réels** (le prix baisse, même si l'inflation est élevée), déflation
(atténuée par le plancher), liquidité plus faible que les nominales, décalage d'indexation (l'indice est connu avec
quelques mois de retard). Détenue jusqu'à l'échéance, l'obligation rembourse le nominal indexé.
"""),

    # ================================================================ Produits structurés
    _q("ent-p46", T, ["Structuration", "Sales"], STRUCTURES, "Qu'est-ce qu'un produit structuré ?", r"""
Un placement dont le rendement dépend d'un **sous-jacent** (indice, action, taux…) selon une **formule définie à
l'avance** (échéance, dates d'observation, coupons, niveau de protection).

$$
\text{produit structuré} = \text{zéro-coupon (partie taux)} + \text{options} + \text{marge}
$$

Juridiquement, c'est en général une **dette de la banque émettrice** (EMTN, certificat) : l'investisseur porte donc un
**risque de crédit** sur l'émetteur, même quand le capital est « garanti ».

Les leviers pour rendre un produit attractif : un budget plus grand (taux élevés, maturité longue, moins de
protection) ou des options moins chères (plafond, barrière, worst-of, vente d'option par l'investisseur).
"""),
    _q("ent-p47", T, ["Structuration", "Sales"], STRUCTURES, "Quelles sont les grandes familles de produits structurés ?", r"""
| Famille | Principe | Exemples |
|---|---|---|
| **Protection du capital** | Capital remboursé à l'échéance (hors défaut de l'émetteur), avec une part de la hausse | Capital garanti, Shark |
| **Optimisation de rendement** | Coupon ou décote élevés, gain plafonné, capital à risque | Reverse convertible, discount, autocalls |
| **Participation** | Suivre le sous-jacent, parfois avec un mécanisme en plus | Tracker, bonus, Twin Win, outperformance |
| **Levier** | Participation supérieure à 1, capital très exposé | Warrants, turbos, mini-futures |

Plus on descend dans le tableau, plus le **risque** (et le potentiel) augmente. Le choix dépend du besoin du client :
protection, revenu, exposition ou spéculation.
"""),
    _q("ent-p48", T, ["Structuration", "Sales"], STRUCTURES, "Expliquez le fonctionnement d'un barrier reverse convertible.", r"""
$$
\text{BRC} = \text{zéro-coupon} + \text{coupons garantis} - \text{put down-and-in}
$$

L'investisseur reçoit un **coupon élevé quoi qu'il arrive**, financé par la vente d'un put qui ne s'active que si le
sous-jacent touche la **barrière** (par exemple $70\,\%$).

À l'échéance :
1. **Barrière jamais touchée** : capital rendu à $100\,\%$ + coupons.
2. **Barrière touchée, mais sous-jacent remonté au-dessus du strike** (souvent $100\,\%$) : capital à $100\,\%$ + coupons.
3. **Barrière touchée et sous-jacent sous le strike** : remboursement réduit de toute la baisse (ou livraison
   d'actions) + coupons. Exemple : action à $65\,\%$, coupon $6\,\%$ : $65 + 6 = 71$.

Profil : gain plafonné au coupon, perte potentiellement importante : l'investisseur est **vendeur de volatilité**.
"""),
    _q("ent-p49", T, ["Structuration", "Sales"], STRUCTURES, "Barrière européenne ou américaine : quelle différence ? Laquelle est la plus risquée ?", r"""
- **Barrière européenne** (observation *in fine*) : on ne regarde le sous-jacent qu'**à l'échéance**.
- **Barrière américaine** (observation **continue**) : la barrière est activée si elle est touchée **à n'importe quel
  moment**, même en séance.
- Variante : observation **quotidienne à la clôture** (discrète).

Pour l'**investisseur** qui a **vendu** le put à barrière (reverse convertible, autocall), la **barrière américaine est
la plus risquée** : bien plus de chances d'être touchée. En contrepartie, le coupon est plus élevé. La barrière
européenne est plus protectrice, donc le coupon plus faible.
"""),
    _q("ent-p50", T, ["Structuration", "Sales"], STRUCTURES, "Qu'est-ce qu'une term sheet ?", r"""
Un **document court** qui résume les caractéristiques d'un produit ou d'une transaction : émetteur et notation,
sous-jacent, devise, nominal, dates (émission, observations, échéance), barrières et seuils, coupons, formule de
remboursement, frais, code ISIN, marché secondaire.

Elle est **indicative** avant l'émission (*indicative term sheet*) puis définitive. Pour un produit vendu en Europe à
des particuliers, elle est complétée par un **DIC** (document d'informations clés, PRIIPs). Réflexe d'entretien :
toujours lire la term sheet avant d'expliquer un produit, car les formules varient selon les émetteurs.
"""),
    _q("ent-p51", T, TOUS, STRUCTURES, "Qu'est-ce qu'un code ISIN ?", r"""
L'**ISIN** (*International Securities Identification Number*, norme ISO 6166) identifie de façon **unique** un titre
financier (action, obligation, produit structuré, fonds) dans le monde.

- **12 caractères** : 2 lettres pour le **pays** de l'émetteur ou du dépositaire (FR, US, DE, XS pour les euro-obligations
  internationales…), 9 caractères pour l'identifiant national, 1 **chiffre de contrôle**.
- Exemple de structure : `FR` + 9 caractères + 1 chiffre.

Une même entreprise peut avoir plusieurs ISIN (actions, différentes obligations). Le **ticker** (code de cotation),
lui, dépend de la bourse.
"""),
    _q("ent-p52", T, ["Structuration", "Quant", "Trading"], STRUCTURES, "Qu'est-ce qu'une option quanto ? En quoi diffère-t-elle d'une option composite ?", r"""
**Quanto** : option sur un sous-jacent **étranger**, payée dans la devise de l'investisseur à un **taux de change fixé
d'avance** (souvent 1 pour 1). Exemple : call sur Apple quanto euro ; si Apple monte de $10$ dollars, l'investisseur reçoit
$10$ €. Il est exposé à l'action, **pas au change**.

Le prix dépend de la **corrélation** entre l'action et la devise : la banque ajuste le portage (« ajustement quanto »,
$-\rho\,\sigma_S\,\sigma_{FX}$ sur le rendement du sous-jacent).

**Composite** : le strike et le payoff sont convertis au **taux de change courant** : l'investisseur reste exposé au
change ; la volatilité pertinente est celle de l'action **exprimée en euros**.
"""),
    _q("ent-p53", T, ["Structuration", "Sales", "Trading"], STRUCTURES, "Quelle différence entre une cotation clean et une cotation dirty ?", r"""
- **Dirty** (*plein coupon*) : le prix **inclut** les intérêts courus depuis le dernier coupon. C'est le montant
  réellement payé.
- **Clean** (*pied de coupon*) : le prix **exclut** les intérêts courus, qui sont calculés et payés à part.

$$
\text{dirty} = \text{clean} + \text{coupon couru}
$$

Les obligations se cotent en clean pour que le prix ne saute pas mécaniquement à chaque détachement de coupon. Les
produits structurés peuvent être cotés de l'une ou l'autre façon : il faut vérifier la convention dans la
documentation avant de comparer des prix.
"""),
    _q("ent-p54", T, ["Structuration", "Sales"], STRUCTURES,
       "Décomposez un autocall Phoenix. Comment évoluent son prix et son coupon si l'on modifie ses paramètres ?", r"""
$$
\text{Phoenix} = \text{zéro-coupon} + \text{digitales (coupons conditionnels)} - \text{put down-and-in} \ (\text{+ rappel anticipé})
$$

À chaque date : sous-jacent au-dessus de la **barrière de coupon** (niveau A) → coupon ; au-dessus du **seuil de
rappel** (B) → remboursement anticipé ; à l'échéance, sous la **barrière de protection** (C) → perte en capital.

**Effet des paramètres sur le coupon :**
- **Barrière de coupon à 0 %** : coupon garanti, donc plus cher à financer → **coupon plus faible**.
- **Seuil de rappel très haut** (jamais rappelé) : le produit vit jusqu'à l'échéance ; plus de coupons potentiels mais
  plus longue exposition au put. Effet net **incertain**, il dépend des autres paramètres.
- **Effet mémoire** : coupons manqués rattrapés → coût plus élevé → coupon un peu plus faible.
- **Worst-of** sur plusieurs actions au lieu d'une : risque plus élevé (corrélation, plus de chances qu'une chute) →
  **coupon plus élevé**.
- Barrière de protection plus haute, volatilité plus forte, taux plus élevés → coupon plus élevé.
"""),
    _q("ent-p55", T, ["Structuration", "Sales"], STRUCTURES, "Qu'est-ce qu'un Athena ?", r"""
Un **autocall** dont le coupon n'est versé **qu'au moment du remboursement** (anticipé ou final), en **cumulant** les
coupons de toutes les périodes écoulées.

- À chaque date d'observation, si le sous-jacent est au-dessus du **seuil de rappel** (souvent $100\,\%$) : remboursement
  de $100\,\%$ + $n \times$ coupon, et le produit s'arrête.
- À l'échéance, sans rappel : capital rendu si le sous-jacent est au-dessus de la **barrière de protection**
  (par exemple $60\,\%$), sinon perte de toute la baisse.

Exemple : coupon $8\,\%$, rappel en année 3 : $100 + 3 \times 8 = 124$. Différence avec le **Phoenix** : le Phoenix verse
un coupon conditionnel à chaque date, même sans rappel, d'où un coupon annuel plus faible.
"""),

    # ================================================================ Marchés, macro et actualité
    _q("ent-p56", T, TOUS, MARCHES, "Citez plusieurs indices boursiers.", r"""
| Indice | Ce qu'il contient |
|---|---|
| **CAC 40** | 40 grandes valeurs de la Bourse de Paris |
| **SBF 120** | CAC 40 + les 80 valeurs suivantes |
| **Euro Stoxx 50** | 50 grandes valeurs de la zone euro |
| **DAX** | **40** valeurs allemandes (30 jusqu'en 2021) |
| **FTSE 100** | 100 plus grandes capitalisations de Londres |
| **AEX** | Principales valeurs d'Amsterdam |
| **S&P 500** | 500 grandes entreprises américaines (NYSE et Nasdaq) |
| **Dow Jones** | 30 grandes valeurs américaines, pondéré par les prix (plus seulement industrielles) |
| **Nasdaq-100 / Nasdaq Composite** | 100 plus grandes valeurs non financières du Nasdaq / toutes les valeurs du Nasdaq, très technologiques |
| **Nikkei 225** | 225 valeurs japonaises, pondéré par les prix |

Bonus : le **VIX** (volatilité implicite du S&P 500). Voir aussi l'onglet 🌍 Culture générale.
"""),
    _q("ent-p57", T, TOUS, MARCHES,
       "Quels chiffres de marché faut-il connaître avant un entretien (Euribor, Brent, EUR/USD, CAC 40, taux 10 ans, taux directeurs) ?", r"""
On attend que vous connaissiez **les niveaux du jour** (à vérifier le matin même) et surtout **leur tendance et ce qui
les fait bouger**. La liste type :

| Donnée | Ce qu'il faut savoir dire |
|---|---|
| **Euribor 3 mois** (le LIBOR n'existe plus) | Niveau, lien avec le taux de dépôt de la BCE |
| **Brent** (référence européenne) et **WTI** (américaine) | Prix du baril, écart entre les deux, décisions de l'OPEP+ |
| **EUR/USD** | Niveau, tendance, effet du différentiel de taux BCE/Fed |
| **CAC 40**, **S&P 500** | Niveau, variation depuis le début de l'année |
| **OAT 10 ans**, **Bund 10 ans**, **spread OAT-Bund** | Niveau et ce que dit l'écart sur le risque France |
| **Taux directeurs** BCE (taux de dépôt) et Fed (fourchette des Fed funds) | Niveau, dernière décision, prochaine réunion |
| **Dirigeants** | Fed : Kevin Warsh (depuis mai 2026) ; BCE : Christine Lagarde (départ annoncé pour février 2027) |

Sources rapides : sites de la BCE et de la Fed, pages marchés des journaux financiers. Les dirigeants sont dans
l'onglet 🌍 Culture générale.
"""),
    _q("ent-p58", T, TOUS, MARCHES, "Quelle est l'influence d'une baisse des taux directeurs sur le marché actions ?", r"""
En général, **positive**, par trois canaux :

1. **Valorisation** : les flux futurs sont actualisés à un taux plus bas → valeur actuelle plus élevée, surtout pour les
   **valeurs de croissance** (flux lointains) et l'immobilier.
2. **Arbitrage entre placements** : les placements monétaires et obligataires rapportent moins → les investisseurs se
   reportent vers les actions (demande plus forte).
3. **Économie** : crédit moins cher → consommation et investissement soutenus → bénéfices attendus en hausse.

**Nuances** : tout dépend de ce qui était **anticipé** (une baisse attendue est déjà dans les prix) et de la **raison**
de la baisse : si la banque centrale baisse en urgence parce qu'une récession arrive, les actions peuvent baisser.
Les **banques** souffrent souvent de taux bas (marge d'intérêt comprimée).
"""),
    _q("ent-p59", C, TOUS, MARCHES, "Que pensez-vous de l'économie actuelle et de son évolution à court terme ?", r"""
Question d'**opinion argumentée** : on évalue votre suivi de l'actualité et votre raisonnement, pas une « bonne »
réponse.

**Structure en 2 minutes :**
1. **Croissance** : où en sont les grandes zones (États-Unis, zone euro, Chine) ? Derniers PIB, PMI.
2. **Inflation et banques centrales** : niveau d'inflation, cycle de taux en cours, prochaines décisions attendues.
3. **Marchés** : ce que reflètent les actions, les taux longs, le dollar, le pétrole.
4. **Risques** : 2 risques concrets (géopolitique, dette publique, crédit, énergie…).
5. **Votre vue** : un scénario central, et ce qui vous ferait changer d'avis.

Préparez des **chiffres récents** et une vue nuancée ; évitez les opinions politiques.
"""),
    _q("ent-p60", C, ["Trading", "Sales", "Asset management"], MARCHES, "Que pensez-vous de l'OPEP ?", r"""
**Les faits à connaître :**
- L'**OPEP** (Organisation des pays exportateurs de pétrole, créée en 1960) regroupe une douzaine de pays dont
  l'Arabie saoudite, l'Irak, les Émirats, le Koweït. L'**OPEP+** y ajoute des alliés, dont la **Russie**, depuis 2016.
- Elle fixe des **quotas de production** pour influencer les prix ; l'Arabie saoudite joue le rôle de producteur
  d'ajustement.

**Ce qu'il faut savoir analyser :**
- Les annonces de **coupes** font monter le Brent et mettent la courbe en **backwardation** ;
- l'efficacité dépend de la **discipline** des membres (quotas pas toujours respectés), de la production hors OPEP
  (pétrole de schiste américain, Brésil, Guyana) et de la **demande** (Chine, transition énergétique) ;
- effets de second tour : inflation, devises pétrolières (CAD, NOK), compagnies aériennes, pays importateurs.

Concluez par une vue argumentée : par exemple, un pouvoir de marché réel à court terme, mais limité à long terme par
l'offre concurrente et la transition énergétique.
"""),
    _q("ent-p61", T, TOUS, MARCHES, "Quelles crises financières connaissez-vous ? Quelles en étaient les causes ?", r"""
| Crise | Cause principale |
|---|---|
| **1929** | Bulle spéculative à crédit, puis paniques bancaires et Grande Dépression |
| **Krach de 1987** | Chute de 22,6 % du Dow Jones en un jour ; assurance de portefeuille vendeuse dans la baisse |
| **Crise asiatique (1997)** | Changes fixes, dettes en dollars, sorties de capitaux |
| **Russie et LTCM (1998)** | Défaut russe ; fonds très endetté pris dans la fuite vers la qualité |
| **Bulle internet (2000-2002)** | Valorisations déconnectées des bénéfices |
| **Crise financière (2007-2009)** | Crédits immobiliers *subprime* titrisés, levier, faillite de Lehman Brothers |
| **Dettes souveraines de la zone euro (2010-2012)** | Grèce, Irlande, Portugal… ; fin avec le « whatever it takes » de la BCE |
| **Covid (2020)** | Choc sanitaire, arrêt de l'économie, interventions massives |
| **Gilts britanniques (2022)** | Hausse brutale des taux, fonds LDI à levier, appels de marge |
| **SVB et Credit Suisse (2023)** | Risque de taux et fuite des dépôts ; perte de confiance |

Choisissez **deux crises** à raconter en détail : causes, mécanisme de propagation, réponse des autorités, leçon pour
le risque (levier, liquidité, corrélations qui montent).
"""),
    _q("ent-p62", C, TOUS, MARCHES, "Vous avez 1 million d'euros. Qu'en faites-vous ?", r"""
Il n'y a pas de bonne réponse unique : on teste votre **méthode** et votre cohérence.

1. **Poser les questions** : horizon de placement ? besoin de revenus ? tolérance aux pertes ? situation fiscale ?
2. **Sécuriser** : une réserve de liquidités pour les imprévus.
3. **Allouer** selon le profil, par exemple pour un horizon long :
   actions mondiales diversifiées (ETF peu chers), obligations (État et entreprises de qualité), un peu d'actifs réels
   (immobilier, or), éventuellement une petite poche plus risquée sur une **conviction** argumentée.
4. **Justifier** par le contexte de marché : niveau des taux (les obligations rapportent-elles assez ?), valorisation
   des actions, devise.
5. **Gérer** : diversification, frais bas, rééquilibrage périodique.

Évitez « tout sur une action » sans gestion du risque ; montrez que vous pensez rendement **et** risque.
"""),
    _q("ent-p63", T, TOUS, MARCHES, "Qu'est-ce qu'une cotation au certain ? À l'incertain ?", r"""
Deux façons d'exprimer un taux de change, vues d'un pays donné :

- **Au certain** : on fixe **une unité de devise nationale** et on donne sa valeur en devise étrangère. Pour un
  Européen, EUR/USD $= 1{,}10$ : **1 euro = 1,10 dollar**. C'est la convention de la zone euro.
- **À l'incertain** : on fixe **une unité de devise étrangère** et on donne sa valeur en devise nationale :
  **1 dollar = 0,909 euro** $(= 1 / 1{,}10)$.

Sur le marché, la devise de **base** est la première de la paire (EUR dans EUR/USD) ; la cotation donne le nombre
d'unités de la devise de cotation pour une unité de base. Si EUR/USD monte, l'euro s'apprécie.
"""),

    # ================================================================ Risque et réglementation
    _q("ent-p64", T, TOUS, RISQUE, "Dans les accords de Bâle III, combien de fonds propres une banque doit-elle détenir ?", r"""
En pourcentage des **actifs pondérés par les risques** (RWA) :

| Exigence | Minimum |
|---|---|
| **CET1** (fonds propres durs : actions, réserves) | 4,5 % |
| **Tier 1** (CET1 + instruments hybrides) | 6 % |
| **Total** (Tier 1 + Tier 2) | 8 % (l'ancien « ratio McDonough » de Bâle II) |
| Coussin de **conservation** (en CET1) | + 2,5 %, soit **7 % de CET1** |
| Coussins **contracyclique** et **systémique** | 0 à 2,5 % et 1 à 3,5 % |

S'y ajoutent un **ratio de levier** (Tier 1 / exposition totale $\ge 3\,\%$), les ratios de liquidité **LCR** et **NSFR**,
et une exigence propre à chaque banque fixée par le superviseur (pilier 2).

⚠️ Le Tier 2 n'est pas « le Tier 1 + … » : c'est une catégorie **distincte** (dette subordonnée, certaines provisions)
qui s'ajoute au Tier 1 pour former le total.
"""),
    _q("ent-p65", T, ["Trading", "Sales", "Structuration"], RISQUE, "Qu'est-ce qu'un CDS ?", r"""
Un **Credit Default Swap** est une **assurance contre le défaut** d'un émetteur (entreprise ou État) :

- l'**acheteur de protection** paie une prime périodique (le **spread** du CDS, en points de base par an) ;
- si un **événement de crédit** survient (défaut, restructuration…), le **vendeur** lui paie la perte :
  $(1 - R) \times$ nominal, avec $R$ le taux de recouvrement (fixé par une enchère).

Acheter de la protection = être **short crédit** (on gagne si la qualité de l'émetteur se dégrade). On peut acheter un
CDS sans détenir l'obligation (position spéculative). Les **indices** iTraxx (Europe) et CDX (États-Unis) couvrent des
paniers d'émetteurs. Risque à garder en tête : celui du vendeur de protection (cas d'AIG en 2008).
"""),
    _q("ent-p66", T, ["Trading", "Quant", "Structuration"], RISQUE, "Comment price-t-on un CDS ?", r"""
Le spread est fixé pour que les deux jambes aient la **même valeur actuelle** :

- **jambe de prime** : $s \times \sum_i \tau_i\, DF(t_i)\, Q(t_i)$ (primes payées tant qu'il n'y a pas eu défaut ;
  $Q$ = probabilité de survie) ;
- **jambe de protection** : $(1 - R) \times \sum_i DF(t_i)\,\big(Q(t_{i-1}) - Q(t_i)\big)$.

Avec une intensité de défaut constante $\lambda$ ($Q(t) = e^{-\lambda t}$), on obtient le **triangle du crédit** :

$$
s \approx \lambda\,(1 - R)
$$

Exemple : $\lambda = 2\,\%$, $R = 40\,\%$ : $s \approx 120$ bp. À l'inverse, on **calibre** $\lambda$ sur les spreads de
marché ($\lambda \approx s / (1 - R)$). En pratique, les CDS standard ont un coupon fixe (100 ou 500 bp) et un paiement
initial (*upfront*) compense l'écart avec le spread de marché.
"""),

    # ================================================================ Gestion d'actifs
    _q("ent-p67", T, ["Asset management"], GESTION, "Quelle différence entre gestion classique (benchmarkée) et gestion alternative ?", r"""
- **Gestion classique** : investit dans une classe d'actifs définie et compare sa performance à un **indice de
  référence** (benchmark). Elle peut être **passive** (répliquer l'indice) ou **active** (stock picking, allocation)
  pour le battre. Le sens du marché explique l'essentiel du résultat.
- **Gestion alternative** : vise une performance **absolue**, peu corrélée aux marchés. Elle utilise des outils plus
  larges : **vente à découvert**, **levier**, dérivés, arbitrages. L'investisseur est exposé au **talent du gérant**
  plus qu'au marché. Exemples : hedge funds, private equity, immobilier, infrastructures.

Mesures : tracking error et ratio d'information pour la gestion classique ; Sharpe, drawdown, corrélation aux marchés
pour l'alternative.
"""),
    _q("ent-p68", T, ["Asset management", "Trading"], GESTION, "Qu'est-ce qu'un hedge fund ?", r"""
Un **fonds d'investissement alternatif**, réservé en général à des investisseurs professionnels, qui cherche une
performance **absolue** en utilisant librement la vente à découvert, le **levier** et les dérivés. Rémunération
typique : frais de gestion + **commission de performance** (historiquement « 2 et 20 »).

**Grandes stratégies :**
- **Long/short actions** (et market neutral) ;
- **Global macro** (paris sur taux, devises, matières premières) ;
- **Event-driven** (fusions, restructurations) ;
- **Relative value / arbitrage** (convertibles, taux, volatilité) ;
- **CTA / managed futures** (suivi de tendance) ;
- **Quantitatif** (modèles statistiques).

Malgré le nom (*hedge* = couverture), beaucoup prennent des risques importants : liquidité et levier sont les points
de vigilance (cas LTCM, Archegos).
"""),
    _q("ent-p69", T, ["Asset management", "Structuration"], GESTION, "Qu'est-ce que la gestion coussin ? Un CPPI ? Un OBPI ?", r"""
Techniques pour **garantir un capital minimum** (le **plancher**) tout en profitant de la hausse des actifs risqués.

**Coussin** = valeur du portefeuille − plancher (valeur actuelle du capital à garantir).

**CPPI** (*constant proportion portfolio insurance*) : on investit en actif risqué un **multiple** du coussin :
$$
\text{exposition} = m \times (V - \text{plancher})
$$
Exemple : $V = 100$, plancher $= 85$, $m = 4$ : $60$ en actions, $40$ en monétaire. Si les actions montent, l'exposition
augmente ; si elles baissent, elle diminue. Risques : **monétarisation** (après une forte baisse, le coussin tombe à
zéro et le portefeuille reste en monétaire jusqu'à l'échéance) et **gap risk** (chute trop rapide pour réduire
l'exposition à temps).

**OBPI** (*option based portfolio insurance*) : **zéro-coupon** qui garantit le capital + **calls** achetés avec le
reste (c'est un capital garanti). Statique, sans risque de monétarisation, mais la participation dépend du prix des
options.
"""),
    _q("ent-p70", T, ["Asset management", "Sales"], GESTION, "Qu'est-ce qu'un tracker (ETF) ?", r"""
Un **fonds indiciel coté** : il **réplique la performance d'un indice** (CAC 40, S&P 500, obligations, or…) et
s'achète en bourse comme une action.

- **Réplication physique** (détenir les titres de l'indice) ou **synthétique** (via un swap de performance avec une
  banque).
- **Frais très faibles**, diversification immédiate, liquidité.
- Les **participants autorisés** créent ou rachètent des parts pour maintenir le cours proche de la valeur
  liquidative.
- Mesures de qualité : **tracking error** (écart de comportement avec l'indice) et **tracking difference** (écart de
  performance, dû surtout aux frais).

La gestion passive a pris une part majeure des encours mondiaux.
"""),
    _q("ent-p71", T, ["Asset management", "Sales"], GESTION, "Citez différents types d'OPCVM et d'instruments à effet de levier.", r"""
**OPCVM** (organismes de placement collectif en valeurs mobilières, cadre européen UCITS) :
- **SICAV** (société d'investissement à capital variable) : l'investisseur devient **actionnaire** de la société, avec
  droit de vote ;
- **FCP** (fonds commun de placement) : **copropriété** de titres ; l'investisseur détient des **parts**, sans droit de
  vote ; géré par une société de gestion ;
- **ETF** : fonds indiciel coté (souvent sous forme de SICAV ou de FCP).
Ils sont classés par politique d'investissement : monétaires, obligataires, actions, diversifiés.

**Instruments à effet de levier** : options et warrants, futures, **CFD**, turbos et certificats à levier, change au
comptant avec marge (forex), ETF à levier.
"""),
    _q("ent-p72", C, ["Asset management", "Sales", "Trading"], GESTION,
       "Avez-vous déjà pris position sur des actions ? Lesquelles et pourquoi ?", r"""
On teste votre **raisonnement d'investisseur**, réel ou fictif. Préparez **une position longue et, si possible, une
position courte**, avec :

1. **La thèse** en une phrase (par exemple : un nouveau produit qui va accélérer la croissance ; ou des résultats en
   baisse constante, donc une vente à découvert).
2. **Les arguments** : croissance, marges, valorisation face aux concurrents, catalyseur.
3. **La gestion du risque** : taille de la position, niveau de sortie (stop-loss), ce qui invaliderait la thèse.
4. **Le bilan** : ce qui s'est passé, ce que vous avez appris (y compris d'une erreur).

Astuce : préparez une **fiche** d'une page par position, que vous pouvez proposer au recruteur. Voir aussi la question
« Pitchez-moi une action ».
"""),

    # ================================================================ Quant et programmation (VBA)
    _q("ent-p73", T, ["Quant", "Structuration", "Trading"], QUANT, "En VBA, que signifient Option Explicit et Option Base 1 ?", r"""
- **`Option Explicit`** (en tête de module) : oblige à **déclarer toutes les variables** (`Dim x As Double`). Une faute de
  frappe dans un nom de variable provoque une erreur de compilation au lieu de créer silencieusement une nouvelle
  variable vide : le code est plus propre et les erreurs plus faciles à trouver.
- **`Option Base 1`** : les tableaux déclarés sans borne inférieure commencent à l'indice **1** au lieu de **0**
  (`Dim t(5)` contient alors 5 éléments, de 1 à 5). On peut aussi écrire explicitement `Dim t(1 To 5)`.
"""),
    _q("ent-p74", T, ["Quant", "Structuration", "Trading"], QUANT, "En VBA, comment tracer un graphique ? Comment imprimer ?", r"""
**Graphique** : on crée un objet graphique et on lui donne une plage de données.

```vb
Sub TracerGraphique()
    Dim ch As ChartObject
    Set ch = ActiveSheet.ChartObjects.Add(Left:=300, Top:=20, Width:=400, Height:=250)
    ch.Chart.SetSourceData Source:=Range("A1:B20")
    ch.Chart.ChartType = xlLine
    ch.Chart.HasTitle = True
    ch.Chart.ChartTitle.Text = "Prix de l'option"
End Sub
```

**Imprimer** : `ActiveSheet.PrintOut` (ou `ch.Chart.PrintOut` pour le seul graphique). On peut d'abord régler la mise en
page avec `ActiveSheet.PageSetup` (orientation, zone d'impression).
"""),
    _q("ent-p75", T, ["Quant", "Structuration"], QUANT, "En VBA, comment crée-t-on une structure (type personnalisé) ?", r"""
Avec **`Type ... End Type`**, déclaré en tête de module (hors de toute procédure). Il regroupe plusieurs champs dans
une seule variable :

```vb
Type OptionVanille
    Strike As Double
    Maturite As Double
    EstCall As Boolean
End Type

Sub Exemple()
    Dim opt As OptionVanille
    opt.Strike = 100
    opt.Maturite = 1
    opt.EstCall = True
End Sub
```

⚠️ Le document source parlait de « Private Structure » : c'est la syntaxe de **VB.NET**, pas de VBA.
"""),
    _q("ent-p76", T, ["Quant", "Structuration"], QUANT, "Qu'est-ce qu'un module de classe en VBA ?", r"""
Un module de type particulier (extension `.cls`) qui **définit une classe** : ses **propriétés** (données), ses
**méthodes** (procédures et fonctions) et éventuellement ses **événements**. On crée ensuite des **objets** de cette
classe :

```vb
' Module de classe nommé COption
Public Strike As Double
Public Function Payoff(spot As Double) As Double
    Payoff = Application.Max(spot - Strike, 0)
End Function

' Dans un module standard
Sub Test()
    Dim c As New COption
    c.Strike = 100
    Debug.Print c.Payoff(112)   ' affiche 12
End Sub
```

Intérêt : organiser un code de pricing (une classe par produit), le réutiliser et le tester plus facilement.
"""),
    _q("ent-p77", T, ["Quant", "Structuration"], QUANT, "Quelle est la différence entre une procédure (Sub) et une fonction (Function) ?", r"""
- Une **procédure** (`Sub`) **exécute des actions** (modifier des cellules, créer un graphique) mais **ne renvoie pas de
  valeur**.
- Une **fonction** (`Function`) **renvoie une valeur** : on peut l'utiliser dans une autre procédure, ou directement
  **dans une cellule Excel** comme une formule.

```vb
Function CallIntrinseque(spot As Double, strike As Double) As Double
    CallIntrinseque = Application.Max(spot - strike, 0)
End Function
' Dans Excel : =CallIntrinseque(A1; B1)
```

Les deux peuvent prendre des **paramètres**.
"""),
    _q("ent-p78", T, ["Quant", "Structuration"], QUANT, "Comment écrire une boucle While et une boucle For en VBA ?", r"""
**For** : on connaît le nombre d'itérations (« pour i de 1 à n »).

```vb
Dim i As Long, total As Double
For i = 1 To 10
    total = total + Cells(i, 1).Value
Next i
```

**While** : on répète **tant qu'une condition est vraie** (le nombre d'itérations n'est pas connu d'avance).

```vb
Dim ligne As Long
ligne = 1
Do While Cells(ligne, 1).Value <> ""
    ligne = ligne + 1
Loop
```

Il existe aussi `For Each` (parcourir les cellules d'une plage) et `Do ... Loop Until`. Attention aux **boucles
infinies** si la condition ne devient jamais fausse.
"""),
]
