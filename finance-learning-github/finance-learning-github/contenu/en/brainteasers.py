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

# Themes: the first 11 are probability and calculation brainteasers, the rest are logic.
THEMES = ["Probability and maths", "Logic"]
for _b in BRAINTEASERS:
    _b.setdefault("theme", THEMES[0])


def _l(bid, titre, niveau, enonce, indice, reponse, solution):
    return {"id": bid, "titre": titre, "niveau": niveau, "theme": THEMES[1], "enonce": enonce,
            "indice": indice, "reponse": reponse, "solution": solution}


BRAINTEASERS += [
    _l("bt-12", "The two guards", "Medium",
       "Two doors: one leads to freedom, the other to a dead end. In front of each stands a guard. One always tells "
       "the truth, the other always lies, and you do not know which is which. You may ask **one question** to "
       "**one** guard. What do you ask?",
       "Bring both guards into the same question.",
       "\"Which door would the other guard tell me to take?\", then take the other door.",
       r"""
If you ask the truthful guard, he faithfully reports the liar's answer: the wrong door.
If you ask the liar, he distorts the truthful guard's answer: the wrong door again.
Either way you are shown the **wrong** door: just take the other one.
"""),
    _l("bt-13", "Eight balls and a scale", "Easy",
       "Eight balls look identical; one is slightly heavier. With a two-pan balance, what is the minimum number of "
       "weighings needed to find it for sure?",
       "A weighing has three possible outcomes, not two.",
       "2 weighings",
       r"""
Weighing 1: 3 balls against 3. If they balance, the heavy one is among the remaining 2: compare them (weighing 2).
Otherwise it is among the 3 on the heavier pan: compare 2 of them (weighing 2); if they balance, it is the third.
With $k$ weighings you can handle up to $3^k$ balls: $3^2 = 9 \ge 8$.
"""),
    _l("bt-14", "Twelve coins, one fake", "Hard",
       "Twelve coins; one is fake and weighs slightly more **or** slightly less than the others (you do not know "
       "which). With three weighings on a two-pan balance, can you find the fake coin **and** say whether it is "
       "heavier or lighter?",
       "Start with 4 against 4, and reuse coins you know are genuine.",
       "Yes, in 3 weighings.",
       r"""
There are $12 \times 2 = 24$ cases and three weighings give $3^3 = 27$ outcomes: possible, but tight.
Weighing 1: coins 1-4 against 5-8.
- **Balance**: the fake is among 9-12. Weighing 2: 9, 10, 11 against 1, 2, 3 (genuine). Balance: it is 12, which
  you compare with a genuine coin (weighing 3). Imbalance: you now know whether the fake is heavy or light;
  weighing 3: 9 against 10 (balance → 11).
- **Imbalance**, say 1-4 heavier: the fake is a heavy coin among 1-4 or a light coin among 5-8.
  Weighing 2: 1, 2, 5 against 3, 6, genuine. Left heavier: 1 or 2 heavy, or 6 light → weighing 3: 1 against 2.
  Right heavier: 3 heavy or 5 light → weighing 3: 3 against a genuine coin. Balance: 4 heavy, or 7 or 8 light →
  weighing 3: 7 against 8.
"""),
    _l("bt-15", "A hundred prisoners and their hats", "Hard",
       "A hundred prisoners stand in a line; each can see the hats (red or blue) of everyone in front, but not their "
       "own nor those behind. Starting from the back of the line, each says a colour out loud: if it is their own, "
       "they are freed. They may agree on a strategy beforehand. How many can they save for sure?",
       "The first to speak can pass on information about all the hats they can see.",
       "99 for sure (the first has a 50% chance).",
       r"""
The first to speak says "red" if he sees an **even** number of red hats, "blue" otherwise. He has a 50% chance of
being freed. Each following prisoner counts the red hats in front and takes into account the answers already
heard: they deduce the parity of their own hat, hence its colour. The other 99 are saved.
"""),
    _l("bt-16", "Three switches", "Easy",
       "In one room there are three switches; in another, closed room there is a single bulb wired to one of them. "
       "You may only enter the bulb's room once. How do you find which switch controls it?",
       "A bulb gives two pieces of information: its light and its heat.",
       "Turn on switch 1 for a few minutes, turn it off, turn on switch 2, then go in.",
       r"""
Bulb on: it is switch 2. Off but warm: switch 1. Off and cold: switch 3.
The idea to remember in an interview: look for a **hidden dimension** of the information.
"""),
    _l("bt-17", "Measuring 45 minutes", "Medium",
       "You have two ropes that each burn in exactly 1 hour, but unevenly (half a rope does not necessarily burn in "
       "30 minutes). How do you measure exactly 45 minutes?",
       "Lighting a rope at both ends halves its burning time.",
       "Light A at both ends and B at one end; when A is done, light the other end of B.",
       r"""
A, lit at both ends, burns in 30 minutes however uneven it is. At that moment, B has 30 minutes of burning left;
lighting its other end makes it burn out in 15 minutes. Total: $30 + 15 = 45$.
"""),
    _l("bt-18", "Two buckets", "Easy",
       "You have a 3-litre bucket, a 5-litre bucket and a tap. How do you get exactly 4 litres?",
       "Use the small bucket to remove water from the big one.",
       "Fill the 5 L, pour into the 3 L, empty the 3 L, pour the remaining 2 L into it, refill the 5 L, top up the 3 L.",
       r"""
At the last step, only 1 litre fits into the 3 L bucket (it already holds 2 L): $5 - 1 = 4$ litres remain in the
big bucket.
"""),
    _l("bt-19", "The bridge at night", "Medium",
       "Four people must cross a bridge at night. They take 1, 2, 5 and 10 minutes. The bridge holds at most two "
       "people, and the single torch is needed to cross; a pair moves at the slower person's pace. What is the "
       "minimum time for everyone to cross?",
       "Send the two slowest across together.",
       "17 minutes",
       r"""
1 and 2 cross (2), 1 returns (1), 5 and 10 cross (10), 2 returns (2), 1 and 2 cross (2):
$2 + 1 + 10 + 2 + 2 = 17$. The intuitive strategy (1 escorts everyone) gives $10 + 1 + 5 + 1 + 2 = 19$.
"""),
    _l("bt-20", "The wolf, the goat and the cabbage", "Easy",
       "A ferryman must take a wolf, a goat and a cabbage across a river. His boat can only carry one of them with "
       "him. Left alone, the wolf eats the goat and the goat eats the cabbage. How does he do it?",
       "You have to accept taking something back.",
       "Goat, return empty, wolf, return with the goat, cabbage, return empty, goat.",
       r"""
The goat is the only one that cannot be left with anyone: it crosses first and makes an extra round trip so it is
never left alone with the wolf or the cabbage. Seven crossings in total.
"""),
    _l("bt-21", "Socks in the dark", "Easy",
       "A drawer holds 10 black and 10 white socks, mixed up. In the dark, what is the minimum number you must take "
       "to be sure of a matching pair?",
       "Pigeonhole principle: how many colours are there?",
       "3",
       r"""
With 2 socks you might get one black and one white. With 3, at least two must be the same colour (there are only
two colours). To be sure of a **black** pair, you would need 12.
"""),
    _l("bt-22", "Two eggs and a hundred floors", "Hard",
       "You have two identical eggs and a 100-storey building. There is a floor from which an egg breaks when "
       "dropped. What is the minimum number of drops that guarantees finding that floor?",
       "If the first egg breaks, you must test one floor at a time with the second. Balance the worst case.",
       "14",
       r"""
Drop the first egg from floors 14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100 (steps of 14, 13, 12…).
If it breaks, test one by one with the second egg in the previous interval: the total never exceeds 14.
You need the smallest $n$ such that $n + (n-1) + \dots + 1 = \tfrac{n(n+1)}{2} \ge 100$, i.e. $n = 14$ ($105 \ge 100$).
"""),
    _l("bt-23", "Overlapping hands", "Medium",
       "How many times a day (24 hours) are the hour and minute hands of a clock exactly on top of each other?",
       "Between noon and midnight, the minute hand makes 12 turns and the hour hand one.",
       "22",
       r"""
In 12 hours, the minute hand catches the hour hand $12 - 1 = 11$ times (one overlap every $12/11$ h ≈ 1 h 05 min
27 s). Over 24 hours: $2 \times 11 = 22$. There is none between 11:00 and 13:00 apart from noon.
"""),
    _l("bt-24", "The ages of three daughters", "Hard",
       "\"I have three daughters; the product of their ages is 36.\" \"I can't tell.\" \"The sum of their ages is the "
       "number of the house opposite.\" \"I still can't tell.\" \"The eldest plays the piano.\" \"Ah, now I know!\" "
       "What are their ages?",
       "List the triples with product 36 and their sums: one sum appears twice.",
       "2, 2 and 9",
       r"""
Triples with product 36 and their sums: (1,1,36) 38 · (1,2,18) 21 · (1,3,12) 16 · (1,4,9) 14 · (1,6,6) 13 ·
(2,2,9) 13 · (2,3,6) 11 · (3,3,4) 10. The listener sees the house number but still hesitates, so the sum is 13,
the only ambiguous sum. "The eldest" rules out (1,6,6), which would have two eldest twins: it is (2,2,9).
"""),
    _l("bt-25", "Why are manhole covers round?", "Easy",
       "A classic interview question: why are manhole covers almost always round?",
       "Think about what would happen to a square cover if you turned it.",
       "A round cover cannot fall into the hole.",
       r"""
A disc has the same width in every direction: it cannot pass through an opening slightly smaller than itself.
A square cover can fall through diagonally (the diagonal is $\sqrt2 \approx 1.41$ times the side).
Bonus: you can put it back without aligning it, and you can roll it. What is being assessed: the ability to
structure several arguments.
"""),
    _l("bt-26", "The snail in the well", "Easy",
       "A snail is at the bottom of a 10-metre well. Each day it climbs 3 metres, each night it slides back "
       "2 metres. After how many days does it get out?",
       "Careful with the last day: it no longer slides once it is out.",
       "8 days",
       r"""
It gains 1 metre per full day. After 7 days and 7 nights, it is at 7 metres. On day 8, it climbs 3 metres and
reaches 10 metres: it is out before sliding back. The trap answer is 10.
"""),
    _l("bt-27", "The water lily", "Easy",
       "A water lily doubles in size every day and covers the whole pond in 48 days. How many days does it take to "
       "cover half the pond?",
       "Work backwards from the last day.",
       "47 days",
       r"""
The day before it covers the whole pond, it covered exactly half. The trap answer is 24.
This is the intuition of exponential growth: everything happens at the end.
"""),
    _l("bt-28", "The bat and the ball", "Easy",
       "A bat and a ball cost €1.10 together. The bat costs €1 more than the ball. How much does the ball cost?",
       "Check your first answer.",
       "€0.05",
       r"""
If the ball costs $x$, the bat costs $x + 1$ and $2x + 1 = 1.10$, so $x = 0.05$.
The intuitive answer €0.10 would make the bat €1.10 and the total €1.20. What the question tests: checking your
work under pressure.
"""),
    _l("bt-29", "The five pirates", "Hard",
       "Five pirates ranked by seniority (A the most senior … E) share 100 gold coins. The most senior proposes a "
       "split; everyone votes, including him. If **at least half** approve, the split is carried out; otherwise he is "
       "thrown overboard and the next one proposes. Each pirate wants first to survive, then to maximise his gold, and "
       "at equal gain prefers to see a colleague thrown overboard. What does A propose?",
       "Start from the end: what happens if only D and E are left?",
       "A: 98, B: 0, C: 1, D: 0, E: 1",
       r"""
- **D and E**: D proposes 100 for himself, 0 for E; his own vote is half: accepted.
- **C, D, E**: C needs one more vote. E would get nothing without him: 1 coin is enough → (99, 0, 1).
- **B, C, D, E**: B needs one more vote. D would get nothing: 1 coin → (99, 0, 1, 0).
- **A to E**: A needs two more votes. C and E would get nothing: 1 coin each → (98, 0, 1, 0, 1).
This is **backward induction**, just like pricing an American option in a tree.
"""),
    _l("bt-30", "Three mislabelled boxes", "Medium",
       "Three boxes: \"Apples\", \"Oranges\" and \"Mixed\". Every label is wrong. You may take a single fruit from a "
       "single box, without looking inside. How do you relabel all three boxes correctly?",
       "Only one box gives unambiguous information.",
       "Take a fruit from the \"Mixed\" box.",
       r"""
The "Mixed" box is not mixed: it only contains the fruit you drew, say apples. The "Oranges" box contains neither
oranges (wrong label) nor apples (already assigned): it is the mixed box. So the "Apples" box contains the oranges.
"""),
    _l("bt-31", "Knights and knaves", "Medium",
       "On an island, knights always tell the truth and knaves always lie. A says: \"B and I are both knaves.\" "
       "What are A and B?",
       "Assume A is a knight and look for a contradiction.",
       "A is a knave, B is a knight.",
       r"""
If A were a knight, his statement would be true, so he would be a knave: a contradiction. So A is a knave and his
statement is false: they are not both knaves. Since A is one, B is a knight.
"""),
    _l("bt-32", "Coins in the dark", "Medium",
       "On a table there are 100 coins, exactly 10 of them tails up. You are in the dark and cannot feel which side "
       "is up. How do you make two piles with the same number of tails?",
       "You are allowed to flip coins.",
       "Take any 10 coins to form a pile, then flip all of them.",
       r"""
If the pile of 10 contains $k$ tails, the other pile contains $10 - k$. Flipping all 10 coins turns the small
pile into $10 - k$ tails: both piles have the same number.
"""),
]
