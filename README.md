# Telecom Customer Churn Prediction

> **Portfolio project — synthetic data.** Subscriber data is generated
> (see `src/01_generate_data.py`) with correlations tuned to mirror
> well-documented real-world churn drivers (contract type, tenure,
> complaint volume). No real carrier data is used.

Analysis of **15,000 telecom subscribers** to identify who is about to
churn and why, so retention spend can be targeted instead of blanket.

**Stack:** SQL (SQLite) · Python · pandas · scikit-learn (Logistic
Regression) · matplotlib

---

## Headline

| Metric | Value |
|---|---|
| Subscribers | 15,000 |
| Churned | 6,309 (**42.1%**) |
| Avg. monthly charges | ₹55.24 |

---

## Findings

### 1. Contract type is the dominant churn driver

![churn by contract](outputs/figures/01_churn_by_contract.png)

| Contract | Churn Rate |
|---|---|
| Month-to-month | **57.6%** |
| 1 Year | 30.5% |
| 2 Year | 21.1% |

Month-to-month subscribers churn at **2.7x** the rate of 2-year contract
holders. This is confirmed by the model: `contract_type_Month-to-month`
and `contract_type_2 Year` are the two largest-magnitude coefficients,
with opposite signs.

### 2. Churn is concentrated in the first 6 months

![churn by tenure](outputs/figures/02_churn_by_tenure.png)

New subscribers (0-5 months) churn at 52.9%, dropping steadily to 30.0%
for subscribers past 24 months. The first-6-months window is where
retention effort has the highest return.

### 3. Complaint volume is a leading indicator, not just a symptom

![churn by complaints](outputs/figures/03_churn_by_complaints.png)

Subscribers with 2+ complaints churn at **60.7%**, roughly double the
30.5% rate for subscribers with zero complaints — and complaints can be
observed *before* the churn event, making this an actionable early
warning signal rather than a retrospective explanation.

### 4. The compound worst case: month-to-month + 2+ complaints

| Segment | Churn Rate |
|---|---|
| Month-to-month, 2+ complaints | **65.4%** |
| Month-to-month, 0-1 complaints | 52.3% |
| 2 Year, 0-1 complaints | 20.0% |

A 3.3x spread between the best and worst segment — this combination is
the highest-priority retention queue.

---

## Model: what predicts churn?

Logistic regression on plan type, contract type, tenure, monthly charges,
data usage, and complaint count, scored on a held-out 25% test set.

| Metric | Value |
|---|---|
| Accuracy | 69.9% |
| F1-score | 0.625 |
| ROC-AUC | 0.756 |
| Baseline churn rate | 42.1% |

Top drivers by coefficient magnitude: `contract_type_2 Year` (−0.74,
protective), `contract_type_Month-to-month` (+0.68, risk), `tenure_months`
(−0.55, protective), `num_complaints` (+0.35, risk) — consistent with the
raw SQL cross-tabs above.

---

## Business recommendation

1. **Target the month-to-month + 2+ complaints segment first** (65.4%
   churn, the single worst cell). A retention call plus a discounted
   contract-upgrade offer here has the highest expected return of any
   segment in the book.
2. **Front-load onboarding support in the first 90 days.** Churn falls
   from 52.9% to 30.0% as tenure passes the early bands — an early
   check-in call/proactive support touchpoint targeted at this window is
   cheaper than a win-back campaign later.
3. **Use complaint count as a real-time churn-risk trigger**, not just a
   satisfaction metric — route 2nd complaints from any subscriber to a
   retention specialist automatically rather than a standard queue.

---

## Repository

```
telecom-customer-churn-prediction/
├── src/
│   ├── 01_generate_data.py
│   ├── 02_sql_analysis.py
│   ├── 03_model.py
│   └── 04_charts.py
├── sql/analysis.sql
├── outputs/{tables,figures}/
└── data/{raw,processed}/
```

### Reproduce

```bash
pip install -r requirements.txt
python src/01_generate_data.py
python src/02_sql_analysis.py
python src/03_model.py
python src/04_charts.py
```

## Limitations

Synthetic data — the churn drivers and their relative ranking are modeled
on real industry patterns, but the exact percentages are not from a live
subscriber base.
