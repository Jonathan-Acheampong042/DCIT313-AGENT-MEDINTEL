"""Generate SIMULATED weekly malaria and cholera counts for development only.

Every number is invented. The patterns are assumptions, not findings.
Run from the repo root:  python data/example/make_simulated_data.py
"""
import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 42
START = date(2023, 1, 2)  # a Monday
WEEKS = 156
# Invented average weekly malaria level per district
DISTRICTS = {"Accra Metropolitan": 120, "Tema Metropolitan": 80, "Ashaiman": 70,
             "Ga East": 55, "Ga West": 60, "Adentan": 40}
OUT = Path(__file__).with_name("simulated_weekly_cases.csv")


def season(week_of_year):
    """Assumed two rainy seasons, peaking near weeks 23 and 41."""
    return (math.exp(-((week_of_year - 23) / 4) ** 2)
            + 0.5 * math.exp(-((week_of_year - 41) / 3) ** 2))


def main():
    rng = random.Random(SEED)
    days = [START + timedelta(weeks=i) for i in range(WEEKS)]
    rain = [round(max(0, 5 + 60 * season(d.isocalendar()[1]) + rng.gauss(0, 8)), 1) for d in days]
    temp = [round(27 + 1.5 * math.cos(2 * math.pi * (d.isocalendar()[1] - 10) / 52)
                  + rng.gauss(0, 0.5), 1) for d in days]
    rows = []
    for district, level in DISTRICTS.items():
        outbreak_left = 0
        for i, day in enumerate(days):
            lagged_rain = rain[max(0, i - 4)]  # assumed 4-week delay
            malaria = max(0, round(level * (0.7 + lagged_rain / 80) + rng.gauss(0, level * 0.1)))
            # Cholera: usually zero, with rare multi-week outbreaks
            if outbreak_left == 0 and rng.random() < (0.03 if lagged_rain > 35 else 0.003):
                outbreak_left = rng.randint(3, 8)
            cholera = 0
            if outbreak_left:
                cholera = rng.randint(2, 30)
                outbreak_left -= 1
            for disease, cases in (("malaria", malaria), ("cholera", cholera)):
                if rng.random() < 0.02:  # some reports are missing
                    cases = ""
                rows.append([day.isoformat(), district, disease, cases, rain[i], temp[i], "true"])
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    with OUT.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["week_start", "district", "disease", "cases",
                         "rainfall_mm", "temp_mean_c", "is_simulated"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
