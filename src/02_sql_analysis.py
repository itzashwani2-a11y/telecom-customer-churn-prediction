import sqlite3, re
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "processed" / "telecom.db"
SQL_FILE = ROOT / "sql" / "analysis.sql"
OUT = ROOT / "outputs" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
DB.parent.mkdir(parents=True, exist_ok=True)

QUERY_NAMES = {1: "q1_headline", 2: "q2_contract_type", 3: "q3_tenure_band",
               4: "q4_complaint_bucket", 5: "q5_highest_risk_segment"}


def main():
    df = pd.read_csv(ROOT / "data" / "raw" / "subscribers.csv")
    con = sqlite3.connect(DB)
    df.to_sql("subscribers", con, if_exists="replace", index=False)
    con.commit()
    stmts = [s.strip() for s in re.sub(r"--[^\n]*", "", SQL_FILE.read_text()).split(";") if s.strip()]
    for i, stmt in enumerate(stmts, start=1):
        name = QUERY_NAMES.get(i, f"q{i}")
        result = pd.read_sql_query(stmt, con)
        result.to_csv(OUT / f"{name}.csv", index=False)
        print(f"\n{name} ({len(result)} rows)")
        print(result.to_string(index=False))
    con.close()


if __name__ == "__main__":
    main()
