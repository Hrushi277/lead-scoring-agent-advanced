# Advanced Lead Scoring Agent

## Overview
An advanced, reproducible Lead Identification & Propensity-to-Buy Scoring Agent
for biotech business development teams.

## Features
- Rule-based scoring (0–100)
- Keyword relevance boosting (PubMed-like simulation)
- Biotech hub detection
- CSV → Google Sheets compatible output
- Interactive Streamlit dashboard

## Run Locally
```bash
pip install -r requirements.txt
python generate_output.py
streamlit run app.py
```

## Output
- data/scored_output.csv (upload to Google Sheets)
- Optional Streamlit Cloud deployment
