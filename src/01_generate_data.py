"""
01_generate_data.py
--------------------
Synthetic telecom subscriber dataset. PORTFOLIO / DEMO project - data is
generated, not a real carrier's subscriber base. Correlations mirror
well-documented churn drivers (month-to-month contracts, low tenure, high
complaint volume) so the analysis method is real even though the numbers
are synthetic.
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(7)
N = 15000

plan_type = rng.choice(["Prepaid", "Postpaid"], size=N, p=[0.6, 0.4])
contract_type = rng.choice(["Month-to-month", "1 Year", "2 Year"], size=N, p=[0.5, 0.3, 0.2])
tenure_months = np.clip(rng.exponential(22, N), 0, 72).round(0).astype(int)
monthly_charges = np.clip(rng.normal(55, 18, N), 10, 150).round(2)
data_usage_gb = np.clip(rng.gamma(2.0, 6.0, N), 0.1, 100).round(1)
num_complaints = rng.poisson(0.5 + 0.9 * (contract_type == "Month-to-month"), N)

logit = (
    -1.6
    + 1.5 * (contract_type == "Month-to-month")
    + 0.55 * (contract_type == "1 Year")
    - 0.03 * tenure_months
    + 0.35 * num_complaints
    + 0.012 * monthly_charges
    - 0.25 * (plan_type == "Postpaid")
)
p_churn = 1 / (1 + np.exp(-logit))
churned = rng.random(N) < p_churn

df = pd.DataFrame({
    "customer_id": [f"SUB{200000+i}" for i in range(N)],
    "plan_type": plan_type,
    "contract_type": contract_type,
    "tenure_months": tenure_months,
    "monthly_charges": monthly_charges,
    "data_usage_gb": data_usage_gb,
    "num_complaints": num_complaints,
    "churned": churned.astype(int),
})
df.to_csv(RAW / "subscribers.csv", index=False)
print(f"generated {len(df):,} subscribers -> {RAW/'subscribers.csv'}")
print("overall churn rate:", round(df["churned"].mean(), 4))
