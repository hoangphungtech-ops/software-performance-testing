"""Validate the report-derived CSV; does not generate or rerun load tests."""
import csv
from pathlib import Path

path = Path(__file__).with_name("report-summary.csv")
with path.open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
if {row["tool"] for row in rows} != {"k6", "JMeter"} or len(rows) != 2:
    raise SystemExit("Expected exactly one k6 and one JMeter row")
for row in rows:
    requests = int(row["requests"])
    passed = int(row["http_200_passed"])
    p95 = float(row["p95_ms"])
    error = float(row["error_pct"])
    if not (requests > 0 and 0 <= passed <= requests and p95 >= 0 and 0 <= error <= 100):
        raise SystemExit(f"Invalid metrics: {row['tool']}")
    if not (p95 < float(row["target_p95_ms_exclusive"]) and
            error < float(row["target_error_pct_exclusive"]) and passed == requests):
        raise SystemExit(f"Report thresholds not met: {row['tool']}")
    print(f"{row['tool']}: recorded report values meet thresholds")
print("CSV validation only; no new performance test was run.")
