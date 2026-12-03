# Snack App: Indian Netflix TV Shows Data Pipeline & Explorer

End-to-end Python data pipeline, EDA notebook, and interactive Streamlit dashboard analyzing Indian Netflix TV shows using TVmaze API data and CSV datasets.

## Project Structure
- `pipeline.py` — Fetches live show ratings from the TVmaze API (with CSV fallback), cleans missing values, extracts season counts, and saves `data/shows_clean.csv`.
- `Snack_App_code.ipynb` — Exploratory data analysis covering missing-value checks, IQR runtime outliers, score distributions, and correlations.
- `app.py` — Interactive Streamlit web app built on the cleaned dataset.
- `data/` — Raw, backup, and cleaned CSV datasets.

## Setup & Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 pipeline.py
streamlit run app.py

