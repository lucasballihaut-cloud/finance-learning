"""Brainteasers de probabilités et de logique, avec solutions rédigées."""

NIVEAUX = ["Facile", "Moyen", "Difficile"]

BRAINTEASERS = [
    {"id": "bt-01", "titre": "Attendre le 6", "niveau": "Facile",
     "enonce": "On lance un dé équilibré jusqu'à obtenir un 6. Combien de lancers en moyenne ?",
     "indice": "Le nombre de lancers suit une loi géométrique.",
     "reponse": "6",
     "solution": r"""
Notons $E$ l'espérance. Au premier lancer, avec probabilité $\tfrac16$ on s'arrête, sinon on
recommence avec un lancer déjà consommé : $E = 1 + \tfrac56 E$, donc $E = 6$.
Plus généralement, l'espérance d'une loi géométrique de paramètre $p$ vaut $1/p$.
"""},
    {"id": "bt-02", "titre": "Au moins un 6", "niveau": "Facile",
     "enonce": "Quelle est la probabilité d'obtenir au moins un 6 en 4 lancers de dé ?",
     "indice": "Passer par l'événement contraire.",
     "reponse": "1 − (5/6)⁴ ≈ 51,8 %",
     "solution": r"""
$P(\text{aucun } 6) = (5/6)^4 = 625/1296$, donc $P(\text{au moins un}) = 671/1296 \approx 0{,}518$.
"""},
    {"id": "bt-03", "titre": "Relancer ou pas ?", "niveau": "Moyen",
     "enonce": "Vous lancez un dé et gagnez sa valeur en euros. Après le premier lancer, vous pouvez "
               "choisir de relancer une seule fois (vous gardez alors le second résultat). "
               "Quelle est la valeur du jeu avec la stratégie optimale ?",
     "indice": "Comparer chaque résultat à l'espérance d'un lancer, 3,5.",
     "reponse": "4,25 €",
     "solution": r"""
Un nouveau lancer vaut $3{,}5$ en espérance. On garde donc 4, 5 ou 6 et on relance 1, 2 ou 3.
Valeur $= \tfrac12 \cdot \tfrac{4+5+6}{3} + \tfrac12 \cdot 3{,}5 = 2{,}5 + 1{,}75 = 4{,}25$.
Avec deux relances possibles, on applique la même logique à rebours (seuil $4{,}25$ au premier lancer).
"""},
    {"id": "bt-04", "titre": "Maximum de deux dés", "niveau": "Moyen",
     "enonce": "On lance deux dés. Quelle est l'espérance du plus grand des deux résultats ?",
     "indice": "Calculer P(max ≤ k) puis P(max = k).",
     "reponse": "161/36 ≈ 4,47",
     "solution": r"""
$P(\max \le k) = (k/6)^2$, donc $P(\max = k) = \dfrac{k^2 - (k-1)^2}{36} = \dfrac{2k - 1}{36}$.
$\mathbb{E}[\max] = \sum_{k=1}^{6} k \cdot \dfrac{2k-1}{36} = \dfrac{1 + 6 + 15 + 28 + 45 + 66}{36} = \dfrac{161}{36}$.
"""},
    {"id": "bt-05", "titre": "Deux faces de suite", "niveau": "Moyen",
     "enonce": "On lance une pièce équilibrée jusqu'à obtenir deux « face » consécutifs. "
               "Combien de lancers en moyenne ?",
     "indice": "Définir des états : aucun face en cours / un face en cours.",
     "reponse": "6",
     "solution": r"""
Soit $E_0$ l'espérance depuis le départ et $E_1$ après un face.
$E_0 = 1 + \tfrac12 E_1 + \tfrac12 E_0$ et $E_1 = 1 + \tfrac12 \cdot 0 + \tfrac12 E_0$.
On obtient $E_0 = 2 + E_1$ et $E_1 = 1 + E_0/2$, donc $E_0 = 6$.
(Pour « face puis pile », la réponse est 4 : un échec ne fait pas tout recommencer.)
"""},
    {"id": "bt-06", "titre": "Les fourmis du triangle", "niveau": "Facile",
     "enonce": "Trois fourmis sont aux sommets d'un triangle. Chacune choisit au hasard une direction "
               "et longe un côté. Quelle est la probabilité qu'aucune ne croise une autre ?",
     "indice": "Il n'y a pas de collision seulement si toutes tournent dans le même sens.",
     "reponse": "1/4",
     "solution": r"""
$2^3 = 8$ choix équiprobables ; seuls « toutes dans le sens horaire » et « toutes dans le sens
antihoraire » évitent les collisions : $2/8 = 1/4$. Avec $n$ fourmis sur un polygone : $2/2^n$.
"""},
    {"id": "bt-07", "titre": "L'angle de l'horloge", "niveau": "Facile",
     "enonce": "Quel est l'angle entre les aiguilles d'une horloge à 3 h 15 ?",
     "indice": "L'aiguille des heures avance aussi pendant le quart d'heure.",
     "reponse": "7,5°",
     "solution": r"""
L'aiguille des minutes est sur le 3, soit $90°$. L'aiguille des heures avance de $0{,}5°$ par minute :
à 3 h 15 elle est à $90° + 15 \times 0{,}5° = 97{,}5°$. L'écart vaut $7{,}5°$.
"""},
    {"id": "bt-08", "titre": "Bâton cassé en trois", "niveau": "Difficile",
     "enonce": "On casse un bâton en deux points choisis uniformément et indépendamment. "
               "Quelle est la probabilité que les trois morceaux forment un triangle ?",
     "indice": "Il faut qu'aucun morceau ne dépasse la moitié du bâton.",
     "reponse": "1/4",
     "solution": r"""
Avec un bâton de longueur 1 et deux points $X, Y$ uniformes sur $[0,1]$, un triangle existe si
chaque morceau mesure moins de $\tfrac12$. Dans le carré $[0,1]^2$, la zone favorable est formée de
deux petits triangles d'aire $\tfrac18$ chacun : probabilité $\tfrac14$.
"""},
    {"id": "bt-09", "titre": "Somme égale à 7", "niveau": "Facile",
     "enonce": "On lance deux dés. Quelle est la probabilité que la somme fasse 7 ?",
     "indice": "Compter les couples possibles.",
     "reponse": "1/6",
     "solution": r"""
Six couples sur 36 : $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, donc $6/36 = 1/6$. C'est la
somme la plus probable.
"""},
    {"id": "bt-10", "titre": "Les 25 chevaux", "niveau": "Difficile",
     "enonce": "25 chevaux, une piste où courent 5 chevaux à la fois, pas de chronomètre. "
               "Combien de courses au minimum pour trouver les 3 plus rapides ?",
     "indice": "Après 5 courses de groupes, faire courir les gagnants : beaucoup de chevaux sont éliminés.",
     "reponse": "7",
     "solution": r"""
5 courses (une par groupe), puis une 6e entre les 5 gagnants : son vainqueur est le plus rapide.
Candidats restants pour les places 2 et 3 : le 2e et le 3e de la 6e course, le 2e et le 3e du groupe
du vainqueur, et le 2e du groupe du deuxième de la 6e course. Soit 5 chevaux : une 7e course suffit.
"""},
    {"id": "bt-11", "titre": "Un pari à prix juste", "niveau": "Moyen",
     "enonce": "On lance une pièce : face, vous gagnez 10 € et le jeu s'arrête ; pile, le gain potentiel "
               "double et on relance. Le jeu s'arrête au plus tard au 3e lancer (si 3 piles, vous gagnez 0). "
               "Combien paieriez-vous au maximum pour jouer, si vous êtes neutre au risque ?",
     "indice": "Lister les scénarios : F, PF, PPF, PPP.",
     "reponse": "15 €",
     "solution": r"""
$\mathbb{E} = \tfrac12 \cdot 10 + \tfrac14 \cdot 20 + \tfrac18 \cdot 40 + \tfrac18 \cdot 0 = 5 + 5 + 5 = 15$ €.
Sans limite de lancers, l'espérance serait infinie (paradoxe de Saint-Pétersbourg) : on
paierait pourtant peu en pratique, ce qui illustre l'aversion au risque.
"""},
]

# Thèmes : les 11 premiers sont des brainteasers de probabilités et de calcul, la suite de logique.
THEMES = ["Probabilités et calcul", "Logique"]
for _b in BRAINTEASERS:
    _b.setdefault("theme", THEMES[0])


def _l(bid, titre, niveau, enonce, indice, reponse, solution):
    return {"id": bid, "titre": titre, "niveau": niveau, "theme": THEMES[1], "enonce": enonce,
            "indice": indice, "reponse": reponse, "solution": solution}


BRAINTEASERS += [
    _l("bt-12", "Les deux gardiens", "Moyen",
       "Deux portes : l'une mène à la liberté, l'autre à une impasse. Devant chacune, un gardien. L'un dit toujours "
       "la vérité, l'autre ment toujours, et vous ne savez pas lequel est lequel. Vous pouvez poser **une seule "
       "question** à **un seul** gardien. Laquelle ?",
       "Faites intervenir les deux gardiens dans la même question.",
       "« Quelle porte l'autre gardien me dirait-il de prendre ? », puis prendre l'autre porte.",
       r"""
Si vous interrogez le gardien sincère, il rapporte fidèlement la réponse du menteur : la mauvaise porte.
Si vous interrogez le menteur, il déforme la réponse du sincère : encore la mauvaise porte.
Dans les deux cas on vous indique la **mauvaise** porte : il suffit de prendre l'autre.
"""),
    _l("bt-13", "Huit billes et une balance", "Facile",
       "Huit billes identiques en apparence ; l'une est un peu plus lourde. Avec une balance à deux plateaux, "
       "combien de pesées faut-il au minimum pour la trouver à coup sûr ?",
       "Une pesée a trois issues possibles, pas deux.",
       "2 pesées",
       r"""
Pesée 1 : 3 billes contre 3. Si équilibre, la lourde est parmi les 2 restantes : on les compare (pesée 2).
Sinon, elle est parmi les 3 du plateau le plus lourd : on en compare 2 (pesée 2) ; en cas d'équilibre, c'est la
troisième. Avec $k$ pesées, on départage jusqu'à $3^k$ billes : $3^2 = 9 \ge 8$.
"""),
    _l("bt-14", "Douze pièces, une fausse", "Difficile",
       "Douze pièces ; l'une est fausse et pèse un peu plus **ou** un peu moins que les autres (on ne sait pas). "
       "En trois pesées sur une balance à deux plateaux, peut-on trouver la fausse pièce **et** dire si elle est "
       "plus lourde ou plus légère ?",
       "Commencez par 4 contre 4, et réutilisez des pièces dont vous savez qu'elles sont bonnes.",
       "Oui, en 3 pesées.",
       r"""
Il y a $12 \times 2 = 24$ cas et trois pesées donnent $3^3 = 27$ issues : c'est possible, mais serré.
Pesée 1 : pièces 1-4 contre 5-8.
- **Équilibre** : la fausse est parmi 9-12. Pesée 2 : 9, 10, 11 contre 1, 2, 3 (bonnes). Équilibre : c'est 12,
  qu'on compare à une bonne pièce (pesée 3). Déséquilibre : on sait si la fausse est lourde ou légère ; pesée 3 :
  9 contre 10 (équilibre → 11).
- **Déséquilibre**, disons 1-4 plus lourd : la fausse est une lourde parmi 1-4 ou une légère parmi 5-8.
  Pesée 2 : 1, 2, 5 contre 3, 6, bonne. Si le côté gauche est plus lourd : 1 ou 2 lourde, ou 6 légère → pesée 3 :
  1 contre 2. Si le côté droit est plus lourd : 3 lourde ou 5 légère → pesée 3 : 3 contre une bonne. Équilibre :
  4 lourde, ou 7 ou 8 légère → pesée 3 : 7 contre 8.
"""),
    _l("bt-15", "Cent prisonniers et leurs chapeaux", "Difficile",
       "Cent prisonniers sont alignés en file, chacun voit les chapeaux (rouges ou bleus) de tous ceux placés devant "
       "lui, mais pas le sien ni ceux de derrière. En partant du dernier de la file, chacun dit à voix haute une "
       "couleur : s'il annonce la sienne, il est libéré. Ils peuvent convenir d'une stratégie à l'avance. Combien "
       "peuvent-ils sauver à coup sûr ?",
       "Le premier à parler peut transmettre une information sur l'ensemble des chapeaux qu'il voit.",
       "99 à coup sûr (le premier a une chance sur deux).",
       r"""
Le premier à parler annonce « rouge » s'il voit un nombre **pair** de chapeaux rouges, « bleu » sinon. Il a une
chance sur deux d'être libéré. Chaque suivant compte les rouges devant lui et tient compte des réponses déjà
entendues : il en déduit la parité de son propre chapeau, donc sa couleur. Les 99 autres sont sauvés.
"""),
    _l("bt-16", "Trois interrupteurs", "Facile",
       "Dans une pièce, trois interrupteurs ; dans une autre pièce fermée, une seule ampoule reliée à l'un d'eux. "
       "Vous ne pouvez entrer qu'une fois dans la pièce de l'ampoule. Comment savoir quel interrupteur la commande ?",
       "Une ampoule donne deux informations : sa lumière et sa chaleur.",
       "Allumer le 1 quelques minutes, l'éteindre, allumer le 2, puis entrer.",
       r"""
Ampoule allumée : c'est le 2. Éteinte mais chaude : c'est le 1. Éteinte et froide : c'est le 3.
L'idée à retenir en entretien : chercher une **dimension cachée** de l'information.
"""),
    _l("bt-17", "Mesurer 45 minutes", "Moyen",
       "Vous avez deux cordes qui brûlent chacune en exactement 1 heure, mais de façon irrégulière (la moitié de la "
       "corde ne brûle pas forcément en 30 minutes). Comment mesurer exactement 45 minutes ?",
       "Allumer une corde par les deux bouts divise son temps par deux.",
       "Allumer A par les deux bouts et B par un bout ; quand A finit, allumer l'autre bout de B.",
       r"""
A, allumée aux deux bouts, brûle en 30 minutes quelle que soit son irrégularité. À ce moment, il reste à B
30 minutes de combustion ; en allumant son second bout, elle se consume en 15 minutes. Total : $30 + 15 = 45$.
"""),
    _l("bt-18", "Deux seaux", "Facile",
       "Vous disposez d'un seau de 3 litres, d'un seau de 5 litres et d'un robinet. Comment obtenir exactement "
       "4 litres ?",
       "Utilisez le petit seau pour retirer de l'eau du grand.",
       "Remplir le 5 L, verser dans le 3 L, vider le 3 L, y verser les 2 L restants, remplir le 5 L, compléter le 3 L.",
       r"""
Après la dernière étape, on n'a pu verser qu'1 litre dans le seau de 3 L (il contenait déjà 2 L) :
il reste $5 - 1 = 4$ litres dans le grand seau.
"""),
    _l("bt-19", "Le pont dans la nuit", "Moyen",
       "Quatre personnes doivent traverser un pont la nuit. Elles mettent 1, 2, 5 et 10 minutes. Le pont supporte "
       "deux personnes au plus, et il faut l'unique lampe pour traverser ; à deux, on avance au rythme du plus lent. "
       "Quel est le temps minimal pour que tous traversent ?",
       "Faites traverser les deux plus lents ensemble.",
       "17 minutes",
       r"""
1 et 2 traversent (2), 1 revient (1), 5 et 10 traversent (10), 2 revient (2), 1 et 2 traversent (2) :
$2 + 1 + 10 + 2 + 2 = 17$. La stratégie intuitive (1 accompagne chacun) donne $10 + 1 + 5 + 1 + 2 = 19$.
"""),
    _l("bt-20", "Le loup, la chèvre et le chou", "Facile",
       "Un passeur doit faire traverser une rivière à un loup, une chèvre et un chou. Sa barque ne peut porter qu'un "
       "seul des trois avec lui. Seuls, le loup mange la chèvre et la chèvre mange le chou. Comment faire ?",
       "Il faut accepter de ramener quelque chose en arrière.",
       "Chèvre, retour à vide, loup, retour avec la chèvre, chou, retour à vide, chèvre.",
       r"""
La chèvre est la seule à ne pouvoir rester avec personne : elle traverse en premier et fait un aller-retour
supplémentaire pour ne jamais être laissée seule avec le loup ou avec le chou. Sept traversées au total.
"""),
    _l("bt-21", "Les chaussettes dans le noir", "Facile",
       "Un tiroir contient 10 chaussettes noires et 10 blanches, mélangées. Dans le noir, combien faut-il en prendre "
       "au minimum pour être sûr d'avoir une paire de la même couleur ?",
       "Principe des tiroirs : combien de couleurs y a-t-il ?",
       "3",
       r"""
Avec 2 chaussettes, on peut avoir une noire et une blanche. Avec 3, deux au moins sont forcément de la même
couleur (il n'y a que deux couleurs). Pour être sûr d'avoir une paire **noire**, il en faudrait 12.
"""),
    _l("bt-22", "Deux œufs et cent étages", "Difficile",
       "Vous avez deux œufs identiques et un immeuble de 100 étages. Il existe un étage à partir duquel un œuf se "
       "casse en tombant. Quel est le nombre minimal de lâchers qui garantit de trouver cet étage ?",
       "Si le premier œuf casse, il faut tester un par un avec le second. Équilibrez le pire cas.",
       "14",
       r"""
On lâche le premier œuf aux étages 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100 (sauts de 14, 13, 12…).
S'il casse, on teste un par un avec le second dans l'intervalle précédent : le total ne dépasse jamais 14.
Il faut le plus petit $n$ tel que $n + (n-1) + \dots + 1 = \tfrac{n(n+1)}{2} \ge 100$, soit $n = 14$ ($105 \ge 100$).
"""),
    _l("bt-23", "Les aiguilles superposées", "Moyen",
       "Combien de fois par jour (24 heures) les aiguilles des heures et des minutes d'une horloge sont-elles "
       "exactement superposées ?",
       "Entre midi et minuit, la grande aiguille fait 12 tours et la petite un seul.",
       "22",
       r"""
En 12 heures, la grande aiguille rattrape la petite $12 - 1 = 11$ fois (une superposition toutes les
$12/11$ h ≈ 1 h 05 min 27 s). Sur 24 heures : $2 \times 11 = 22$. Il n'y en a pas entre 11 h et 13 h,
à part celle de midi.
"""),
    _l("bt-24", "L'âge des trois filles", "Difficile",
       "« J'ai trois filles ; le produit de leurs âges vaut 36. » « Je ne peux pas deviner. » « La somme de leurs âges "
       "est le numéro de la maison d'en face. » « Je ne peux toujours pas. » « L'aînée joue du piano. » « Ah, alors je "
       "sais ! » Quels sont les âges ?",
       "Listez les triplets de produit 36 et leurs sommes : une somme apparaît deux fois.",
       "2, 2 et 9 ans",
       r"""
Triplets de produit 36 et leurs sommes : (1,1,36) 38 · (1,2,18) 21 · (1,3,12) 16 · (1,4,9) 14 · (1,6,6) 13 ·
(2,2,9) 13 · (2,3,6) 11 · (3,3,4) 10. L'interlocuteur voit le numéro mais hésite encore : la somme est donc 13,
seule somme ambiguë. « L'aînée » exclut (1,6,6), où il y aurait deux aînées jumelles : c'est (2,2,9).
"""),
    _l("bt-25", "Pourquoi les plaques d'égout sont-elles rondes ?", "Facile",
       "Question classique d'entretien : pourquoi les plaques d'égout sont-elles presque toujours rondes ?",
       "Pensez à ce qui arriverait à une plaque carrée qu'on tourne.",
       "Une plaque ronde ne peut pas tomber dans le trou.",
       r"""
Un disque a la même largeur dans toutes les directions : il ne peut passer par une ouverture légèrement plus
petite. Une plaque carrée, elle, passe en diagonale (la diagonale vaut $\sqrt2 \approx 1{,}41$ fois le côté).
Bonus : on la pose sans l'orienter et on peut la faire rouler. Ce qui est évalué : la capacité à structurer
plusieurs arguments.
"""),
    _l("bt-26", "L'escargot dans le puits", "Facile",
       "Un escargot est au fond d'un puits de 10 mètres. Chaque jour il monte de 3 mètres, chaque nuit il glisse de "
       "2 mètres. Au bout de combien de jours sort-il ?",
       "Attention au dernier jour : il ne glisse plus une fois sorti.",
       "8 jours",
       r"""
Il gagne 1 mètre par jour complet. Après 7 jours et 7 nuits, il est à 7 mètres. Le 8e jour, il monte de
3 mètres et atteint 10 mètres : il est sorti avant de glisser. La réponse piège est 10.
"""),
    _l("bt-27", "Le nénuphar", "Facile",
       "Un nénuphar double de surface chaque jour et couvre tout l'étang en 48 jours. En combien de jours "
       "couvre-t-il la moitié de l'étang ?",
       "Raisonnez à rebours depuis le dernier jour.",
       "47 jours",
       r"""
La veille du jour où il couvre tout l'étang, il en couvrait exactement la moitié. La réponse piège est 24.
C'est l'intuition de la croissance exponentielle : tout se joue à la fin.
"""),
    _l("bt-28", "La batte et la balle", "Facile",
       "Une batte et une balle coûtent 1,10 € ensemble. La batte coûte 1 € de plus que la balle. Combien coûte la "
       "balle ?",
       "Vérifiez votre première réponse.",
       "0,05 €",
       r"""
Si la balle coûte $x$, la batte coûte $x + 1$ et $2x + 1 = 1{,}10$, donc $x = 0{,}05$.
La réponse intuitive 0,10 € donnerait une batte à 1,10 € et un total de 1,20 €. Ce que teste la question :
vérifier sous pression.
"""),
    _l("bt-29", "Les cinq pirates", "Difficile",
       "Cinq pirates rangés par ancienneté (A le plus ancien … E) se partagent 100 pièces d'or. Le plus ancien "
       "propose un partage ; tous votent, lui compris. Si **au moins la moitié** approuve, le partage est appliqué ; "
       "sinon il est jeté par-dessus bord et le suivant propose. Chaque pirate veut d'abord survivre, puis maximiser "
       "son or, et préfère voir un collègue jeté à l'eau à gain égal. Que propose A ?",
       "Partez de la fin : que se passe-t-il s'il ne reste que D et E ?",
       "A : 98, B : 0, C : 1, D : 0, E : 1",
       r"""
- **D et E** : D propose 100 pour lui, 0 pour E ; sa propre voix fait la moitié : accepté.
- **C, D, E** : C a besoin d'une voix de plus. E n'aurait rien sans lui : 1 pièce suffit → (99, 0, 1).
- **B, C, D, E** : B a besoin d'une voix de plus. D n'aurait rien : 1 pièce → (99, 0, 1, 0).
- **A à E** : A a besoin de deux voix de plus. C et E n'auraient rien : 1 pièce chacun → (98, 0, 1, 0, 1).
C'est de l'**induction à rebours**, comme pour pricer une option américaine dans un arbre.
"""),
    _l("bt-30", "Les trois boîtes mal étiquetées", "Moyen",
       "Trois boîtes : « Pommes », « Oranges » et « Mélange ». Toutes les étiquettes sont fausses. Vous pouvez tirer "
       "un seul fruit d'une seule boîte, sans regarder dedans. Comment rétiqueter correctement les trois boîtes ?",
       "Une seule boîte donne une information sans ambiguïté.",
       "Tirer un fruit de la boîte « Mélange ».",
       r"""
La boîte « Mélange » ne contient pas un mélange : elle contient uniquement le fruit tiré, disons des pommes.
La boîte « Oranges » ne contient ni des oranges (étiquette fausse) ni des pommes (déjà attribuées) : c'est le
mélange. La boîte « Pommes » contient donc les oranges.
"""),
    _l("bt-31", "Chevaliers et fripons", "Moyen",
       "Sur une île, les chevaliers disent toujours la vérité et les fripons mentent toujours. A déclare : « Nous "
       "sommes deux fripons, B et moi. » Que sont A et B ?",
       "Supposez que A est chevalier et cherchez une contradiction.",
       "A est un fripon, B est un chevalier.",
       r"""
Si A était chevalier, sa phrase serait vraie, donc il serait fripon : contradiction. A est donc fripon et sa
phrase est fausse : ils ne sont pas tous les deux fripons. Comme A l'est, B est chevalier.
"""),
    _l("bt-32", "Les pièces dans le noir", "Moyen",
       "Sur une table, 100 pièces, dont exactement 10 côté pile. Vous êtes dans le noir et ne pouvez pas sentir le "
       "côté d'une pièce. Comment faire deux tas contenant le même nombre de piles ?",
       "Vous avez le droit de retourner des pièces.",
       "Prendre 10 pièces au hasard pour former un tas, puis les retourner toutes.",
       r"""
Si le tas de 10 contient $k$ piles, l'autre tas en contient $10 - k$. En retournant les 10 pièces, le petit tas
passe à $10 - k$ piles : les deux tas en ont autant.
"""),
]
