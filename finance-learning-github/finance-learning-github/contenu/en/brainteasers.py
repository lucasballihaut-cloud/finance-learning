"""Probability and logic brainteasers, with worked solutions."""

NIVEAUX = ["Easy", "Medium", "Hard"]

BRAINTEASERS = [
    {"id": "bt-01", "titre": "Waiting for a 6", "niveau": "Easy",
     "enonce": "You roll a fair die until you get a 6. How many rolls on average?",
     "indice": "The number of rolls follows a geometric distribution.",
     "reponse": "6",
     "solution": r"""
Let $E$ be the expectation. On the first roll, with probability $\tfrac16$ you stop; otherwise you start again
with one roll already used: $E = 1 + \tfrac56 E$, so $E = 6$.
More generally, the expectation of a geometric distribution with parameter $p$ is $1/p$.
"""},
    {"id": "bt-02", "titre": "At least one 6", "niveau": "Easy",
     "enonce": "What is the probability of getting at least one 6 in 4 rolls of a die?",
     "indice": "Use the complementary event.",
     "reponse": "1 − (5/6)⁴ ≈ 51.8%",
     "solution": r"""
$P(\text{no } 6) = (5/6)^4 = 625/1296$, so $P(\text{at least one}) = 671/1296 \approx 0.518$.
"""},
    {"id": "bt-03", "titre": "Reroll or not?", "niveau": "Medium",
     "enonce": "You roll a die and win its value in euros. After the first roll, you may choose to reroll "
               "once (you then keep the second result). What is the value of the game with the optimal strategy?",
     "indice": "Compare each result with the expected value of a roll, 3.5.",
     "reponse": "€4.25",
     "solution": r"""
A new roll is worth $3.5$ on average. So you keep 4, 5 or 6 and reroll 1, 2 or 3.
Value $= \tfrac12 \cdot \tfrac{4+5+6}{3} + \tfrac12 \cdot 3.5 = 2.5 + 1.75 = 4.25$.
With two possible rerolls, apply the same logic backwards (threshold $4.25$ on the first roll).
"""},
    {"id": "bt-04", "titre": "Maximum of two dice", "niveau": "Medium",
     "enonce": "You roll two dice. What is the expected value of the larger of the two results?",
     "indice": "Compute P(max ≤ k), then P(max = k).",
     "reponse": "161/36 ≈ 4.47",
     "solution": r"""
$P(\max \le k) = (k/6)^2$, so $P(\max = k) = \dfrac{k^2 - (k-1)^2}{36} = \dfrac{2k - 1}{36}$.
$\mathbb{E}[\max] = \sum_{k=1}^{6} k \cdot \dfrac{2k-1}{36} = \dfrac{1 + 6 + 15 + 28 + 45 + 66}{36} = \dfrac{161}{36}$.
"""},
    {"id": "bt-05", "titre": "Two heads in a row", "niveau": "Medium",
     "enonce": "You toss a fair coin until you get two heads in a row. How many tosses on average?",
     "indice": "Define states: no head in progress / one head in progress.",
     "reponse": "6",
     "solution": r"""
Let $E_0$ be the expectation from the start and $E_1$ after one head.
$E_0 = 1 + \tfrac12 E_1 + \tfrac12 E_0$ and $E_1 = 1 + \tfrac12 \cdot 0 + \tfrac12 E_0$.
This gives $E_0 = 2 + E_1$ and $E_1 = 1 + E_0/2$, so $E_0 = 6$.
(For "heads then tails", the answer is 4: a failure does not send you all the way back to the start.)
"""},
    {"id": "bt-06", "titre": "Ants on a triangle", "niveau": "Easy",
     "enonce": "Three ants sit at the corners of a triangle. Each picks a direction at random and walks along "
               "a side. What is the probability that none of them collide?",
     "indice": "There is no collision only if they all go the same way round.",
     "reponse": "1/4",
     "solution": r"""
$2^3 = 8$ equally likely choices; only "all clockwise" and "all anticlockwise" avoid collisions: $2/8 = 1/4$.
With $n$ ants on a polygon: $2/2^n$.
"""},
    {"id": "bt-07", "titre": "The clock angle", "niveau": "Easy",
     "enonce": "What is the angle between the hands of a clock at 3:15?",
     "indice": "The hour hand also moves during the quarter of an hour.",
     "reponse": "7.5°",
     "solution": r"""
The minute hand is on the 3, i.e. $90°$. The hour hand moves $0.5°$ per minute: at 3:15 it is at
$90° + 15 \times 0.5° = 97.5°$. The gap is $7.5°$.
"""},
    {"id": "bt-08", "titre": "Stick broken in three", "niveau": "Hard",
     "enonce": "A stick is broken at two points chosen uniformly and independently. "
               "What is the probability that the three pieces form a triangle?",
     "indice": "No piece may be longer than half the stick.",
     "reponse": "1/4",
     "solution": r"""
With a stick of length 1 and two points $X, Y$ uniform on $[0,1]$, a triangle exists if each piece is shorter
than $\tfrac12$. In the square $[0,1]^2$, the favourable region is made of two small triangles of area
$\tfrac18$ each: probability $\tfrac14$.
"""},
    {"id": "bt-09", "titre": "Sum equal to 7", "niveau": "Easy",
     "enonce": "You roll two dice. What is the probability that the sum is 7?",
     "indice": "Count the possible pairs.",
     "reponse": "1/6",
     "solution": r"""
Six pairs out of 36: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, so $6/36 = 1/6$. It is the most likely sum.
"""},
    {"id": "bt-10", "titre": "The 25 horses", "niveau": "Hard",
     "enonce": "25 horses, a track where 5 horses race at a time, no stopwatch. "
               "What is the minimum number of races to find the 3 fastest?",
     "indice": "After 5 group races, race the winners: many horses are eliminated.",
     "reponse": "7",
     "solution": r"""
5 races (one per group), then a 6th between the 5 winners: its winner is the fastest.
Remaining candidates for 2nd and 3rd place: the 2nd and 3rd of the 6th race, the 2nd and 3rd from the winner's
group, and the 2nd from the group of the 6th race's runner-up. That is 5 horses: a 7th race is enough.
"""},
    {"id": "bt-11", "titre": "A fair price for a bet", "niveau": "Medium",
     "enonce": "You toss a coin: heads, you win €10 and the game ends; tails, the potential prize doubles and "
               "you toss again. The game ends at the 3rd toss at the latest (if 3 tails, you win 0). "
               "What is the most you would pay to play, if you are risk-neutral?",
     "indice": "List the scenarios: H, TH, TTH, TTT.",
     "reponse": "€15",
     "solution": r"""
$\mathbb{E} = \tfrac12 \cdot 10 + \tfrac14 \cdot 20 + \tfrac18 \cdot 40 + \tfrac18 \cdot 0 = 5 + 5 + 5 = 15$ €.
With no limit on tosses, the expectation would be infinite (the St Petersburg paradox): yet in practice people
would pay little, which illustrates risk aversion.
"""},
]
