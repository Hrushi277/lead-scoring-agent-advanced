import pandas as pd
from scoring.scoring_engine import calculate_score

df = pd.read_csv("data/leads_input.csv")

df["propensity_score"] = df.apply(
    lambda r: calculate_score(r.to_dict()), axis=1
)

df = df.sort_values(by="propensity_score", ascending=False)
df["rank"] = range(1, len(df) + 1)

df.to_csv("data/scored_output.csv", index=False)

print("✅ Scored output generated successfully")
