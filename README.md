# Queensland Racing Performance Dashboard

[Explore the dashboard](https://antraagrawal2503.github.io/race-meeting-scorecard/) · [Antra Agrawal](https://www.linkedin.com/in/antra-agrawal-1132b5276)

Would longer race programmes justify their added costs? This independent portfolio project uses ten sample meetings from Racing Queensland’s Graduate Business Analyst advertisement. Racing Queensland has no affiliation with this project and has not endorsed it.

## Commercial findings

- Four Saturday meetings accounted for 38 of 82 races and $82.4m of $117.9m in reported revenue (69.9%).
- Eagle Farm’s eight-race meeting recorded the highest revenue per race ($2.26m), just ahead of the Gold Coast’s 12-race meeting ($2.23m).
- The ten-race Eagle Farm meeting recorded 16.0% more revenue than the eight-race meeting but 7.2% less per race. These observations do not isolate the effect of adding races.

Compare matched meetings over a full season before changing schedules. Confirm the revenue definition and include operating costs, field size, weather, attendance and start times. Check whether night meetings attract additional activity or shift it from other meetings.

## Explore the sample

Open index.html in a browser. The day selector filters the rankings, indicators and table. The executive summary and scatter plot always cover the full sample. Select a bar for within-selection ranks. Orange identifies the lowest two results when at least three meetings are visible. Select a bubble to inspect a meeting.

Revenue per race uses total revenue divided by total races. Revenue per prize dollar uses either the stated prize or the stated prize multiplied by race count. The leading meeting changes from Eagle Farm (ten races) to Wednesday Doomben. Neither ratio measures profit.

## Reproduce the reports

Run these commands in the repository directory with Python 3 and pandas installed.

```sh
python3 pipeline.py
python3 analysis.py
```

1. The standard-library pipeline checks submissions.csv for a known weekday, a venue and positive integer values. It logs four deliberately invalid rows to failed_submissions.csv, rebuilds the meetings table in local warehouse.db and writes day_report.csv using SQL.
2. The pandas analysis reads meetings.csv, the ten original valid records, and writes scorecard.csv with both prize assumptions and their ranks. Equal values share the same rank.
3. The static page embeds the sample and rejection log for offline use. The CSV downloads are relative links. Changing the CSV files alone does not refresh the embedded data or editorial findings. Review those separately before publishing a new sample.

The dashboard includes example SQL and Power BI DAX measures. It runs directly in a browser without a backend or Power BI service.
