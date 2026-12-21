# CST1510 Data App

This application allows users to view, search, manage and analyse data through an interactive Streamlit dashboard. It also provides user authentication and an AI assistant that answers questions about the dataset.

**Data:** COVID-19 country-level statistics from disease.sh - https://disease.sh/v3/covid-19/countries

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter your API key. Never upload the file containing the real API key.

## What is in it

| File | Purpose |
|---|---|
| `fetch_data.py` | Retrieves the data from the API. |
| `load_data.py` | Loads the data into the database. |
| `main.py`, `pages/` | The Streamlit application. |
| `app_model/` | Database, users, data management, login state and AI operations. |
| `tests/` | Automated project tests. |