"""Module: Machine learning for finance."""

MODULE = {
    "id": "ml",
    "titre": "Machine learning for finance",
    "icone": "🤖",
    "statut": "complet",
    "resume": "Supervised and unsupervised learning, financial data and its pitfalls, time-series validation, "
              "overfitting, metrics, PCA of the yield curve, NLP, deep hedging, limitations and interviews.",
    "chapitres": [
        # ------------------------------------------------------------------ 1
        {
            "id": "ml-c1",
            "titre": "1. Overview: what machine learning does in finance",
            "contenu": r"""
**Machine learning** covers methods that **learn a relationship from data** rather than being given it as a
formula. There are three families:

| Family | How it works | Examples in finance |
|---|---|---|
| **Supervised** | Learn $y = f(x)$ from labelled examples | Forecast a return (regression), a credit default or a market's direction (classification) |
| **Unsupervised** | Find structure without labels | PCA of the yield curve, grouping stocks that move together, anomaly detection |
| **Reinforcement** | Learn a policy through trial and reward | Optimal execution of a large order, dynamic hedging (*deep hedging*), market making |

### Main uses

- **Quantitative investing**: combining hundreds of signals (*features*) to rank stocks.
- **Credit**: borrower scoring, probability of default, fraud detection.
- **Trading and execution**: liquidity forecasting, execution algorithms, regime detection.
- **Text** (NLP): analysing news, earnings call transcripts, central bank statements.
- **Pricing and risk**: fast approximation of heavy pricing models, calibration, xVA calculations.
- **Operations and compliance**: reconciliations, suspicious transaction detection, document reading.

### Machine learning and econometrics

Classical econometrics seeks to **explain** (interpretable coefficients, statistical tests). Machine learning first
seeks to **predict** out of sample, even with less readable models. In finance, the two are often combined: a
predictive model must stay **understandable**, robust and justifiable to risk managers and regulators.

### Why it is harder in finance than elsewhere

1. **Very weak signal**: a daily return is mostly noise; an $R^2$ of 1% can already be valuable.
2. **Non-stationarity**: relationships change (regimes, regulation, participant behaviour).
3. **Few independent data points**: 20 years of daily data is only ~5,000 points, and highly correlated.
4. **Competition**: a signal that is discovered and exploited eventually disappears.
5. **Costs**: an accurate model that trades too much loses its edge to fees.
""",
            "points_cles": [
                "Supervised (predict), unsupervised (structure), reinforcement (decide).",
                "Uses: quant investing, credit, execution, NLP, pricing, compliance.",
                "Finance = weak signal, non-stationarity, few independent data points.",
            ],
        },
        # ------------------------------------------------------------------ 2
        {
            "id": "ml-c2",
            "titre": "2. Financial data and its pitfalls",
            "contenu": r"""
### Work with returns, not prices

A price has a trend and a variance that grows over time: it is not **stationary**. So we model **returns**
($r_t = \ln P_t - \ln P_{t-1}$), spreads and changes in rates. A model trained on prices easily finds "perfect" but
misleading correlations (*spurious regression*).

### Building features

| Type | Examples |
|---|---|
| Price and momentum | 1-, 3-, 12-month return; distance to the moving average |
| Valuation | P/E, EV/EBITDA, dividend yield |
| Quality | ROE, margin, leverage |
| Risk | Realised volatility, beta, volume, bid-ask spread |
| Macro | Curve slope, inflation, economic surprises |
| Alternative data | News sentiment, satellite images, card spending data, web traffic |

Features are often **normalised cross-sectionally** (rank or z-score of each stock on the same day), to compare
stocks with each other rather than over time.

### Biases that create false results

| Bias | What happens | Fix |
|---|---|---|
| **Look-ahead** | Using data that was not known at the decision date (results published later, revised data) | Date each data point at its **publication date** (*point-in-time*) |
| **Survivorship** | Keeping only companies still listed today | Include delisted companies, bankruptcies included |
| **Leakage** | Information from the test set leaks into training (normalisation computed over the whole period, overlapping labels) | Compute any preprocessing **only** on the training data |
| **Snooping** | Testing so many variants that one ends up working by chance | Limit trials, keep a final sample that is never looked at |

### Labels (what you predict)

Future return at a fixed horizon, direction (up/down), outperformance versus the sector, or the "triple barrier"
method (take-profit, stop-loss or expiry: the first one hit gives the label). Careful: labels computed over
**overlapping** windows are not independent.
""",
            "points_cles": [
                "Model returns (stationary), not prices.",
                "Look-ahead, survivorship, leakage, snooping: the four classic pitfalls.",
                "Point-in-time data: each data point at its publication date.",
                "Preprocessing computed on the training set only.",
            ],
        },
        # ------------------------------------------------------------------ 3
        {
            "id": "ml-c3",
            "titre": "3. Supervised models",
            "contenu": r"""
### Linear regression and regularisation

Linear regression looks for $\hat y = \beta_0 + \sum_j \beta_j x_j$ by minimising the squared error. With many
correlated features and noise, the coefficients become unstable: we **regularise**.

$$
\text{Ridge: } \min_\beta \sum_i (y_i - x_i^\top \beta)^2 + \lambda \sum_j \beta_j^2
\qquad
\text{Lasso: } \min_\beta \sum_i (y_i - x_i^\top \beta)^2 + \lambda \sum_j |\beta_j|
$$

- **Ridge** shrinks all coefficients towards zero (useful when features are correlated).
- **Lasso** sets some coefficients **exactly to zero**: it selects features.
- **Elastic net** combines both. $\lambda$ is chosen by validation.

### Logistic regression (classification)

To predict a probability (default, rise):

$$
P(y = 1 \mid x) = \sigma(z) = \frac{1}{1 + e^{-z}}, \qquad z = \beta_0 + x^\top \beta
$$

If $z = 0$, the probability is $50\%$; if $z = \ln 3$, it is $75\%$. It is the reference model for **credit
scoring**: simple, stable and explainable.

### Trees and tree ensembles

- **Decision tree**: a sequence of questions ("volatility > 30%?"); readable but unstable.
- **Random forest**: the average of many trees trained on randomly drawn samples and features; reduces variance.
- **Gradient boosting** (XGBoost, LightGBM): trees added one by one, each correcting the previous ones' errors.
  Often the best choice on tabular data (notably in credit and stock selection).

### Neural networks

Layers of linear combinations followed by non-linear functions, trained by gradient descent. Very powerful on large
amounts of unstructured data (text, images, order books), but data-hungry and easy to overfit on short financial
series.

### The bias-variance trade-off

$$
\mathbb{E}\big[(y - \hat f(x))^2\big] = \underbrace{\text{Bias}^2}_{\text{model too simple}} + \underbrace{\text{Variance}}_{\text{model too sensitive to the data}} + \underbrace{\sigma^2}_{\text{irreducible noise}}
$$

In finance, irreducible noise dominates: simple, regularised models often win out of sample.
""",
            "points_cles": [
                "Ridge shrinks, Lasso selects (coefficients set to zero).",
                "Logistic: P = 1/(1 + e^(−z)); the reference for credit scoring.",
                "Gradient boosting: often the best on tabular data.",
                "Error = bias² + variance + noise; in finance, noise dominates.",
            ],
        },
        # ------------------------------------------------------------------ 4
        {
            "id": "ml-c4",
            "titre": "4. Validating a model on time series",
            "widget": "surapprentissage",
            "contenu": r"""
### Overfitting

A model that is too flexible **learns the noise** in the training sample: it does very well there, but fails on new
data. The simulator below shows it: as the degree of a polynomial increases, the training error always falls, while
the test error eventually rises again.

### Splitting the data in time order

| Set | Role |
|---|---|
| **Training** | Estimate the model's parameters |
| **Validation** | Choose the hyperparameters (degree, $\lambda$, tree depth…) |
| **Test** | Measure final performance, **only once**, at the end |

Classic cross-validation (*k-fold*) shuffles dates: you train on the future to predict the past, and neighbouring
(correlated) observations end up on both sides. In finance, we use instead:

- **Walk-forward** (rolling or expanding window): train up to $t$, test on the next period, move forward.
- **Purging and embargo**: remove from training the observations whose label overlaps the test period, and leave a
  "gap" after the test to avoid leakage through autocorrelation.

### Testing many ideas: the multiple-testing trap

If you test 20 strategies with no real skill at the 5% level, you expect to find **one** "significant" result by
chance, and the probability of finding at least one is $1 - 0.95^{20} \approx 64\%$. Fixes: raise the bar (e.g.
t-stat $> 3$ rather than 2), adjust the Sharpe ratio for the number of trials (*deflated Sharpe ratio*), keep a
genuine out-of-sample period.

### Signs of a backtest that is too good

- A very high Sharpe ratio (above 3) on liquid assets, with no economic explanation.
- Performance that collapses when the signal is lagged by one day or realistic costs are added.
- Very precise parameters (exactly a 37-day moving average) that are unstable from one period to the next.
""",
            "points_cles": [
                "Training error always ↓; test error ↓ then ↑: overfitting.",
                "No shuffled k-fold: walk-forward, purging, embargo.",
                "20 tests at the 5% level: 64% chance of a false positive.",
                "The test set is looked at only once.",
            ],
        },
        # ------------------------------------------------------------------ 5
        {
            "id": "ml-c5",
            "titre": "5. Measuring performance: from statistics to P&L",
            "contenu": r"""
### Regression

- **MSE** (mean squared error) and **MAE** (mean absolute error).
- $R^2 = 1 - \dfrac{SSE}{SST}$: the share of variance explained. Out of sample, it can be **negative** (the model does
  worse than the mean). In return forecasting, an $R^2$ of 0.5 to 2% is already realistic.

### Classification: the confusion matrix

| | Predicted up | Predicted down |
|---|---|---|
| **Actually up** | True positives (TP) | False negatives (FN) |
| **Actually down** | False positives (FP) | True negatives (TN) |

$$
\text{Precision} = \frac{TP}{TP + FP} \qquad \text{Recall} = \frac{TP}{TP + FN} \qquad F_1 = \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}
$$

Example: $TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$. Accuracy $70\%$, precision $80\%$, recall $66.7\%$,
$F_1 \approx 72.7\%$. The **AUC** measures the ability to rank a positive above a negative (0.5 = random,
1 = perfect). In fraud detection, classes are highly imbalanced: accuracy means nothing (99.9% by always predicting
"no fraud").

### What really matters: the P&L

- **Expectancy per trade**: $p \times \text{average gain} - (1 - p) \times \text{average loss}$. With $40\%$ winning
  trades at $+3$ and $60\%$ losing at $-1$: $+0.6$ per trade. A low hit rate can be profitable.
- **Information coefficient (IC)**: the correlation between forecasts and realised returns. The "fundamental law of
  active management" gives $IR \approx IC \times \sqrt{\text{number of independent bets}}$: with $IC = 0.05$ and
  400 bets a year, $IR \approx 1$.
- **Costs and turnover**: an $8\%$ gross return with a turnover of 10 times a year and $10$ bp of cost per trade
  becomes $8\% - 10 \times 0.10\% = 7\%$.
- Sharpe ratio, maximum drawdown, capacity (the amount you can invest before market impact eats the signal).
""",
            "points_cles": [
                "Out-of-sample R² can be negative; 1% can already be gold.",
                "Precision = TP/(TP+FP); recall = TP/(TP+FN).",
                "Imbalanced classes: accuracy misleads, look at precision/recall/AUC.",
                "IR ≈ IC × √(number of bets); always think after costs.",
            ],
        },
        # ------------------------------------------------------------------ 6
        {
            "id": "ml-c6",
            "titre": "6. Unsupervised learning: PCA, clustering, anomalies",
            "contenu": r"""
### Principal component analysis (PCA)

PCA looks for the directions that explain the most variance in correlated data. It diagonalises the covariance
matrix: each **eigenvalue** $\lambda_k$ measures the variance carried by component $k$, and the share explained is
$\lambda_k / \sum_j \lambda_j$.

**The example to know: the yield curve.** On daily changes in rates across maturities, three components explain
most of the moves (often well over 90%):

| Component | Shape | Interpretation |
|---|---|---|
| 1st | All rates move in the same direction | **Level** (parallel shift) |
| 2nd | Short and long rates move in opposite directions | **Slope** (steepening / flattening) |
| 3rd | Belly against wings | **Curvature** (butterfly) |

Rates desks hedge and manage their positions on these factors. Example: eigenvalues $8$, $1.5$ and $0.5$ → the
first component explains $8 / 10 = 80\%$ of the variance.

On equities, the 1st component looks like the **market**; the next ones like sectors or styles.

### Estimating a covariance matrix

With 500 stocks, more than 125,000 covariances must be estimated: the raw estimate is very noisy and optimised
portfolios become extreme. Fixes: **shrinkage** (Ledoit-Wolf: a blend of the sample covariance and a simple
target), factor models, eigenvalue cleaning.

### Clustering

Grouping assets that behave alike (k-means, hierarchical clustering on correlations). Uses: diversification (one
position per group), *hierarchical risk parity*, candidate pairs for pair trading.

### Anomaly detection

Isolation forests, autoencoders: spotting fraudulent transactions, pricing errors and unusual market behaviour
(market abuse).
""",
            "points_cles": [
                "PCA: share of variance of component k = λₖ / Σλ.",
                "Yield curve: level, slope, curvature.",
                "High-dimensional covariance: shrinkage (Ledoit-Wolf).",
                "Clustering: diversification, pairs; anomalies: fraud, market abuse.",
            ],
        },
        # ------------------------------------------------------------------ 7
        {
            "id": "ml-c7",
            "titre": "7. Advanced applications, limitations and interviews",
            "contenu": r"""
### Text and large language models

- **Sentiment** from news, social media or earnings call transcripts, turned into a signal.
- **Central bank communication**: measuring the *hawkish* or *dovish* tone of a statement.
- Large language models are used to summarise, extract data from documents (term sheets, annual reports) and
  classify news. Risks: hallucinations, data that is not *point-in-time*, cost.

### Deep hedging and reinforcement learning

Instead of hedging an option with a model's delta, a neural network directly learns the hedging strategy that
minimises a risk measure **taking transaction costs** and constraints into account. Same idea for **optimal
execution**: slicing a large order to minimise impact and risk.

### Speeding up pricing

A network trained on millions of prices produced by a slow model (Monte Carlo, PDE) reproduces them in a fraction
of a second: useful for calibration, xVA and stress tests.

### Explainability and regulation

- In credit, a refusal must be **explainable**: readable models (logistic regression, scorecards) or explanation
  tools (**SHAP** values, feature importance).
- Banks govern **model risk**: documentation, independent validation, performance monitoring.
- In Europe, the AI Act classifies creditworthiness assessment of individuals as a **high-risk** use, with stricter
  obligations.

### Limitations to keep in mind

Regime changes, data that is too short, signals that fade once they are known, spurious correlations, underestimated
costs. A good quant can say **why** a signal should work (an economic or behavioural reason), not just **that** it
worked in the past.

### Common interview questions

1. How do you avoid overfitting a strategy? (walk-forward validation, regularisation, few parameters, costs,
   economic rationale.)
2. Why not use standard cross-validation on time series?
3. What is the difference between Ridge and Lasso?
4. Your fraud model has 99% accuracy: is that good?
5. What is look-ahead bias? Give an example.
6. What do the first three components of a PCA of the yield curve represent?
""",
            "points_cles": [
                "NLP: sentiment, central bank tone, document extraction.",
                "Deep hedging: a learned hedge that accounts for costs.",
                "Credit: explainability (SHAP, scorecards), a high-risk use under the AI Act.",
                "Always an economic reason behind a signal.",
            ],
        },
    ],
    "quiz": [
        {"id": "ml-q01", "type": "qcm",
         "question": "Predicting whether a company will default within a year from its financial ratios is a problem of…",
         "choix": ["unsupervised learning", "supervised classification", "supervised regression", "reinforcement learning"],
         "reponse": 1,
         "explication": "There are labelled examples (default or not) and the target is a category."},
        {"id": "ml-q02", "type": "qcm",
         "question": "Why do we model returns rather than prices?",
         "choix": ["Returns are easier to download", "Prices are not stationary: risk of spurious correlations",
                   "Prices are always negative", "Returns have no noise"],
         "reponse": 1,
         "explication": "Two price series that both trend up look related without being so."},
        {"id": "ml-q03", "type": "qcm",
         "question": "A backtest uses quarterly results as of the quarter-end date, although they are published 6 weeks later. This is…",
         "choix": ["survivorship bias", "look-ahead bias", "overfitting", "a normalisation problem"],
         "reponse": 1,
         "explication": "Each data point must be dated at its publication date (point-in-time data)."},
        {"id": "ml-q04", "type": "qcm",
         "question": "A stock universe that only contains companies still listed today creates…",
         "choix": ["survivorship bias", "look-ahead bias", "label leakage", "no bias"],
         "reponse": 0,
         "explication": "Bankruptcies and delistings disappear: past performance is overstated."},
        {"id": "ml-q05", "type": "qcm",
         "question": "Which regularisation sets some coefficients exactly to zero?",
         "choix": ["Ridge", "Lasso", "None", "Gradient boosting"],
         "reponse": 1,
         "explication": "Lasso's absolute-value penalty selects features; Ridge only shrinks them."},
        {"id": "ml-q06", "type": "nombre",
         "question": r"Logistic regression: $z = \ln 3$. Predicted probability in %?",
         "reponse": 75, "tolerance": 0.1,
         "explication": r"$1 / (1 + e^{-\ln 3}) = 1 / (1 + 1/3) = 0.75$."},
        {"id": "ml-q07", "type": "qcm",
         "question": "As a model's complexity increases, the error on the training sample…",
         "choix": ["always rises", "always falls (or stays flat)", "does not change", "becomes negative"],
         "reponse": 1,
         "explication": "A more flexible model fits the data it has seen better; it is the test error that eventually rises."},
        {"id": "ml-q08", "type": "qcm",
         "question": "Why is shuffled k-fold cross-validation dangerous on financial series?",
         "choix": ["It is too slow", "It trains on the future and leaves correlated observations on both sides",
                   "It requires normal data", "It only works with trees"],
         "reponse": 1,
         "explication": "Use walk-forward instead, with purging and embargo."},
        {"id": "ml-q09", "type": "nombre",
         "question": r"You test 20 independent strategies with no real skill at the 5% level. Probability of at least one false positive, in % (1 decimal)?",
         "reponse": 64.2, "tolerance": 0.2,
         "explication": r"$1 - 0.95^{20} \approx 0.642$."},
        {"id": "ml-q10", "type": "nombre",
         "question": r"$TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$. Precision in %?",
         "reponse": 80, "tolerance": 0.1,
         "explication": r"$40 / (40 + 10) = 80\%$."},
        {"id": "ml-q11", "type": "nombre",
         "question": r"Same matrix ($TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$). Recall in % (1 decimal)?",
         "reponse": 66.7, "tolerance": 0.1,
         "explication": r"$40 / (40 + 20) \approx 66.7\%$."},
        {"id": "ml-q12", "type": "qcm",
         "question": "A fraud detection model shows 99.9% accuracy. What should you make of it?",
         "choix": ["It is excellent", "Nothing without precision and recall: always predicting \"no fraud\" can give the same score",
                   "It must be overfitting", "You should aim for 100%"],
         "reponse": 1,
         "explication": "With 0.1% fraud, accuracy measures nothing useful."},
        {"id": "ml-q13", "type": "nombre",
         "question": r"$SSE = 90$, $SST = 100$. What is the $R^2$?",
         "reponse": 0.1, "tolerance": 0.001,
         "explication": r"$1 - 90/100 = 0.10$."},
        {"id": "ml-q14", "type": "nombre",
         "question": r"40% of trades win $+3$, 60% lose $-1$. Expectancy per trade?",
         "reponse": 0.6, "tolerance": 0.001,
         "explication": r"$0.4 \times 3 - 0.6 \times 1 = 0.6$: profitable despite a hit rate below 50%."},
        {"id": "ml-q15", "type": "nombre",
         "question": r"Fundamental law: $IC = 0.05$, 400 independent bets a year. Approximate information ratio?",
         "reponse": 1, "tolerance": 0.01,
         "explication": r"$0.05 \times \sqrt{400} = 0.05 \times 20 = 1$."},
        {"id": "ml-q16", "type": "nombre",
         "question": r"Gross return $8\%$, turnover 10 times a year, $10$ bp cost per trade. Net return in %?",
         "reponse": 7, "tolerance": 0.01,
         "explication": r"Costs $= 10 \times 0.10\% = 1\%$: $8 - 1 = 7\%$."},
        {"id": "ml-q17", "type": "nombre",
         "question": r"PCA: eigenvalues $8$, $1.5$ and $0.5$. Share of variance explained by the 1st component, in %?",
         "reponse": 80, "tolerance": 0.1,
         "explication": r"$8 / (8 + 1.5 + 0.5) = 80\%$."},
        {"id": "ml-q18", "type": "qcm",
         "question": "In a PCA of yield curve changes, what does the 2nd component usually represent?",
         "choix": ["Level", "Slope", "Curvature", "Credit spread"],
         "reponse": 1,
         "explication": "1st: level, 2nd: slope, 3rd: curvature."},
        {"id": "ml-q19", "type": "qcm",
         "question": "Why apply shrinkage (Ledoit-Wolf) to the covariance matrix of 500 stocks?",
         "choix": ["To make it larger", "The raw estimate is very noisy and gives extreme optimised portfolios",
                   "To remove correlations", "Regulation requires it"],
         "reponse": 1,
         "explication": "The sample covariance is blended with a simple, stable target."},
        {"id": "ml-q20", "type": "qcm",
         "question": "What is the main advantage of deep hedging over a model's delta hedging?",
         "choix": ["It needs no data", "It learns a hedge that accounts for transaction costs and constraints",
                   "It removes all risk", "It is always simpler"],
         "reponse": 1,
         "explication": "Black-Scholes delta assumes a frictionless market; deep hedging optimises with costs."},
    ],
    "flashcards": [
        {"id": "ml-f01", "recto": "Supervised / unsupervised / reinforcement",
         "verso": "Supervised: predict a labelled target. Unsupervised: find structure. Reinforcement: learn to decide through rewards."},
        {"id": "ml-f02", "recto": "Look-ahead bias", "verso": "Using data not yet known at the decision date. Fix: point-in-time data."},
        {"id": "ml-f03", "recto": "Survivorship bias", "verso": "Only studying companies still listed: past performance overstated."},
        {"id": "ml-f04", "recto": "Data leakage", "verso": "Test information leaks into training (global normalisation, overlapping labels)."},
        {"id": "ml-f05", "recto": "Ridge vs Lasso", "verso": r"Ridge: penalty $\lambda\sum\beta^2$, shrinks. Lasso: $\lambda\sum|\beta|$, sets coefficients to zero."},
        {"id": "ml-f06", "recto": "Logistic regression", "verso": r"$P(y=1) = 1/(1 + e^{-z})$ with $z = \beta_0 + x^\top\beta$."},
        {"id": "ml-f07", "recto": "Error decomposition", "verso": "Bias² + variance + irreducible noise."},
        {"id": "ml-f08", "recto": "Walk-forward", "verso": "Train up to t, test on the next period, move forward: respects time order."},
        {"id": "ml-f09", "recto": "Purging and embargo", "verso": "Remove training labels that overlap the test set, and leave a gap after the test."},
        {"id": "ml-f10", "recto": "Precision and recall", "verso": "Precision = TP/(TP+FP). Recall = TP/(TP+FN)."},
        {"id": "ml-f11", "recto": "Fundamental law of active management", "verso": r"$IR \approx IC \times \sqrt{\text{number of bets}}$"},
        {"id": "ml-f12", "recto": "PCA of the yield curve", "verso": "Three components: level, slope, curvature (most of the variance)."},
        {"id": "ml-f13", "recto": "Ledoit-Wolf shrinkage", "verso": "Blend the sample covariance with a simple target to reduce estimation noise."},
        {"id": "ml-f14", "recto": "Deep hedging", "verso": "A hedge learned by a neural network, accounting for costs and constraints."},
        {"id": "ml-f15", "recto": "SHAP", "verso": "An explanation method: the contribution of each feature to a given prediction."},
        {"id": "ml-f16", "recto": "Multiple testing", "verso": r"20 tests at the 5% level with no skill: $1 - 0.95^{20} \approx 64\%$ chance of a false positive."},
    ],
}
