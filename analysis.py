"""Race meeting scorecard. Run: python analysis.py (needs pandas)."""
import pandas as pd

df = pd.read_csv("meetings.csv")
df["meeting"] = df.day + " " + df.venue + " (" + df.races.astype(str) + " races)"
df["rev_per_race"] = df.revenue / df.races
# The source data does not say what prize_money covers, so test both readings.
df["revenue_per_dollar_if_meeting"] = df.revenue / df.prize_money
df["revenue_per_dollar_if_race"] = df.revenue / (df.prize_money * df.races)
df["rank_if_meeting"] = df.revenue_per_dollar_if_meeting.rank(ascending=False, method="min").astype(int)
df["rank_if_race"] = df.revenue_per_dollar_if_race.rank(ascending=False, method="min").astype(int)
df.to_csv("scorecard.csv", index=False)

by_day = df.groupby("day")[["revenue", "races"]].sum()
by_day["rev_per_race"] = by_day.revenue / by_day.races

print(df.round(1).to_string(index=False))
print(by_day.round(0))
print("Total revenue:", df.revenue.sum(), "Races:", df.races.sum())
sat = df[df.day == "Sat"].revenue.sum()
print("Saturday share:", round(sat / df.revenue.sum() * 100, 1))
