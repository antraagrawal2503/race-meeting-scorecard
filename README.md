# Race meeting scorecard

**Question:** where does race meeting prize money work hardest, and how could that be reported every week without bad data getting in?

Independent portfolio project by Antra, using the ten sample meetings in Racing Queensland's Graduate Business Analyst job ad. Not affiliated with Racing Queensland.

Live dashboard: https://antraagrawal2503.github.io/race-meeting-scorecard/

## How it works
`submissions.csv` -> checks -> `failed_submissions.csv` (rejected) and `warehouse.db` (loaded) -> SQL -> `day_report.csv`

Run `python3 pipeline.py` for the pipeline. Run `python3 analysis.py` (needs pandas) for the meeting rankings in `scorecard.csv`.

The four rows with a venue starting TEST are made up to show the checks working.

## Link to the role
| Role task | In this project |
|---|---|
| Upload data and resolve failed submissions | Checks, rejection reasons and database load |
| Regular reports | SQL day report and dashboard |
| Stakeholder presentations | Findings and next steps on the dashboard |
| Automation | One command runs the checks, load and day report |

## Findings
- Saturdays: 69.9% of revenue; $2.17m per race against $1.02m on Wednesdays.
- Dalby and Wednesday Ipswich rank in the bottom three for return on prize money under both readings.
- The data does not say whether prize money is per meeting or per race, and this changes the ranking.

## Recommendation
Confirm the prize money and revenue definitions, then run this on a full season with costs, attendance and start times before changing any meeting.

## Limits
Ten meetings, no costs, dates or start times. These are leads to check, not conclusions.
