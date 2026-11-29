"""Module : Machine learning appliqué à la finance."""

MODULE = {
    "id": "ml",
    "titre": "Machine learning appliqué à la finance",
    "icone": "🤖",
    "statut": "complet",
    "resume": "Apprentissage supervisé et non supervisé, données financières et leurs pièges, validation temporelle, "
              "surapprentissage, métriques, ACP de la courbe des taux, NLP, deep hedging, limites et entretiens.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "ml-c1",
            "titre": "1. Panorama : ce que le machine learning fait en finance",
            "contenu": r"""
Le **machine learning** (apprentissage automatique) regroupe les méthodes qui **apprennent une relation à partir
de données** plutôt que de la recevoir sous forme de formule. On distingue trois familles :

| Famille | Principe | Exemples en finance |
|---|---|---|
| **Supervisé** | Apprendre $y = f(x)$ à partir d'exemples étiquetés | Prévoir un rendement (régression), un défaut de crédit ou le sens d'un marché (classification) |
| **Non supervisé** | Trouver une structure sans étiquette | ACP de la courbe des taux, regroupement d'actions qui bougent ensemble, détection d'anomalies |
| **Par renforcement** | Apprendre une politique d'action par essais et récompenses | Exécution optimale d'un gros ordre, couverture dynamique (*deep hedging*), tenue de marché |

### Les grands usages

- **Gestion quantitative** : combiner des centaines de signaux (*features*) pour classer les actions.
- **Crédit** : scoring des emprunteurs, probabilité de défaut, détection de fraude.
- **Trading et exécution** : prévision de liquidité, algorithmes d'exécution, détection de régimes.
- **Texte** (NLP) : analyse de dépêches, de transcriptions de résultats, de communiqués de banques centrales.
- **Pricing et risque** : approximation rapide de modèles de pricing lourds, calibration, calcul de xVA.
- **Opérations et conformité** : rapprochements, détection d'opérations suspectes, lecture de documents.

### Machine learning et économétrie

L'économétrie classique cherche à **expliquer** (coefficients interprétables, tests statistiques). Le machine
learning cherche d'abord à **prédire** hors échantillon, quitte à utiliser des modèles moins lisibles. En finance,
on combine souvent les deux : un modèle prédictif doit rester **compréhensible**, robuste et justifiable devant le
risque et le régulateur.

### Pourquoi c'est plus dur en finance qu'ailleurs

1. **Signal très faible** : un rendement journalier est surtout du bruit ; un $R^2$ de 1 % peut déjà être précieux.
2. **Non-stationnarité** : les relations changent (régimes, réglementation, comportement des acteurs).
3. **Peu de données indépendantes** : 20 ans de données journalières ne font que ~5 000 points, très corrélés.
4. **Concurrence** : un signal découvert et exploité finit par disparaître.
5. **Coûts** : un modèle juste qui trade trop perd son avantage en frais.
""",
            "points_cles": [
                "Supervisé (prévoir), non supervisé (structurer), renforcement (décider).",
                "Usages : gestion quant, crédit, exécution, NLP, pricing, conformité.",
                "Finance = signal faible, non-stationnarité, peu de données indépendantes.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "ml-c2",
            "titre": "2. Les données financières et leurs pièges",
            "contenu": r"""
### Travailler sur des rendements, pas sur des prix

Un prix a une tendance et une variance qui grandit avec le temps : il n'est pas **stationnaire**. On modélise donc
des **rendements** ($r_t = \ln P_t - \ln P_{t-1}$), des écarts (spreads), des variations de taux. Un modèle entraîné
sur des prix trouve facilement des corrélations « parfaites » mais trompeuses (*régression fallacieuse*).

### Construire des variables (*features*)

| Type | Exemples |
|---|---|
| Prix et momentum | Rendement sur 1, 3, 12 mois ; distance à la moyenne mobile |
| Valorisation | PER, VE/EBITDA, rendement du dividende |
| Qualité | ROE, marge, endettement |
| Risque | Volatilité réalisée, bêta, volume, fourchette bid-ask |
| Macro | Pente de la courbe, inflation, surprises économiques |
| Données alternatives | Sentiment de presse, images satellites, données de cartes bancaires, trafic web |

On **normalise** souvent les variables en coupe (rang ou score z de chaque action le même jour), pour comparer les
actions entre elles plutôt que dans le temps.

### Les biais qui fabriquent de faux résultats

| Biais | Ce qui se passe | Remède |
|---|---|---|
| **Look-ahead** (anticipation) | On utilise une donnée qui n'était pas connue à la date de décision (résultats publiés plus tard, données révisées) | Dater chaque donnée à sa **date de publication** (*point-in-time*) |
| **Survivant** | On ne garde que les entreprises encore cotées aujourd'hui | Inclure les sociétés disparues, faillites comprises |
| **Fuite de données** (*leakage*) | Une information du test se glisse dans l'entraînement (normalisation calculée sur toute la période, étiquettes qui se chevauchent) | Calculer tout prétraitement **uniquement** sur les données d'entraînement |
| **Snooping** | On teste tant de variantes qu'une finit par marcher par hasard | Limiter les essais, garder un échantillon final jamais regardé |

### Les étiquettes (ce qu'on prédit)

Rendement futur à un horizon fixe, sens du mouvement (hausse/baisse), surperformance par rapport au secteur, ou
encore méthode de la « triple barrière » (prise de bénéfice, stop-loss ou échéance : la première atteinte donne
l'étiquette). Attention : des étiquettes calculées sur des fenêtres qui se **chevauchent** ne sont pas indépendantes.
""",
            "points_cles": [
                "Modéliser des rendements (stationnaires), pas des prix.",
                "Look-ahead, survivant, fuite de données, snooping : les quatre pièges classiques.",
                "Données point-in-time : chaque donnée à sa date de publication.",
                "Prétraitements calculés sur l'entraînement seulement.",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "ml-c3",
            "titre": "3. Les modèles supervisés",
            "contenu": r"""
### Régression linéaire et régularisation

La régression linéaire cherche $\hat y = \beta_0 + \sum_j \beta_j x_j$ en minimisant l'erreur quadratique. Avec
beaucoup de variables corrélées et du bruit, les coefficients deviennent instables : on **régularise**.

$$
\text{Ridge : } \min_\beta \sum_i (y_i - x_i^\top \beta)^2 + \lambda \sum_j \beta_j^2
\qquad
\text{Lasso : } \min_\beta \sum_i (y_i - x_i^\top \beta)^2 + \lambda \sum_j |\beta_j|
$$

- **Ridge** rétrécit tous les coefficients vers zéro (utile quand les variables sont corrélées).
- **Lasso** met certains coefficients **exactement à zéro** : il sélectionne les variables.
- **Elastic net** combine les deux. $\lambda$ se choisit par validation.

### Régression logistique (classification)

Pour prédire une probabilité (défaut, hausse) :

$$
P(y = 1 \mid x) = \sigma(z) = \frac{1}{1 + e^{-z}}, \qquad z = \beta_0 + x^\top \beta
$$

Si $z = 0$, la probabilité vaut $50\,\%$ ; si $z = \ln 3$, elle vaut $75\,\%$. C'est le modèle de référence du
**scoring de crédit** : simple, stable et explicable.

### Arbres et ensembles d'arbres

- **Arbre de décision** : une suite de questions (« volatilité > 30 % ? ») ; lisible mais instable.
- **Forêt aléatoire** (*random forest*) : moyenne de nombreux arbres entraînés sur des échantillons et des variables
  tirés au hasard ; réduit la variance.
- **Gradient boosting** (XGBoost, LightGBM) : des arbres ajoutés un par un, chacun corrigeant les erreurs des
  précédents. Souvent le meilleur choix sur des données tabulaires (notamment en crédit et en sélection d'actions).

### Réseaux de neurones

Couches de combinaisons linéaires suivies de fonctions non linéaires, entraînées par descente de gradient. Très
puissants sur les grandes masses de données non structurées (texte, images, carnets d'ordres), mais gourmands en
données et faciles à surentraîner sur des séries financières courtes.

### Le compromis biais-variance

$$
\mathbb{E}\big[(y - \hat f(x))^2\big] = \underbrace{\text{Biais}^2}_{\text{modèle trop simple}} + \underbrace{\text{Variance}}_{\text{modèle trop sensible aux données}} + \underbrace{\sigma^2}_{\text{bruit irréductible}}
$$

En finance, le bruit irréductible domine : les modèles simples et régularisés gagnent souvent hors échantillon.
""",
            "points_cles": [
                "Ridge rétrécit, Lasso sélectionne (coefficients à zéro).",
                "Logistique : P = 1/(1 + e^(−z)) ; référence du scoring de crédit.",
                "Gradient boosting : souvent le meilleur sur données tabulaires.",
                "Erreur = biais² + variance + bruit ; en finance, le bruit domine.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "ml-c4",
            "titre": "4. Valider un modèle sur des séries temporelles",
            "widget": "surapprentissage",
            "contenu": r"""
### Le surapprentissage (*overfitting*)

Un modèle trop flexible **apprend le bruit** de l'échantillon d'entraînement : il y est excellent, mais échoue sur
de nouvelles données. Le simulateur ci-dessous le montre : quand on augmente le degré d'un polynôme, l'erreur
d'entraînement baisse toujours, l'erreur de test finit par remonter.

### Découper les données dans l'ordre du temps

| Ensemble | Rôle |
|---|---|
| **Entraînement** | Estimer les paramètres du modèle |
| **Validation** | Choisir les hyperparamètres (degré, $\lambda$, profondeur des arbres…) |
| **Test** | Mesurer la performance finale, **une seule fois**, à la fin |

La validation croisée classique (*k-fold*) mélange les dates : on entraîne sur le futur pour prédire le passé, et
les observations voisines (corrélées) se retrouvent des deux côtés. En finance, on utilise plutôt :

- **Walk-forward** (fenêtre glissante ou croissante) : entraîner jusqu'à $t$, tester sur la période suivante, avancer.
- **Purging et embargo** : retirer de l'entraînement les observations dont l'étiquette chevauche la période de test,
  et laisser un « trou » après le test pour éviter les fuites par autocorrélation.

### Tester beaucoup d'idées : le piège des tests multiples

Si l'on teste 20 stratégies sans aucun talent réel au seuil de 5 %, on s'attend à en trouver **une** « significative »
par hasard, et la probabilité d'en trouver au moins une vaut $1 - 0{,}95^{20} \approx 64\,\%$. Remèdes : relever le
seuil (par exemple t-stat $> 3$ plutôt que 2), corriger le Sharpe du nombre d'essais (*deflated Sharpe ratio*),
garder une vraie période hors échantillon.

### Les signes d'un backtest trop beau

- Sharpe très élevé (au-dessus de 3) sur des actifs liquides, sans explication économique.
- Performance qui s'effondre quand on décale le signal d'un jour ou qu'on ajoute des coûts réalistes.
- Paramètres très précis (moyenne mobile de 37 jours exactement) et instables d'une période à l'autre.
""",
            "points_cles": [
                "Erreur d'entraînement ↓ toujours ; erreur de test ↓ puis ↑ : surapprentissage.",
                "Pas de k-fold mélangé : walk-forward, purging, embargo.",
                "20 tests au seuil de 5 % : 64 % de chances d'un faux positif.",
                "Échantillon de test regardé une seule fois.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "ml-c5",
            "titre": "5. Mesurer la performance : des statistiques au P&L",
            "contenu": r"""
### Régression

- **MSE** (erreur quadratique moyenne) et **MAE** (erreur absolue moyenne).
- $R^2 = 1 - \dfrac{SSE}{SST}$ : part de la variance expliquée. Hors échantillon, il peut être **négatif** (le modèle
  fait pire que la moyenne). En prévision de rendements, un $R^2$ de 0,5 à 2 % est déjà réaliste.

### Classification : la matrice de confusion

| | Prédit hausse | Prédit baisse |
|---|---|---|
| **Vraie hausse** | Vrais positifs (TP) | Faux négatifs (FN) |
| **Vraie baisse** | Faux positifs (FP) | Vrais négatifs (TN) |

$$
\text{Précision} = \frac{TP}{TP + FP} \qquad \text{Rappel} = \frac{TP}{TP + FN} \qquad F_1 = \frac{2 \cdot \text{précision} \cdot \text{rappel}}{\text{précision} + \text{rappel}}
$$

Exemple : $TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$. Exactitude $70\,\%$, précision $80\,\%$, rappel $66{,}7\,\%$,
$F_1 \approx 72{,}7\,\%$. L'**AUC** mesure la capacité à classer correctement un positif au-dessus d'un négatif
(0,5 = hasard, 1 = parfait). En détection de fraude, les classes sont très déséquilibrées : l'exactitude ne veut rien
dire (99,9 % en prédisant toujours « pas de fraude »).

### Ce qui compte vraiment : le P&L

- **Espérance par trade** : $p \times \text{gain moyen} - (1 - p) \times \text{perte moyenne}$. Avec $40\,\%$ de
  trades gagnants à $+3$ et $60\,\%$ perdants à $-1$ : $+0{,}6$ par trade. Un taux de réussite faible peut être rentable.
- **Information coefficient (IC)** : corrélation entre les prévisions et les rendements réalisés. La « loi
  fondamentale de la gestion active » donne $IR \approx IC \times \sqrt{\text{nombre de paris indépendants}}$ :
  avec $IC = 0{,}05$ et 400 paris par an, $IR \approx 1$.
- **Coûts et rotation** : un rendement brut de $8\,\%$ avec une rotation de 10 fois par an et $10$ bp de coût par
  transaction devient $8\,\% - 10 \times 0{,}10\,\% = 7\,\%$.
- Sharpe, drawdown maximal, capacité (montant investissable avant que l'impact de marché ne mange le signal).
""",
            "points_cles": [
                "R² hors échantillon peut être négatif ; 1 % peut déjà valoir de l'or.",
                "Précision = TP/(TP+FP) ; rappel = TP/(TP+FN).",
                "Classes déséquilibrées : l'exactitude trompe, regarder précision/rappel/AUC.",
                "IR ≈ IC × √(nombre de paris) ; toujours raisonner après coûts.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "ml-c6",
            "titre": "6. Apprentissage non supervisé : ACP, clustering, anomalies",
            "contenu": r"""
### L'analyse en composantes principales (ACP)

L'ACP cherche les directions qui expliquent le plus de variance dans des données corrélées. Elle diagonalise la
matrice de covariance : chaque **valeur propre** $\lambda_k$ mesure la variance portée par la composante $k$, et la
part expliquée vaut $\lambda_k / \sum_j \lambda_j$.

**L'exemple à connaître : la courbe des taux.** Sur les variations quotidiennes des taux de différentes maturités,
trois composantes expliquent l'essentiel des mouvements (souvent bien plus de 90 %) :

| Composante | Forme | Interprétation |
|---|---|---|
| 1re | Tous les taux bougent dans le même sens | **Niveau** (déplacement parallèle) |
| 2e | Courts et longs en sens opposés | **Pente** (pentification / aplatissement) |
| 3e | Ventre contre ailes | **Courbure** (butterfly) |

Les desks de taux couvrent et pilotent leurs positions sur ces facteurs. Exemple : valeurs propres $8$, $1{,}5$ et
$0{,}5$ → la première composante explique $8 / 10 = 80\,\%$ de la variance.

Sur les actions, la 1re composante ressemble au **marché** ; les suivantes à des secteurs ou des styles.

### Estimer une matrice de covariance

Avec 500 actions, il faut estimer plus de 125 000 covariances : l'estimation brute est très bruitée et les
portefeuilles optimisés deviennent extrêmes. Remèdes : **shrinkage** (Ledoit-Wolf : mélange de la covariance
empirique et d'une cible simple), modèles factoriels, nettoyage des valeurs propres.

### Clustering

Regrouper des actifs qui se comportent de la même façon (k-means, clustering hiérarchique sur les corrélations).
Usages : diversification (une position par groupe), *hierarchical risk parity*, paires candidates pour le pair trading.

### Détection d'anomalies

Isolation forest, autoencodeurs : repérer des transactions frauduleuses, des erreurs de prix, des comportements de
marché inhabituels (abus de marché).
""",
            "points_cles": [
                "ACP : part de variance de la composante k = λₖ / Σλ.",
                "Courbe des taux : niveau, pente, courbure.",
                "Covariance de grande dimension : shrinkage (Ledoit-Wolf).",
                "Clustering : diversification, paires ; anomalies : fraude, abus de marché.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "ml-c7",
            "titre": "7. Applications avancées, limites et entretiens",
            "contenu": r"""
### Texte et grands modèles de langage

- **Sentiment** de dépêches, de réseaux sociaux ou de transcriptions de résultats, transformé en signal.
- **Communication des banques centrales** : mesurer le ton *hawkish* ou *dovish* d'un communiqué.
- Les grands modèles de langage servent à résumer, extraire des données de documents (term sheets, rapports annuels),
  classer des actualités. Risques : hallucinations, données qui ne sont pas *point-in-time*, coût.

### Deep hedging et apprentissage par renforcement

Au lieu de couvrir une option avec le delta d'un modèle, un réseau de neurones apprend directement la stratégie de
couverture qui minimise une mesure de risque **en tenant compte des coûts de transaction** et des contraintes. Même
idée pour l'**exécution optimale** : découper un gros ordre pour minimiser impact et risque.

### Accélérer le pricing

Un réseau entraîné sur des millions de prix produits par un modèle lent (Monte-Carlo, EDP) les reproduit en une
fraction de seconde : utile pour la calibration, les xVA et les stress tests.

### Explicabilité et réglementation

- En crédit, on doit pouvoir **expliquer** un refus : modèles lisibles (logistique, scorecards) ou outils
  d'explication (valeurs de **SHAP**, importance des variables).
- Les banques encadrent le **risque de modèle** : documentation, validation indépendante, suivi des performances.
- En Europe, le règlement sur l'IA (*AI Act*) classe l'évaluation de la solvabilité des personnes comme un usage
  **à haut risque**, avec des obligations renforcées.

### Les limites à garder en tête

Changements de régime, données trop courtes, signaux qui s'effacent quand ils sont connus, corrélations fallacieuses,
coûts sous-estimés. Un bon quant sait dire **pourquoi** un signal devrait marcher (raison économique ou
comportementale), pas seulement **qu'il** a marché dans le passé.

### Questions fréquentes en entretien

1. Comment évitez-vous le surapprentissage d'une stratégie ? (validation walk-forward, régularisation, peu de
   paramètres, coûts, explication économique.)
2. Pourquoi ne pas utiliser une validation croisée classique sur des séries temporelles ?
3. Quelle différence entre Ridge et Lasso ?
4. Votre modèle a 99 % d'exactitude pour détecter la fraude : est-ce bien ?
5. Qu'est-ce qu'un biais d'anticipation ? Donnez un exemple.
6. Que représentent les trois premières composantes d'une ACP de la courbe des taux ?
""",
            "points_cles": [
                "NLP : sentiment, ton des banques centrales, extraction de documents.",
                "Deep hedging : couverture apprise en tenant compte des coûts.",
                "Crédit : explicabilité (SHAP, scorecards), usage à haut risque dans l'AI Act.",
                "Toujours une raison économique derrière un signal.",
            ],
        },
    ],
    "quiz": [
        {"id": "ml-q01", "type": "qcm",
         "question": "Prévoir si une entreprise fera défaut dans l'année à partir de ses ratios financiers est un problème…",
         "choix": ["non supervisé", "de classification supervisée", "de régression supervisée", "d'apprentissage par renforcement"],
         "reponse": 1,
         "explication": "On dispose d'exemples étiquetés (défaut ou non) et la cible est une catégorie."},
        {"id": "ml-q02", "type": "qcm",
         "question": "Pourquoi modélise-t-on des rendements plutôt que des prix ?",
         "choix": ["Les rendements sont plus faciles à télécharger", "Les prix ne sont pas stationnaires : risque de corrélations fallacieuses",
                   "Les prix sont toujours négatifs", "Les rendements n'ont pas de bruit"],
         "reponse": 1,
         "explication": "Deux séries de prix qui montent toutes les deux paraissent liées sans l'être."},
        {"id": "ml-q03", "type": "qcm",
         "question": "Un backtest utilise les résultats trimestriels à la date de fin de trimestre, alors qu'ils sont publiés 6 semaines plus tard. C'est…",
         "choix": ["un biais du survivant", "un biais d'anticipation (look-ahead)", "du surapprentissage", "un problème de normalisation"],
         "reponse": 1,
         "explication": "Il faut dater chaque donnée à sa date de publication (données point-in-time)."},
        {"id": "ml-q04", "type": "qcm",
         "question": "Un univers d'actions qui ne contient que les sociétés encore cotées aujourd'hui crée…",
         "choix": ["un biais du survivant", "un biais d'anticipation", "une fuite d'étiquettes", "aucun biais"],
         "reponse": 0,
         "explication": "Les faillites et radiations disparaissent : la performance passée est surestimée."},
        {"id": "ml-q05", "type": "qcm",
         "question": "Quelle régularisation met certains coefficients exactement à zéro ?",
         "choix": ["Ridge", "Lasso", "Aucune", "Le gradient boosting"],
         "reponse": 1,
         "explication": "La pénalité en valeur absolue du Lasso sélectionne les variables ; Ridge les rétrécit seulement."},
        {"id": "ml-q06", "type": "nombre",
         "question": r"Régression logistique : $z = \ln 3$. Probabilité prédite en % ?",
         "reponse": 75, "tolerance": 0.1,
         "explication": r"$1 / (1 + e^{-\ln 3}) = 1 / (1 + 1/3) = 0{,}75$."},
        {"id": "ml-q07", "type": "qcm",
         "question": "Quand on augmente la complexité d'un modèle, l'erreur sur l'échantillon d'entraînement…",
         "choix": ["remonte toujours", "baisse (ou stagne) toujours", "ne change pas", "devient négative"],
         "reponse": 1,
         "explication": "Un modèle plus flexible colle mieux aux données vues ; c'est l'erreur de test qui finit par remonter."},
        {"id": "ml-q08", "type": "qcm",
         "question": "Pourquoi une validation croisée k-fold mélangée est-elle dangereuse sur des séries financières ?",
         "choix": ["Elle est trop lente", "Elle entraîne sur le futur et laisse des observations corrélées des deux côtés",
                   "Elle exige des données normales", "Elle ne fonctionne qu'avec des arbres"],
         "reponse": 1,
         "explication": "On utilise plutôt le walk-forward, avec purging et embargo."},
        {"id": "ml-q09", "type": "nombre",
         "question": r"On teste 20 stratégies indépendantes, sans talent réel, au seuil de 5 %. Probabilité d'au moins un faux positif, en % (1 décimale) ?",
         "reponse": 64.2, "tolerance": 0.2,
         "explication": r"$1 - 0{,}95^{20} \approx 0{,}642$."},
        {"id": "ml-q10", "type": "nombre",
         "question": r"$TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$. Précision en % ?",
         "reponse": 80, "tolerance": 0.1,
         "explication": r"$40 / (40 + 10) = 80\,\%$."},
        {"id": "ml-q11", "type": "nombre",
         "question": r"Même matrice ($TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$). Rappel en % (1 décimale) ?",
         "reponse": 66.7, "tolerance": 0.1,
         "explication": r"$40 / (40 + 20) \approx 66{,}7\,\%$."},
        {"id": "ml-q12", "type": "qcm",
         "question": "Un modèle de détection de fraude affiche 99,9 % d'exactitude. Que faut-il en penser ?",
         "choix": ["Il est excellent", "Rien sans la précision et le rappel : prédire « jamais de fraude » peut donner le même score",
                   "Il surapprend forcément", "Il faut viser 100 %"],
         "reponse": 1,
         "explication": "Avec 0,1 % de fraudes, l'exactitude ne mesure rien d'utile."},
        {"id": "ml-q13", "type": "nombre",
         "question": r"$SSE = 90$, $SST = 100$. Quel est le $R^2$ ?",
         "reponse": 0.1, "tolerance": 0.001,
         "explication": r"$1 - 90/100 = 0{,}10$."},
        {"id": "ml-q14", "type": "nombre",
         "question": r"40 % de trades gagnants à $+3$, 60 % perdants à $-1$. Espérance par trade ?",
         "reponse": 0.6, "tolerance": 0.001,
         "explication": r"$0{,}4 \times 3 - 0{,}6 \times 1 = 0{,}6$ : rentable malgré un taux de réussite inférieur à 50 %."},
        {"id": "ml-q15", "type": "nombre",
         "question": r"Loi fondamentale : $IC = 0{,}05$, 400 paris indépendants par an. Ratio d'information approximatif ?",
         "reponse": 1, "tolerance": 0.01,
         "explication": r"$0{,}05 \times \sqrt{400} = 0{,}05 \times 20 = 1$."},
        {"id": "ml-q16", "type": "nombre",
         "question": r"Rendement brut $8\,\%$, rotation 10 fois par an, coût de $10$ bp par transaction. Rendement net en % ?",
         "reponse": 7, "tolerance": 0.01,
         "explication": r"Coûts $= 10 \times 0{,}10\,\% = 1\,\%$ : $8 - 1 = 7\,\%$."},
        {"id": "ml-q17", "type": "nombre",
         "question": r"ACP : valeurs propres $8$, $1{,}5$ et $0{,}5$. Part de variance expliquée par la 1re composante, en % ?",
         "reponse": 80, "tolerance": 0.1,
         "explication": r"$8 / (8 + 1{,}5 + 0{,}5) = 80\,\%$."},
        {"id": "ml-q18", "type": "qcm",
         "question": "Dans une ACP des variations de la courbe des taux, que représente en général la 2e composante ?",
         "choix": ["Le niveau", "La pente", "La courbure", "Le spread de crédit"],
         "reponse": 1,
         "explication": "1re : niveau, 2e : pente, 3e : courbure."},
        {"id": "ml-q19", "type": "qcm",
         "question": "Pourquoi applique-t-on un shrinkage (Ledoit-Wolf) à une matrice de covariance de 500 actions ?",
         "choix": ["Pour la rendre plus grande", "L'estimation brute est très bruitée et donne des portefeuilles optimisés extrêmes",
                   "Pour supprimer les corrélations", "C'est imposé par la réglementation"],
         "reponse": 1,
         "explication": "On mélange la covariance empirique avec une cible simple et stable."},
        {"id": "ml-q20", "type": "qcm",
         "question": "Quel est l'avantage principal du deep hedging par rapport au delta hedging d'un modèle ?",
         "choix": ["Il n'a pas besoin de données", "Il apprend une couverture qui tient compte des coûts de transaction et des contraintes",
                   "Il supprime tout risque", "Il est toujours plus simple"],
         "reponse": 1,
         "explication": "Le delta de Black-Scholes suppose un marché sans frictions ; le deep hedging optimise avec les coûts."},
    ],
    "flashcards": [
        {"id": "ml-f01", "recto": "Supervisé / non supervisé / renforcement",
         "verso": "Supervisé : prévoir une cible étiquetée. Non supervisé : trouver une structure. Renforcement : apprendre à décider par récompenses."},
        {"id": "ml-f02", "recto": "Biais d'anticipation (look-ahead)", "verso": "Utiliser une donnée pas encore connue à la date de décision. Remède : données point-in-time."},
        {"id": "ml-f03", "recto": "Biais du survivant", "verso": "N'étudier que les entreprises encore cotées : performance passée surestimée."},
        {"id": "ml-f04", "recto": "Fuite de données (leakage)", "verso": "Une information du test se glisse dans l'entraînement (normalisation globale, étiquettes qui se chevauchent)."},
        {"id": "ml-f05", "recto": "Ridge vs Lasso", "verso": r"Ridge : pénalité $\lambda\sum\beta^2$, rétrécit. Lasso : $\lambda\sum|\beta|$, met des coefficients à zéro."},
        {"id": "ml-f06", "recto": "Régression logistique", "verso": r"$P(y=1) = 1/(1 + e^{-z})$ avec $z = \beta_0 + x^\top\beta$."},
        {"id": "ml-f07", "recto": "Décomposition de l'erreur", "verso": "Biais² + variance + bruit irréductible."},
        {"id": "ml-f08", "recto": "Walk-forward", "verso": "Entraîner jusqu'à t, tester sur la période suivante, avancer : respecte l'ordre du temps."},
        {"id": "ml-f09", "recto": "Purging et embargo", "verso": "Retirer de l'entraînement les étiquettes qui chevauchent le test, et laisser un trou après le test."},
        {"id": "ml-f10", "recto": "Précision et rappel", "verso": "Précision = TP/(TP+FP). Rappel = TP/(TP+FN)."},
        {"id": "ml-f11", "recto": "Loi fondamentale de la gestion active", "verso": r"$IR \approx IC \times \sqrt{\text{nombre de paris}}$"},
        {"id": "ml-f12", "recto": "ACP de la courbe des taux", "verso": "Trois composantes : niveau, pente, courbure (l'essentiel de la variance)."},
        {"id": "ml-f13", "recto": "Shrinkage de Ledoit-Wolf", "verso": "Mélanger covariance empirique et cible simple pour réduire le bruit d'estimation."},
        {"id": "ml-f14", "recto": "Deep hedging", "verso": "Couverture apprise par un réseau de neurones, en tenant compte des coûts et contraintes."},
        {"id": "ml-f15", "recto": "SHAP", "verso": "Méthode d'explication : contribution de chaque variable à une prédiction donnée."},
        {"id": "ml-f16", "recto": "Tests multiples", "verso": r"20 tests au seuil de 5 % sans talent : $1 - 0{,}95^{20} \approx 64\,\%$ de chances d'un faux positif."},
    ],
}
