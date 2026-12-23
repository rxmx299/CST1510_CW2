# Technology Repository Explorer

An interactive Streamlit application that allows users to explore, compare and analyse GitHub repositories across Cybersecurity, AI and IT. It is designed for students and users interested in technology, programming languages and open-source development.

**Data:** GitHub Search API - https://docs.github.com/en/rest/search/search

**Dataset:** [Technology repository data](DATA/tech_repositories.csv)

**Application URL:** https://technology-repository-explorer.streamlit.app/

The initial dataset contains 300 records, with 100 records collected for each technology sector. The IT category focuses on DevOps repositories.

## Run it

```
python -m pip install -r requirements.txt
streamlit run main.py
```

The application automatically loads the included dataset into the SQLite database if the records table does not exist.

To retrieve updated data from the API and reload the records table, run:

```
python fetch_data.py
python load_data.py
```

Running load_data.py replaces the existing repository records.

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter your API key. Never upload the file containing your real API key.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Retrieves and cleans data from the GitHub API. |
| `load_data.py` | Loads the CSV dataset into the SQLite database. |
| `main.py` | Provides the homepage, registration, login and navigation. |
| `pages/` | Contains the Streamlit application pages. |
| `app_model/` | Contains the database, user authentication, record management, session state and AI operations. |
| `app_model/repository_analytics.py` | Contains the class for repository analysis and filtering. |
| `app_model/repository_record.py` | Contains the class for repository data validation. |
| `app_model/sector_dashboard.py` | Provides a reusable dashboard for the three technology sectors. |
| `DATA/tech_repositories.csv` | Contains the technology repository dataset. |
| `.streamlit/config.toml` | Defines the application colour theme. |
| `tests/` | Contains the automated project tests. |

## Testing

```
python -m pytest
```

The application currently has 23 passing automated tests covering authentication, CRUD operations, AI functionality, repository analytics, input validation and automatic data loading.

