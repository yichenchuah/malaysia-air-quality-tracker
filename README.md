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
   git clone [https://github.com/](https://github.com/)<your-username>/malaysia-air-quality-tracker.git
   cd malaysia-air-quality-tracker
