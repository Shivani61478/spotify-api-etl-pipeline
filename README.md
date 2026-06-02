# Spotify ETL Pipeline 🎵

A beginner-friendly Data Engineering project that extracts recently played songs from the Spotify API, transforms the raw JSON data using Pandas, and loads it into a SQLite database.

---

# Table of Contents

* [Overview](#overview)
* [Tech Stack](#tech-stack)
* [Project Workflow](#project-workflow)
* [Project Output & Results](#project-output--results)
* [Project Structure](#project-structure)
* [How to Run](#how-to-run)
* [Future Improvements](#future-improvements)

---

# Overview

This project was built to understand the basics of an ETL pipeline using real Spotify listening data.

The pipeline:

* Extracts recently played songs from Spotify API
* Transforms and validates the raw data using Pandas
* Loads the cleaned data into SQLite

---

# Tech Stack

* Python
* Spotify API
* Spotipy
* Pandas
* SQLite

---

# Project Workflow

```text
Spotify API
    ↓
Extract Raw JSON Data
    ↓
Transform & Validate Data
    ↓
Load into SQLite Database
```

---

# Project Output & Results

Here is a live preview of the project extracting and processing my Spotify data pipeline:

### Data Extraction Output
![Spotify Pipeline Execution](screenshots/terminal.png)

### Database Storage Preview
![SQLite Database Records](screenshots/database.png)

---

# Project Structure

```text
spotify-etl-pipeline/
│
├── .vscode/
│   └── settings.json       # Stores your private Spotify API environment variables
│
├── screenshots/            # Stores output previews for documentation
│   ├── database.png        # Screenshot showing the SQL database records
│   └── terminal.png        # Screenshot showing successful terminal execution
│
├── main.py                 # Core ETL pipeline logic
├── spotify_auth.py         # Handles Spotify API authentication
├── requirements.txt        # Python libraries required for execution
├── README.md               # Project documentation
└── .gitignore              # Ignores unnecessary and sensitive files


---
#  How to Run

## Clone Repository
```bash
git clone https://github.com/Shivani61478/spotify-api-etl-pipeline.git
```
## Install Dependencies
```bash
pip install -r requirements.txt
```
## Configure Private Spotify Credentials
To protect your system from credentials leaks, create a `.vscode` directory at the root level of your project and add a `settings.json` file to inject your tokens into the environment securely:

```json
{
    "terminal.integrated.env.windows": {
        "SPOTIPY_CLIENT_ID": "your_actual_client_id_here",
        "SPOTIPY_CLIENT_SECRET": "your_actual_client_secret_here",
        "SPOTIPY_REDIRECT_URI": "http://localhost:8888/callback"
    }
}
```
## Run Project
```bash
python main.py
```
---
# Future Improvements

* PostgreSQL Integration
* Apache Airflow Scheduling
* Dashboard Visualization
* Cloud Deployment

---

# Author

### Shivani Jaiswal
     Data Engineer
