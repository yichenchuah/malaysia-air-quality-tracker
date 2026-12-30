# Malaysia Local Air Quality & Health Alert Tracker

A Python data-analysis tool that reads official monthly air pollution data from **OpenDOSM (Department of Statistics Malaysia)**, tracks **PM₂.₅** levels across Malaysia, identifies the worst haze/pollution months, and flags health alert levels.

## Data Source
- **Dataset:** Monthly Air Pollution — [OpenDOSM](https://open.dosm.gov.my/data-catalogue/air_pollution)
- **Direct CSV:** `https://storage.data.gov.my/environment/air_pollution.csv`
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Source Agencies:** Department of Environment & Department of Statistics Malaysia

## Features
- Fetches and cleans real-world monthly air pollution records directly from OpenDOSM (skips missing/null entries).
- Calculates **yearly average PM₂.₅** concentrations (µg/m³).
- Ranks the **top 5 worst recorded months** in the dataset.
- Classifies each reading into simple health alert levels (`Good`, `Moderate`, or `Unhealthy`).
- Interactive prompt to inspect a monthly breakdown for any available year.

## How to Run
Requires **Python 3** (no external packages needed).

1. Clone this repository:
   ```bash
   git clone https://github.com/yichenchuah/malaysia-air-quality-tracker.git
   cd malaysia-air-quality-tracker
   python air_quality_tracker.py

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
- Setting up Python locally on Windows and adding the Python commands folder to my system PATH so I could run scripts directly from Command Prompt.
- Fetching and cleaning real-world government CSV data from OpenDOSM—filtering for PM2.5, skipping empty or missing entries, and converting string values into numbers before calculating averages and rankings.
- Publishing a project on GitHub with a clear README.md and testing it end-to-end instead of keeping code only in tutorials or practice notebooks.
