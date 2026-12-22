"""
Technology Repository Explorer

This program collects GitHub repository data across
Cybersecurity, AI and IT and saves it into a CSV file.
"""

from pathlib import Path
 
import pandas as pd
import requests
 
# ---- Settings for the GitHub API ----
 
URL = "https://api.github.com/search/repositories" # the URL of the API

PARAMS = {                     # additional parameters 
    "sort": "stars",
    "order": "desc",
    "per_page": 100
}     

TOPICS = {
    "Cybersecurity": "cybersecurity",
    "AI": "artificial-intelligence",
    "IT": "devops"
}                              

RECORDS_KEY = "items"                                 # the repository records are stored under the items key
 
# ---- Data filtering settings ----
 
RENAME = {                             # dictionary to rename columns if needed
    "full_name": "repository",
    "stargazers_count": "stars",
    "html_url": "repository_url"
}                   

KEEP = [                               # the columns we want to keep in our dataset
    "repository",
    "language",
    "stars",
    "forks",
    "open_issues",
    "created_at",
    "updated_at",
    "repository_url"
]                                         

MUST_HAVE = ["repository", "stars"]               # removes rows missing data in these required columns

# ---- File path configuration ----

# creates the file path for tech_repositories.csv inside the DATA folder
RAW_FILE = Path(__file__).parent / "DATA" / "tech_repositories.csv"
 
# ---- The functions ---- 

def get_data(url, params):
    """Collect GitHub repository data from the API."""
    try:
        # sends a GET request to the API with a 15-second timeout limit
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status() # raises an error if the response has an unsuccessful status code like 404 or 500
        return response.json()      # converts the JSON (raw text) response into a Python list/dictionary
 
    except requests.RequestException as error:
        # handles request errors and displays an error message instead of crashing
        print("Could not get the repository data:", error)
        return None
 
 
def make_table(data, records_key):
    """Convert the API information into a table."""
    # if a records_key is provided, extract that key. Otherwise, use the data list directly
    records = data[records_key] if records_key else data
    # flattens JSON structures into a pandas DataFrame (table)
    return pd.json_normalize(records, sep="_")
 
 
def tidy_data(df):
    """Keep the repository columns and remove rows with missing required values."""
    df = df.rename(columns=RENAME)     # applies any column renaming rules
    df = df[KEEP]                      # keeps only the columns specified in the KEEP list
    df = df.dropna(subset=MUST_HAVE)   # drops rows with empty values in required columns
    return df
 
 
def save_data(df, path):
    """Save the repository data into a CSV file."""
    path.parent.mkdir(exist_ok=True)   # ensures the DATA folder exists before saving
    df.to_csv(path, index=False)       # saves the DataFrame to CSV without row indices
    print(f"Saved {len(df)} rows to {path}")
 
 
if __name__ == "__main__":

    tables = []

    for sector, topic in TOPICS.items():
        params = PARAMS.copy()
        params["q"] = f"topic:{topic}"
        # fetch raw data from the API
        data = get_data(URL, params)

        if data is None:
            print(f"Could not retrieve {sector} data.")
            break
        # converts to table and cleans it up
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        table["sector"] = sector

        tables.append(table)

    if len(tables) == len(TOPICS):
        combined_table = pd.concat(tables, ignore_index=True)
        # prints a quick preview of the top rows
        print("Technology Repository Data")
        print(combined_table.head())
        print(combined_table["sector"].value_counts())
        # saves the cleaned data to disk
        save_data(combined_table, RAW_FILE)