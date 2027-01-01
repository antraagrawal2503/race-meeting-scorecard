"""Check race meeting submissions, load valid rows into a database, write the report.
Run: python3 pipeline.py   (standard library only)
Rows with a venue starting TEST are made-up bad rows that show the checks working."""
import csv
import sqlite3

DAYS = {"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}


def check(row):
    """Return a list of reasons the row fails. An empty list means it passes."""
    errors = []
    if row["day"] not in DAYS:
        errors.append("unknown day")
    if not row["venue"].strip():
        errors.append("missing venue")
    for field in ("revenue", "prize_money", "races"):
        value = (row[field] or "").strip()
        if not value.isdigit() or int(value) <= 0:
            errors.append(field + " must be a whole number above 0")
    return errors


def main():
    good, bad = [], []
    with open("submissions.csv", newline="") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            errors = check(row)
            if errors:
                bad.append([line, row["venue"], "; ".join(errors)])
            else:
                good.append((row["day"], row["venue"], int(row["revenue"]),
                             int(row["prize_money"]), int(row["races"])))

    with open("failed_submissions.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["line", "venue", "reason"])
        out.writerows(bad)

    db = sqlite3.connect("warehouse.db")
    db.execute("DROP TABLE IF EXISTS meetings")
    db.execute("CREATE TABLE meetings (day TEXT, venue TEXT, revenue INTEGER,"
               " prize_money INTEGER, races INTEGER)")
    db.executemany("INSERT INTO meetings VALUES (?,?,?,?,?)", good)
    db.commit()

    report = db.execute(
        "SELECT day, COUNT(*), SUM(revenue), SUM(races),"
        " ROUND(1.0 * SUM(revenue) / SUM(races))"
        " FROM meetings GROUP BY day ORDER BY 5 DESC").fetchall()
    with open("day_report.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["day", "meetings", "revenue", "races", "revenue_per_race"])
        out.writerows(report)
    db.close()

    print(f"Loaded {len(good)} rows, rejected {len(bad)}")
    for row in report:
        print(row)


if __name__ == "__main__":
    main()
