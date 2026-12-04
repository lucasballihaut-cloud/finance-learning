"""Module : Gestion des risques (crédit, contrepartie, liquidité, taux du bilan, opérationnel, réglementation)."""

MODULE = {
    "id": "gestion_risques",
    "titre": "Gestion des risques en banque",
    "icone": "🛡️",
    "statut": "complet",
    "resume": "Panorama des risques, risque de crédit (PD, LGD, EAD, perte attendue, IFRS 9), capital bâlois (IRB, RWA), "
              "contrepartie et netting, liquidité (LCR, NSFR), risque de taux du bilan (ALM), risque opérationnel et de "
              "modèle, réglementation et ratios de capital.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "gr-c1",
            "titre": "1. Panorama des risques et organisation",
            "contenu": r"""
Une banque gagne de l'argent **en prenant des risques**, mais des risques choisis, mesurés et limités. La gestion
des risques consiste à les **identifier**, les **mesurer**, les **limiter** et les **couvrir par du capital**.

### Les grandes familles

| Risque | Définition | Mesures typiques |
|---|---|---|
| **Marché** | Perte due aux variations de prix (actions, taux, change, matières premières, volatilité) | Sensibilités, VaR, Expected Shortfall, stress tests |
| **Crédit** | Défaut ou dégradation d'un emprunteur | PD, LGD, EAD, perte attendue, capital |
| **Contrepartie** | Défaut d'une contrepartie de dérivés alors qu'elle nous doit de l'argent | Exposition, PFE, CVA |
| **Liquidité** | Ne pas pouvoir faire face à ses sorties de cash, ou vendre sans forte décote | LCR, NSFR, impasses de liquidité |
| **Taux du bilan (ALM)** | Décalage de taux et de maturité entre actifs et passifs | Gap de taux, sensibilité de la marge d'intérêt et de la valeur économique |
| **Opérationnel** | Pertes dues à des processus, personnes, systèmes défaillants ou à des événements extérieurs | Base d'incidents, scénarios, capital opérationnel |
| **Modèle** | Erreur de conception, de calibration ou d'usage d'un modèle | Validation indépendante, inventaire, réserves |
| **Concentration** | Trop d'exposition sur un même nom, secteur ou pays | Limites, indice de Herfindahl |
| **Autres** | Réputation, stratégique, juridique, climatique | Suivi qualitatif, scénarios |

### L'organisation : trois lignes de défense

1. **Le front office** prend les risques et en est responsable au premier chef.
2. **Les fonctions de contrôle** (risques, conformité), indépendantes, fixent les limites et les surveillent.
3. **L'audit interne** vérifie que l'ensemble fonctionne.

Le **directeur des risques** (CRO) rend compte à la direction générale et au conseil d'administration. Le conseil
fixe l'**appétit au risque** : combien la banque accepte de perdre, et dans quels scénarios. Il est décliné en
**limites** opérationnelles (VaR par desk, exposition par contrepartie, sensibilité de taux…).

### Perte attendue, inattendue et extrême

- La **perte attendue** est un coût normal du métier : on la **provisionne** et on l'intègre dans les prix.
- La **perte inattendue** (au-delà de la moyenne, jusqu'à un quantile élevé) est couverte par les **fonds propres**.
- Les **pertes extrêmes** au-delà sont explorées par les **stress tests**.
""",
            "points_cles": [
                "Marché, crédit, contrepartie, liquidité, ALM, opérationnel, modèle, concentration.",
                "Trois lignes de défense : front office, contrôle des risques, audit.",
                "Perte attendue → provisions et prix ; perte inattendue → capital ; extrême → stress tests.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "gr-c2",
            "titre": "2. Le risque de crédit : PD, LGD, EAD et perte attendue",
            "widget": "perte_attendue",
            "contenu": r"""
### Les trois paramètres

| Paramètre | Signification | Exemple |
|---|---|---|
| **PD** (*probability of default*) | Probabilité que l'emprunteur fasse défaut dans l'année | 2 % pour une entreprise notée BB |
| **LGD** (*loss given default*) | Part de l'exposition perdue en cas de défaut $= 1 - \text{taux de recouvrement}$ | 45 % pour une dette senior non garantie |
| **EAD** (*exposure at default*) | Montant exposé au moment du défaut | Encours d'un prêt, ou ligne de crédit tirée |

$$
\text{Perte attendue (EL)} = PD \times LGD \times EAD
$$

Exemple : prêt de $1$ M€, $PD = 2\,\%$, $LGD = 45\,\%$ : $EL = 0{,}02 \times 0{,}45 \times 1\,000\,000 = 9\,000$ €.
Ce coût doit être couvert par la **marge** du prêt, en plus du coût du capital et des frais.

### L'EAD d'une ligne de crédit

Une entreprise tire souvent sur ses lignes **juste avant** de faire défaut. On applique un **facteur de conversion**
(CCF) à la partie non tirée :

$$
EAD = \text{montant tiré} + CCF \times \text{montant non tiré}
$$

Ligne de $100$, dont $60$ tirés, $CCF = 50\,\%$ : $EAD = 60 + 0{,}5 \times 40 = 80$.

### D'où viennent la PD et la LGD ?

- **Notations** externes (agences) ou internes (modèles de la banque) ; à chaque note correspond une PD moyenne.
- **Modèles statistiques** : régression logistique, scores (chapitre Machine learning).
- **Marché** : à partir du spread de crédit ou du CDS, $\lambda \approx s / (1 - R)$ (probabilité *risque-neutre*,
  plus élevée que la probabilité historique car elle inclut une prime de risque).
- La LGD dépend du **rang** de la dette (senior, subordonnée), des **garanties** et du secteur.

### Matrice de transition

Elle donne la probabilité de passer d'une note à une autre en un an. Une dégradation (*downgrade*) augmente le
spread et fait baisser le prix de la dette, même sans défaut : c'est le **risque de migration**.

### Les provisions comptables (IFRS 9)

| Étape | Situation | Provision |
|---|---|---|
| **1** | Pas de dégradation significative | Pertes attendues à **12 mois** |
| **2** | Hausse significative du risque de crédit | Pertes attendues sur **toute la durée de vie** |
| **3** | Défaut avéré | Pertes sur la durée de vie, intérêts calculés sur la valeur nette |

Le passage de l'étape 1 à l'étape 2 peut faire bondir les provisions : c'est pourquoi les banques provisionnent
fortement au début d'une récession.

### D'un prêt à un portefeuille

Pour un portefeuille, les pertes attendues s'additionnent : $1\,000$ prêts de $1$ M€ à $PD = 1\,\%$ et
$LGD = 40\,\%$ donnent $EL = 4$ M€. Mais la **dispersion** autour de cette moyenne dépend de la **corrélation des
défauts** : c'est l'objet du chapitre suivant.
""",
            "points_cles": [
                "EL = PD × LGD × EAD ; LGD = 1 − taux de recouvrement.",
                "EAD d'une ligne = tiré + CCF × non tiré.",
                "IFRS 9 : 12 mois (étape 1), durée de vie (étapes 2 et 3).",
                "PD risque-neutre (marché) > PD historique (prime de risque).",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "gr-c3",
            "titre": "3. Perte inattendue et capital réglementaire",
            "widget": "capital_irb",
            "contenu": r"""
### Pourquoi la corrélation compte

Si les défauts étaient indépendants, les pertes d'un grand portefeuille seraient presque toujours proches de la
moyenne. En réalité, les défauts arrivent **en grappes** pendant les récessions : la distribution des pertes a une
**queue épaisse**. La **perte inattendue** est l'écart entre un quantile élevé des pertes et la perte attendue :

$$
UL = \text{quantile}_{99{,}9\,\%}(\text{pertes}) - EL
$$

### Le modèle de Vasicek (base de Bâle)

Chaque emprunteur dépend d'un **facteur commun** (l'économie) avec une corrélation $R$. Dans un « mauvais » scénario
à 99,9 %, la probabilité de défaut conditionnelle vaut :

$$
PD_{99{,}9\,\%} = N\!\left(\frac{N^{-1}(PD) + \sqrt{R}\, N^{-1}(0{,}999)}{\sqrt{1 - R}}\right)
$$

### La formule IRB de Bâle (entreprises)

$$
K = LGD \times \big(PD_{99{,}9\,\%} - PD\big) \times \text{ajustement de maturité}
\qquad
RWA = 12{,}5 \times K \times EAD
$$

- $K$ est le capital à détenir par euro d'exposition (la perte attendue est retirée : elle est provisionnée) ;
- la corrélation $R$ varie de $24\,\%$ (bonnes signatures) à $12\,\%$ (PD élevées) ;
- le facteur $12{,}5 = 1 / 8\,\%$ transforme le capital en **actifs pondérés** (RWA).

Exemple de référence : $PD = 1\,\%$, $LGD = 45\,\%$, maturité 2,5 ans : $K \approx 7{,}4\,\%$, pondération
$\approx 92\,\%$. Pour $10$ M€ prêtés : RWA $\approx 9{,}2$ M€.

### L'approche standard

Les banques qui n'ont pas de modèles internes autorisés appliquent des **pondérations fixées** par la
réglementation selon le type d'exposition et la notation externe (par exemple $20\,\%$ pour une entreprise AAA à
AA−, $100\,\%$ pour une entreprise non notée, des pondérations plus faibles pour les prêts immobiliers bien garantis).

### Le coût du capital dans le prix d'un prêt

$$
\text{marge minimale} \approx \text{perte attendue} + \text{coût de financement} + \text{frais} + \text{capital} \times (\text{rentabilité exigée} - \text{taux sans risque})
$$

C'est la logique du **RAROC** (*risk-adjusted return on capital*) : un prêt crée de la valeur si sa rentabilité
ajustée du risque dépasse le coût du capital.
""",
            "points_cles": [
                "UL = quantile 99,9 % des pertes − EL ; couverte par le capital.",
                "Vasicek : PD conditionnelle = N((N⁻¹(PD) + √R·N⁻¹(0,999)) / √(1 − R)).",
                "RWA = 12,5 × K × EAD ; PD 1 %, LGD 45 % → pondération ≈ 92 %.",
                "RAROC : rentabilité ajustée du risque face au coût du capital.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "gr-c4",
            "titre": "4. Risque de contrepartie : exposition, netting, collatéral",
            "contenu": r"""
Sur un dérivé, l'exposition n'est pas un montant fixe comme pour un prêt : elle dépend de la **valeur de marché**
du contrat, qui change tous les jours et peut changer de signe.

### Exposition et netting

L'exposition sur une contrepartie est la valeur **positive** de ce qu'elle nous doit. Avec un contrat-cadre
**ISDA**, les contrats avec une même contrepartie peuvent être **compensés** (*netting*) en cas de défaut :

$$
\text{sans netting : } \sum_i \max(V_i, 0)
\qquad
\text{avec netting : } \max\Big(\sum_i V_i,\ 0\Big)
$$

Exemple : trois contrats valant $+10$, $-6$ et $+3$. Sans netting, exposition $13$ ; avec netting, $\max(7, 0) = 7$.

### Collatéral

Avec un **CSA**, la partie perdante verse du collatéral (marge de variation). L'exposition résiduelle vient du délai
entre le dernier appel de marge et le remplacement du contrat après un défaut (**période de marge en risque**,
souvent 10 jours), d'où la **marge initiale**.

### Exposition future

- **EE** (*expected exposure*) : exposition moyenne à chaque date future ;
- **PFE** (*potential future exposure*) : quantile élevé (95 % ou 99 %) de l'exposition future, utilisé pour les
  limites de contrepartie ;
- profil typique : un swap de taux a une exposition en « bosse » (elle augmente avec l'incertitude puis diminue
  quand les flux restants se réduisent) ; un cross-currency swap a une exposition croissante (échange final des nominaux).

### CVA

$$
CVA \approx LGD \times \sum_i EE(t_i) \times PD(t_{i-1}, t_i) \times DF(t_i)
$$

La CVA est le coût du risque de défaut de la contrepartie, intégré dans le prix des dérivés. Elle varie avec les
spreads de crédit des contreparties : depuis Bâle III, ces variations consomment aussi du capital.

### Wrong-way risk

L'exposition augmente quand la contrepartie se fragilise : par exemple, acheter une protection CDS sur un pays à une
banque de ce même pays. C'est l'un des risques les plus dangereux, car exposition et défaut arrivent ensemble.

### Les cas à connaître

- **Lehman Brothers (2008)** : des milliers de contrats dérivés à dénouer, d'où la généralisation de la compensation
  centrale.
- **Archegos (2021)** : un family office ayant pris d'énormes positions à levier via des swaps de performance chez
  plusieurs banques ; à son défaut, les banques ayant vendu lentement ont perdu plusieurs milliards (Credit Suisse,
  environ 5,5 milliards de dollars). Leçon : concentration et manque de vision globale sur un client.
""",
            "points_cles": [
                "Exposition = valeur positive ; netting : max(ΣV, 0) au lieu de Σmax(V, 0).",
                "Collatéral : marge de variation + marge initiale (période de marge en risque).",
                "EE, PFE (limites), CVA ; wrong-way risk.",
                "Archegos 2021 : levier, concentration, vision fragmentée d'un client.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "gr-c5",
            "titre": "5. Le risque de liquidité : LCR, NSFR et crises",
            "widget": "lcr",
            "contenu": r"""
Une banque transforme des dépôts **courts** (retirables à tout moment) en prêts **longs** : c'est la
**transformation de maturité**, utile à l'économie mais source de fragilité. Si trop de déposants retirent leur argent
en même temps, la banque peut faire faillite même si elle est solvable.

### Les deux ratios de Bâle III

$$
LCR = \frac{\text{actifs liquides de haute qualité (HQLA)}}{\text{sorties nettes de trésorerie sur 30 jours de stress}} \ge 100\,\%
$$

- **HQLA** : réserves à la banque centrale, emprunts d'État bien notés (niveau 1, sans décote), puis d'autres titres
  avec décote (niveaux 2A et 2B).
- **Sorties** : chaque passif reçoit un taux de fuite selon sa stabilité (dépôts de particuliers garantis : faible ;
  dépôts d'entreprises ou interbancaires : élevé).
- Les **entrées** sont plafonnées à $75\,\%$ des sorties.

Exemple : HQLA $120$, sorties $150$, entrées $60$ : sorties nettes $= 150 - 60 = 90$, $LCR = 133\,\%$.

$$
NSFR = \frac{\text{financement stable disponible (ASF)}}{\text{financement stable requis (RSF)}} \ge 100\,\%
$$

Le NSFR vérifie, sur un an, que les actifs longs sont financés par des ressources stables (capital, dépôts stables,
dette longue).

### Les autres outils

- **Impasses de liquidité** : écart entre entrées et sorties par tranche de maturité.
- **Stress tests de liquidité** et **plan de financement d'urgence**.
- **Prix de transfert interne** (FTP) : chaque activité paie le coût de la liquidité qu'elle consomme.

### Liquidité de marché

Coût de sortie d'une position $\approx \tfrac12 \times \text{fourchette} \times \text{taille}$, bien plus en période de
stress. Les positions trop grandes par rapport aux volumes échangés sont illiquides.

### Les crises à connaître

- **Northern Rock (2007)** : premier *bank run* au Royaume-Uni depuis plus d'un siècle ; la banque dépendait du
  financement de marché.
- **Silicon Valley Bank (mars 2023)** : dépôts très concentrés et non garantis, investis en obligations longues ;
  la hausse des taux crée des pertes latentes, les déposants retirent des dizaines de milliards de dollars en
  quelques heures.
""",
            "points_cles": [
                "LCR = HQLA / sorties nettes à 30 jours ≥ 100 % (entrées plafonnées à 75 %).",
                "NSFR = financement stable disponible / requis ≥ 100 %, horizon 1 an.",
                "Transformation de maturité : utile mais fragile (bank run).",
                "Northern Rock 2007, SVB 2023.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "gr-c6",
            "titre": "6. Le risque de taux du bilan (ALM)",
            "widget": "duration_gap",
            "contenu": r"""
La **gestion actif-passif** (ALM) mesure comment une variation des taux affecte la banque, hors activités de marché
(le *banking book* : prêts, dépôts, dette émise).

### Le gap de taux et la marge d'intérêt

On classe actifs et passifs selon leur date de **révision de taux** (échéance pour un taux fixe, prochain fixing
pour un taux variable). Sur un horizon donné :

$$
\text{gap} = \text{actifs révisés} - \text{passifs révisés}
\qquad
\Delta \text{marge d'intérêt} \approx \text{gap} \times \Delta r
$$

Exemple : sur un an, $400$ d'actifs et $500$ de passifs sont révisés : gap $= -100$. Une hausse des taux de
$1\,\%$ réduit la marge d'intérêt d'environ $1$ (les passifs coûtent plus cher avant que les actifs ne rapportent plus).

### La valeur économique des fonds propres : le gap de duration

$$
\text{gap de duration} = D_A - \frac{L}{A}\, D_L
\qquad
\Delta E \approx -\,\text{gap de duration} \times A \times \frac{\Delta y}{1 + y}
$$

Exemple : actifs $100$ de duration $5$, passifs $90$ de duration $2$ : gap $= 5 - 0{,}9 \times 2 = 3{,}2$. Une hausse
de $1\,\%$ fait perdre environ $3{,}2$ de valeur économique, soit **un tiers** des fonds propres ($10$). Une banque qui
prête long et emprunte court est **perdante quand les taux montent** (cas de SVB).

### Les particularités du bilan bancaire

- **Dépôts à vue** : contractuellement immédiats, en pratique stables ; on les modélise avec une durée comportementale.
- **Remboursements anticipés** des crédits immobiliers quand les taux baissent : une option vendue aux clients
  (convexité négative).
- **Couverture** : swaps de taux (payeur ou receveur du fixe selon le gap), caps et floors.

### La réglementation

Le **risque de taux du portefeuille bancaire** (IRRBB) est mesuré par des chocs réglementaires (parallèles, de pente,
de taux courts). Une perte de valeur économique supérieure à $15\,\%$ du Tier 1 dans un de ces scénarios fait de la
banque un établissement surveillé de près (« outlier »).
""",
            "points_cles": [
                "Δ marge d'intérêt ≈ gap de révision × Δr.",
                "Gap de duration = D_A − (L/A)·D_L ; ΔE ≈ −gap × A × Δy/(1 + y).",
                "Prêter long et emprunter court : perte quand les taux montent.",
                "Dépôts à vue et remboursements anticipés : options cachées du bilan.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "gr-c7",
            "titre": "7. Risque opérationnel et risque de modèle",
            "contenu": r"""
### Le risque opérationnel

Définition de Bâle : le risque de pertes résultant de **processus internes, de personnes ou de systèmes inadéquats
ou défaillants, ou d'événements extérieurs**. Il inclut le risque juridique. Sept catégories d'événements : fraude
interne, fraude externe, pratiques d'emploi, clients et produits (ventes inadaptées, amendes), dommages aux actifs,
interruption d'activité et pannes, exécution et gestion des processus (erreurs de saisie).

### Mesurer : fréquence × sévérité

On modélise séparément le **nombre** d'incidents par an (fréquence $\lambda$) et le **montant** de chaque perte
(sévérité, à queue épaisse). La perte attendue vaut :

$$
EL_{op} = \lambda \times \mathbb{E}[\text{sévérité}]
$$

Exemple : $20$ incidents par an d'un montant moyen de $50\,000$ € : $EL = 1$ M€. Mais quelques événements rares
(fraude majeure, amende) dominent le risque : d'où les **scénarios** et le capital.

Le capital opérationnel réglementaire est désormais calculé par une **approche standard** fondée sur la taille de
l'activité (indicateur de chiffre d'affaires) et l'historique de pertes de la banque.

### Les cas célèbres

| Cas | Ce qui s'est passé | Leçon |
|---|---|---|
| **Barings (1995)** | Un trader à Singapour cache des pertes sur futures japonais (environ 827 millions de livres) ; la banque fait faillite | Séparation front/back office |
| **Société Générale (2008)** | Positions frauduleuses massives sur futures d'indices, perte d'environ 4,9 milliards d'euros | Contrôles des positions et des annulations de trades |
| **JPMorgan « London Whale » (2012)** | Positions géantes sur indices de CDS, plus de 6 milliards de dollars de pertes | Risque de modèle (VaR modifiée), limites contournées |
| **Knight Capital (2012)** | Un logiciel de trading mal déployé envoie des millions d'ordres : 440 millions de dollars perdus en 45 minutes | Contrôle des mises en production |

### Le risque de modèle

Risque de perte lié à un modèle **mal conçu, mal calibré ou mal utilisé** (en dehors de son domaine de validité).
Bonnes pratiques : inventaire de tous les modèles, **validation indépendante** avant usage, suivi des performances,
réserves de prix pour incertitude de modèle, documentation. Les régulateurs américains en ont fait une norme dès 2011
(guide « SR 11-7 »).

### Concentration

L'**indice de Herfindahl** mesure la concentration d'un portefeuille : $HHI = \sum_i w_i^2$. Avec quatre expositions
de poids $40\,\%$, $30\,\%$, $20\,\%$, $10\,\%$ : $HHI = 0{,}30$, soit l'équivalent de $1 / 0{,}30 \approx 3{,}3$
expositions égales.
""",
            "points_cles": [
                "Risque opérationnel : processus, personnes, systèmes, événements extérieurs.",
                "EL opérationnelle = fréquence × sévérité moyenne ; la queue domine.",
                "Barings, Société Générale, London Whale, Knight Capital.",
                "Risque de modèle : validation indépendante ; HHI = Σ wᵢ².",
            ],
        },
        # ------------------------------------------------------------------ 8
        {
            "id": "gr-c8",
            "titre": "8. Réglementation et ratios de capital",
            "widget": "ratios_capital",
            "contenu": r"""
### Les accords de Bâle

| Accord | Date | Apport principal |
|---|---|---|
| **Bâle I** | 1988 | Capital d'au moins 8 % des actifs pondérés (pondérations simples) |
| **Bâle II** | 2004 | Trois piliers : exigences minimales (crédit, marché, opérationnel), surveillance prudentielle, discipline de marché (transparence) ; modèles internes |
| **Bâle III** | 2010 | Capital de meilleure qualité et plus abondant, coussins, ratio de levier, ratios de liquidité (LCR, NSFR) |
| **Finalisation de Bâle III** (« Bâle IV ») | 2017, mise en œuvre progressive | Limites aux modèles internes (*output floor* à 72,5 % de l'approche standard), nouvelle approche du risque de marché (FRTB) |

### Les ratios de solvabilité

$$
\text{ratio CET1} = \frac{\text{fonds propres de base (CET1)}}{\text{actifs pondérés (RWA)}}
\qquad
\text{RWA} = \text{RWA crédit} + \text{RWA marché} + \text{RWA opérationnel}
$$

| Exigence | Minimum |
|---|---|
| CET1 (actions, réserves) | 4,5 % des RWA |
| Tier 1 (CET1 + hybrides) | 6 % |
| Total des fonds propres | 8 % |
| Coussin de conservation (en CET1) | + 2,5 % |
| Coussin contracyclique | 0 à 2,5 % selon le pays |
| Coussin systémique (grandes banques) | 1 % à 3,5 % |

Avec le coussin de conservation, une banque doit donc viser au moins $7\,\%$ de CET1, et en pratique bien plus
(les grandes banques européennes affichent souvent 12 à 16 %). Sous ses coussins, elle doit limiter dividendes et bonus.

Exemple : CET1 de $12$ Md€ pour $100$ Md€ de RWA : ratio $12\,\%$.

### Le ratio de levier

$$
\text{ratio de levier} = \frac{\text{Tier 1}}{\text{exposition totale (non pondérée)}} \ge 3\,\%
$$

Il sert de **filet de sécurité** quand les pondérations de risque sont trop faibles (modèles internes optimistes).

### Les stress tests

L'**EBA** (Europe) et la **Fed** (États-Unis) soumettent régulièrement les grandes banques à des scénarios macro
sévères (récession, chute des marchés) : la banque doit garder un ratio de capital suffisant après le choc.

### Les banques en résolution

Depuis la crise, les grandes banques doivent pouvoir être **résolues** sans argent public : dette capable d'absorber
des pertes (*bail-in*), plans de résolution, coussins MREL / TLAC.
""",
            "points_cles": [
                "Bâle I (8 %), II (trois piliers), III (qualité du capital, levier, liquidité).",
                "CET1 ≥ 4,5 % + 2,5 % de conservation + coussins.",
                "Ratio de levier = Tier 1 / exposition ≥ 3 %.",
                "Output floor : 72,5 % de l'approche standard.",
            ],
        },
    ],
    "quiz": [
        {"id": "gr-q01", "type": "nombre",
         "question": r"Prêt de $1$ M€, $PD = 2\,\%$, $LGD = 45\,\%$. Perte attendue en euros ?",
         "reponse": 9000, "tolerance": 1,
         "explication": r"$0{,}02 \times 0{,}45 \times 1\,000\,000 = 9\,000$ €."},
        {"id": "gr-q02", "type": "nombre",
         "question": r"Taux de recouvrement $35\,\%$. Quelle est la LGD en % ?",
         "reponse": 65, "tolerance": 0.01,
         "explication": "LGD = 1 − recouvrement = 65 %."},
        {"id": "gr-q03", "type": "nombre",
         "question": r"Ligne de crédit de $100$, dont $60$ tirés, facteur de conversion $50\,\%$. EAD ?",
         "reponse": 80, "tolerance": 0.001,
         "explication": r"$60 + 0{,}5 \times 40 = 80$."},
        {"id": "gr-q04", "type": "nombre",
         "question": r"$1\,000$ prêts de $1$ M€, $PD = 1\,\%$, $LGD = 40\,\%$. Perte attendue du portefeuille en M€ ?",
         "reponse": 4, "tolerance": 0.001,
         "explication": r"$1\,000 \times 1 \times 0{,}01 \times 0{,}40 = 4$ M€."},
        {"id": "gr-q05", "type": "qcm",
         "question": "Quel élément est couvert par les fonds propres (et non par les provisions) ?",
         "choix": ["La perte attendue", "La perte inattendue", "Les frais de gestion", "Le coût de financement"],
         "reponse": 1,
         "explication": "La perte attendue est provisionnée et facturée ; le capital absorbe l'écart au-delà de la moyenne."},
        {"id": "gr-q06", "type": "qcm",
         "question": "Sous IFRS 9, un prêt dont le risque de crédit a augmenté significativement passe en étape 2. Sa provision couvre…",
         "choix": ["les pertes attendues à 12 mois", "les pertes attendues sur toute la durée de vie", "rien", "uniquement les intérêts"],
         "reponse": 1,
         "explication": "Étape 1 : 12 mois ; étapes 2 et 3 : durée de vie."},
        {"id": "gr-q07", "type": "qcm",
         "question": "Pourquoi la PD déduite d'un spread de CDS est-elle généralement plus élevée que la PD historique ?",
         "choix": ["Les CDS sont mal cotés", "Elle est risque-neutre : elle inclut une prime de risque et de liquidité",
                   "Les agences de notation se trompent", "Le CDS ignore le recouvrement"],
         "reponse": 1,
         "explication": "Les investisseurs demandent une compensation au-delà de la perte attendue."},
        {"id": "gr-q08", "type": "nombre",
         "question": r"IRB : $K = 7{,}4\,\%$ pour une exposition de $10$ M€. RWA en M€ ?",
         "reponse": 9.25, "tolerance": 0.01,
         "explication": r"$RWA = 12{,}5 \times 0{,}074 \times 10 = 9{,}25$ M€."},
        {"id": "gr-q09", "type": "qcm",
         "question": "Dans la formule IRB de Bâle, à quel quantile se place le « mauvais scénario » ?",
         "choix": ["95 %", "99 %", "99,9 %", "99,99 %"],
         "reponse": 2,
         "explication": r"$N^{-1}(0{,}999)$ dans la formule de Vasicek."},
        {"id": "gr-q10", "type": "nombre",
         "question": r"Trois dérivés avec la même contrepartie valent $+10$, $-6$ et $+3$. Exposition avec netting ?",
         "reponse": 7, "tolerance": 0.001,
         "explication": r"$\max(10 - 6 + 3, 0) = 7$ ; sans netting on aurait $13$."},
        {"id": "gr-q11", "type": "nombre",
         "question": r"HQLA $120$, sorties à 30 jours $150$, entrées $60$. LCR en % (arrondi) ?",
         "reponse": 133, "tolerance": 0.5,
         "explication": r"$120 / (150 - 60) \approx 133\,\%$."},
        {"id": "gr-q12", "type": "nombre",
         "question": r"HQLA $100$, sorties $100$, entrées $90$. LCR en % (entrées plafonnées à 75 % des sorties) ?",
         "reponse": 400, "tolerance": 0.5,
         "explication": r"Entrées retenues $= 75$ ; sorties nettes $= 25$ ; $100 / 25 = 400\,\%$."},
        {"id": "gr-q13", "type": "nombre",
         "question": r"Gap de révision à un an de $-100$. Les taux montent de $1\,\%$. Variation de la marge d'intérêt ?",
         "reponse": -1, "tolerance": 0.001,
         "explication": r"$-100 \times 1\,\% = -1$ : plus de passifs que d'actifs se renchérissent."},
        {"id": "gr-q14", "type": "nombre",
         "question": r"Actifs $100$ (duration $5$), passifs $90$ (duration $2$). Gap de duration ?",
         "reponse": 3.2, "tolerance": 0.001,
         "explication": r"$5 - 0{,}9 \times 2 = 3{,}2$."},
        {"id": "gr-q15", "type": "nombre",
         "question": r"Même banque, choc de $+1\,\%$ (on néglige $1 + y$). Variation de la valeur économique des fonds propres ?",
         "reponse": -3.2, "tolerance": 0.001,
         "explication": r"$-3{,}2 \times 100 \times 1\,\% = -3{,}2$, soit un tiers des fonds propres de $10$."},
        {"id": "gr-q16", "type": "nombre",
         "question": r"$20$ incidents opérationnels par an, perte moyenne $50\,000$ €. Perte opérationnelle attendue en euros ?",
         "reponse": 1000000, "tolerance": 1,
         "explication": r"$20 \times 50\,000 = 1\,000\,000$ €."},
        {"id": "gr-q17", "type": "nombre",
         "question": r"Expositions de poids $40\,\%$, $30\,\%$, $20\,\%$, $10\,\%$. Indice de Herfindahl (2 décimales) ?",
         "reponse": 0.30, "tolerance": 0.001,
         "explication": r"$0{,}16 + 0{,}09 + 0{,}04 + 0{,}01 = 0{,}30$."},
        {"id": "gr-q18", "type": "nombre",
         "question": r"CET1 de $12$ Md€, RWA de $100$ Md€. Ratio CET1 en % ?",
         "reponse": 12, "tolerance": 0.001,
         "explication": r"$12 / 100 = 12\,\%$."},
        {"id": "gr-q19", "type": "nombre",
         "question": "Minimum de CET1 de Bâle III, coussin de conservation inclus, en % des RWA ?",
         "reponse": 7, "tolerance": 0.001,
         "explication": "4,5 % + 2,5 % = 7 %, avant les coussins contracyclique et systémique."},
        {"id": "gr-q20", "type": "qcm",
         "question": "À quoi sert le ratio de levier de Bâle III ?",
         "choix": ["À mesurer la liquidité", "De filet de sécurité non pondéré, si les pondérations de risque sont trop faibles",
                   "À calculer la CVA", "À limiter les dividendes"],
         "reponse": 1,
         "explication": "Tier 1 / exposition totale ≥ 3 %, indépendamment des modèles."},
        {"id": "gr-q21", "type": "qcm",
         "question": "Quelle affaire illustre un défaut de séparation entre front et back office ?",
         "choix": ["Knight Capital (2012)", "Barings (1995)", "SVB (2023)", "Northern Rock (2007)"],
         "reponse": 1,
         "explication": "Le trader contrôlait aussi le back office et a pu cacher ses pertes."},
        {"id": "gr-q22", "type": "qcm",
         "question": "Qu'illustre la faillite de Silicon Valley Bank en 2023 ?",
         "choix": ["Un risque opérationnel pur", "Le risque de taux du bilan combiné à un risque de liquidité",
                   "Un risque de change", "Une fraude"],
         "reponse": 1,
         "explication": "Obligations longues en perte après la hausse des taux, puis retraits massifs de dépôts."},
    ],
    "flashcards": [
        {"id": "gr-f01", "recto": "Perte attendue (crédit)", "verso": "EL = PD × LGD × EAD."},
        {"id": "gr-f02", "recto": "LGD", "verso": "Loss given default = 1 − taux de recouvrement."},
        {"id": "gr-f03", "recto": "EAD d'une ligne de crédit", "verso": "Montant tiré + CCF × montant non tiré."},
        {"id": "gr-f04", "recto": "IFRS 9 : les trois étapes", "verso": "1 : pertes attendues à 12 mois. 2 : durée de vie (dégradation significative). 3 : durée de vie, défaut avéré."},
        {"id": "gr-f05", "recto": "Perte inattendue", "verso": "Quantile élevé des pertes (99,9 %) − perte attendue ; couverte par le capital."},
        {"id": "gr-f06", "recto": "Formule de Vasicek", "verso": r"$PD_{99{,}9} = N\big((N^{-1}(PD) + \sqrt R\,N^{-1}(0{,}999))/\sqrt{1-R}\big)$"},
        {"id": "gr-f07", "recto": "RWA", "verso": "12,5 × K × EAD (12,5 = 1/8 %)."},
        {"id": "gr-f08", "recto": "Netting", "verso": "Exposition = max(Σ valeurs, 0) au lieu de Σ max(valeur, 0)."},
        {"id": "gr-f09", "recto": "LCR", "verso": "HQLA / sorties nettes à 30 jours de stress ≥ 100 % (entrées plafonnées à 75 %)."},
        {"id": "gr-f10", "recto": "NSFR", "verso": "Financement stable disponible / financement stable requis ≥ 100 %, horizon 1 an."},
        {"id": "gr-f11", "recto": "Gap de duration", "verso": r"$D_A - (L/A) D_L$ ; $\Delta E \approx -\text{gap} \times A \times \Delta y$."},
        {"id": "gr-f12", "recto": "Risque opérationnel (Bâle)", "verso": "Pertes dues à des processus, personnes, systèmes défaillants ou à des événements extérieurs."},
        {"id": "gr-f13", "recto": "Trois lignes de défense", "verso": "Front office, fonctions de contrôle (risques, conformité), audit interne."},
        {"id": "gr-f14", "recto": "Minimums de Bâle III", "verso": "CET1 4,5 %, Tier 1 6 %, total 8 %, + 2,5 % de coussin de conservation ; levier ≥ 3 %."},
        {"id": "gr-f15", "recto": "Output floor", "verso": "Les RWA des modèles internes ne peuvent pas descendre sous 72,5 % de l'approche standard."},
        {"id": "gr-f16", "recto": "Indice de Herfindahl", "verso": r"$HHI = \sum w_i^2$ ; nombre équivalent d'expositions égales = 1/HHI."},
    ],
}
