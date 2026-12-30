# Malaysia Local Air Quality & Health Alert Tracker

A Python data-analysis and AI forecasting tool that reads official monthly air pollution data from **OpenDOSM (Department of Statistics Malaysia)**, tracks **PM₂.₅** levels across Malaysia, identifies the worst haze/pollution months, forecasts the next month's PM₂.₅ concentration, and flags health alert levels.

## Data Source
- **Dataset:** Monthly Air Pollution — [OpenDOSM](https://open.dosm.gov.my/data-catalogue/air_pollution)
- **Direct CSV:** `https://storage.data.gov.my/environment/air_pollution.csv`
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Source Agencies:** Department of Environment & Department of Statistics Malaysia

## Features
- Fetches and cleans real-world monthly air pollution records directly from OpenDOSM (handles UTF-8 BOM, skips missing/null entries, sorts chronologically, and uses a network timeout).
- Calculates **yearly average PM₂.₅** concentrations (µg/m³).
- Ranks the **top 5 worst recorded months** in the dataset.
- **AI Next-Month Forecast:** Uses a `scikit-learn` `Ridge` regression model trained on lagged 3-month PM₂.₅ values and target month numbers (`1–12`) to predict the upcoming month's PM₂.₅ level and health status.
- **Interactive "What-If" Scenario Mode:** Lets users test custom PM₂.₅ values for the past 3 months and a target month (`1–12`) to see live AI predictions and health alerts.
- Classifies each reading and forecast into simple health alert levels (`Good`, `Moderate`, or `Unhealthy`).
- Interactive prompt to inspect a monthly breakdown for any available year.

## How to Run
Requires **Python 3** and `scikit-learn`.

1. Clone this repository and install dependencies:
   ```bash
   git clone [https://github.com/yichenchuah/malaysia-air-quality-tracker.git](https://github.com/yichenchuah/malaysia-air-quality-tracker.git)
   cd malaysia-air-quality-tracker
   pip install scikit-learn
   ```
2. Run the tracker:
   ```bash
   python air_quality_tracker.py
   ```
## Sample Output

   ```text
Fetching official OpenDOSM air pollution data...

Loaded 84 monthly PM2.5 records.
=== Yearly Average PM2.5 (µg/m³) ===
2018: 16.25 µg/m³  |  Moderate (Sensitive groups take care)
2019: 20.49 µg/m³  |  Moderate (Sensitive groups take care)
2020: 12.29 µg/m³  |  Moderate (Sensitive groups take care)
2021: 12.94 µg/m³  |  Moderate (Sensitive groups take care)
2022: 12.26 µg/m³  |  Moderate (Sensitive groups take care)
2023: 15.15 µg/m³  |  Moderate (Sensitive groups take care)
2024: 14.10 µg/m³  |  Moderate (Sensitive groups take care)

=== Top 5 Worst Recorded Months (PM2.5) ===
1. 2019-09-01: 52.86 µg/m³  |  ALERT: Unhealthy - Limit outdoor activity
2. 2019-08-01: 31.74 µg/m³  |  Moderate (Sensitive groups take care)
3. 2018-08-01: 25.84 µg/m³  |  Moderate (Sensitive groups take care)
4. 2019-03-01: 23.17 µg/m³  |  Moderate (Sensitive groups take care)
5. 2023-10-01: 20.86 µg/m³  |  Moderate (Sensitive groups take care)

=== AI Forecast: Next Month PM2.5 ===
Trained on 81 monthly samples from OpenDOSM
Last recorded month: 2024-12-01 (11.54 µg/m³)
Predicted for 2025-01-01: 13.75 µg/m³  |  Moderate (Sensitive groups take care)
(Model: Ridge regression using past 3 months + target month)

Try a custom AI 'what-if' forecast? (y/n): y
  PM2.5 for 1 month ago (µg/m³): 16 (example)
  PM2.5 for 2 months ago (µg/m³): 14 (example)
  PM2.5 for 3 months ago (µg/m³): 12 (example)
  Target month (1-12): 7 (example)
  -> AI Prediction: 15.61 µg/m³  |  Moderate (Sensitive groups take care)

Try a custom AI 'what-if' forecast? (y/n): n

Enter a year to inspect its monthly alerts (or press Enter to exit): 2024 (example)

--- Monthly Breakdown for 2024 ---
2024-01-01: 10.43 µg/m³  ->  Good
2024-02-01: 12.75 µg/m³  ->  Moderate (Sensitive groups take care)
2024-03-01: 14.63 µg/m³  ->  Moderate (Sensitive groups take care)
2024-04-01: 14.74 µg/m³  ->  Moderate (Sensitive groups take care)
2024-05-01: 14.54 µg/m³  ->  Moderate (Sensitive groups take care)
2024-06-01: 15.27 µg/m³  ->  Moderate (Sensitive groups take care)
2024-07-01: 15.63 µg/m³  ->  Moderate (Sensitive groups take care)
2024-08-01: 17.74 µg/m³  ->  Moderate (Sensitive groups take care)
2024-09-01: 15.21 µg/m³  ->  Moderate (Sensitive groups take care)
2024-10-01: 14.40 µg/m³  ->  Moderate (Sensitive groups take care)
2024-11-01: 12.33 µg/m³  ->  Moderate (Sensitive groups take care)
2024-12-01: 11.54 µg/m³  ->  Good
```  

## What I Learned
- Setting up Python locally on Windows, installing machine learning packages like scikit-learn (including handling large scientific dependencies and PATH warnings), and running scripts directly from Command Prompt.
- Fetching and cleaning real-world government CSV data from OpenDOSM—filtering for PM₂.₅, skipping empty or missing entries, sorting chronologically, and formatting lagged features for time-series prediction.
- Comparing model behavior on smaller monthly datasets—switching from a default gradient-boosted tree model (which returned flat predictions across different "what-if" inputs) to Ridge regression for smoother, more responsive scenario testing.
- Publishing a project on GitHub with a clear README.md and testing it end-to-end instead of keeping code only in tutorials or practice notebooks.
