# Race meeting scorecard

Where does race meeting prize money work hardest? Independent portfolio project using the ten sample meetings in Racing Queensland's Graduate Business Analyst job ad. Not affiliated with Racing Queensland.

## Files
- `meetings.csv`: source data
- `analysis.py`: metrics and rankings (`pip install pandas`, then `python analysis.py`)
- `scorecard.csv`: output
- `index.html`: dashboard

## Findings
- Saturdays: 69.9% of revenue; $2.17m per race against $1.02m on Wednesdays.
- Dalby and Wednesday Ipswich rank in the bottom three for return on prize money under both readings.
- Prize money is not defined (per meeting or per race), and this changes the ranking.

## Limits
Ten meetings, no costs, dates or start times. Treat results as leads to check.

## Rebuild in Power BI (optional)
1. Get data > Text/CSV > `meetings.csv`.
2. New measure, three times:
   - `Revenue per Race = DIVIDE(SUM(meetings[revenue]), SUM(meetings[races]))`
   - `Return if Meeting = DIVIDE(SUM(meetings[revenue]), SUM(meetings[prize_money]))`
   - `Return if Race = DIVIDE(SUM(meetings[revenue]), SUMX(meetings, meetings[prize_money] * meetings[races]))`
3. New column: `Meeting = meetings[day] & " " & meetings[venue] & " (" & meetings[races] & ")"`
4. Add a clustered bar chart of each measure by `Meeting`, and a table of the raw data.
