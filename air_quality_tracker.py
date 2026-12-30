import csv
import urllib.request
from collections import defaultdict

from sklearn.linear_model import Ridge

# Official OpenDOSM Monthly Air Pollution CSV URL (CC BY 4.0)
DATA_URL = "https://storage.data.gov.my/environment/air_pollution.csv"

# Health alert thresholds for PM2.5 (µg/m³)
GOOD_LIMIT = 12.0
MODERATE_LIMIT = 35.4


def fetch_air_quality_data(url):
    """Downloads the CSV from OpenDOSM and returns a list of clean PM2.5 rows."""
    print("Fetching official OpenDOSM air pollution data...")
    response = urllib.request.urlopen(url, timeout=15)
    lines = [line.decode("utf-8-sig") for line in response.readlines()]
    reader = csv.DictReader(lines)

    pm25_records = []
    for row in reader:
        pollutant = row.get("pollutant", "").strip()
        value_str = row.get("concentration", "").strip()
        date_str = row.get("date", "").strip()

        # Filter for PM2.5 and skip missing/null values (e.g., some 2017 rows)
        if "2.5" in pollutant or pollutant.upper() == "PM2.5":
            if value_str == "" or len(date_str) < 7:
                continue
            try:
                pm25_records.append({
                    "date": date_str,
                    "year": date_str[:4],
                    "month": int(date_str[5:7]),
                    "concentration": float(value_str),
                })
            except ValueError:
                continue

    pm25_records.sort(key=lambda r: r["date"])
    return pm25_records


def get_health_alert(pm25_value):
    """Returns a simple status label based on PM2.5 concentration (µg/m³)."""
    if pm25_value <= GOOD_LIMIT:
        return "Good"
    elif pm25_value <= MODERATE_LIMIT:
        return "Moderate (Sensitive groups take care)"
    else:
        return "ALERT: Unhealthy - Limit outdoor activity"


def forecast_next_month(records):
    """Trains a scikit-learn Ridge regressor on lagged PM2.5 values and month."""
    values = [r["concentration"] for r in records]
    months = [r["month"] for r in records]

    # Need enough history for 3 lag steps plus training examples
    if len(values) < 6:
        print("\nNot enough monthly records to train the AI forecast model.")
        return

    # Each row uses [lag_1m, lag_2m, lag_3m, target_month] -> predicts values[i]
    X = []
    y = []
    for i in range(3, len(values)):
        X.append([values[i - 1], values[i - 2], values[i - 3], months[i]])
        y.append(values[i])

    model = Ridge(alpha=1.0, random_state=42)
    model.fit(X, y)

    last_date = records[-1]["date"]
    last_year = int(last_date[:4])
    last_month = int(last_date[5:7])

    if last_month == 12:
        next_year, next_month = last_year + 1, 1
    else:
        next_year, next_month = last_year, last_month + 1

    next_label = f"{next_year}-{next_month:02d}-01"
    latest_features = [[values[-1], values[-2], values[-3], next_month]]
    predicted_pm25 = max(0.0, float(model.predict(latest_features)[0]))
    status = get_health_alert(predicted_pm25)

    print("\n=== AI Forecast: Next Month PM2.5 ===")
    print(f"Trained on {len(X)} monthly samples from OpenDOSM")
    print(f"Last recorded month: {last_date} ({values[-1]:.2f} µg/m³)")
    print(f"Predicted for {next_label}: {predicted_pm25:.2f} µg/m³  |  {status}")
    print("(Model: Ridge regression using past 3 months + target month)")

    while True:
        choice = input("\nTry a custom AI 'what-if' forecast? (y/n): ").strip().lower()
        if choice != "y":
            break
        try:
            m1 = float(input("  PM2.5 for 1 month ago (µg/m³): "))
            m2 = float(input("  PM2.5 for 2 months ago (µg/m³): "))
            m3 = float(input("  PM2.5 for 3 months ago (µg/m³): "))
            target_m = int(input("  Target month (1-12): "))
            if not 1 <= target_m <= 12:
                print("  Please enter a month between 1 and 12.")
                continue

            pred = max(0.0, float(model.predict([[m1, m2, m3, target_m]])[0]))
            print(f"  -> AI Prediction: {pred:.2f} µg/m³  |  {get_health_alert(pred)}")
        except ValueError:
            print("  Please enter valid numbers.")


def main():
    records = fetch_air_quality_data(DATA_URL)

    if not records:
        print("No PM2.5 records found. Check your internet connection or column names.")
        return

    print(f"\nLoaded {len(records)} monthly PM2.5 records.\n")

    # 1. Calculate yearly averages
    yearly_totals = defaultdict(list)
    for r in records:
        yearly_totals[r["year"]].append(r["concentration"])

    print("=== Yearly Average PM2.5 (µg/m³) ===")
    for year in sorted(yearly_totals.keys()):
        values = yearly_totals[year]
        avg = sum(values) / len(values)
        status = get_health_alert(avg)
        print(f"{year}: {avg:.2f} µg/m³  |  {status}")

    # 2. Find the top 5 worst months on record
    top_5_worst = sorted(records, key=lambda x: x["concentration"], reverse=True)[:5]

    print("\n=== Top 5 Worst Recorded Months (PM2.5) ===")
    for i, r in enumerate(top_5_worst, start=1):
        status = get_health_alert(r["concentration"])
        print(f"{i}. {r['date']}: {r['concentration']:.2f} µg/m³  |  {status}")

    # 3. AI forecast for the next month + optional what-if mode
    forecast_next_month(records)

    # 4. Simple interactive lookup by year
    choice = input("\nEnter a year to inspect its monthly alerts (or press Enter to exit): ").strip()
    if choice in yearly_totals:
        print(f"\n--- Monthly Breakdown for {choice} ---")
        for r in records:
            if r["year"] == choice:
                status = get_health_alert(r["concentration"])
                print(f"{r['date']}: {r['concentration']:.2f} µg/m³  ->  {status}")
    elif choice != "":
        print(f"No data found for year {choice}.")


if __name__ == "__main__":
    main()
