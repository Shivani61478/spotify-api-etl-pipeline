import os
import pandas as pd
from datetime import datetime
import datetime
import sqlalchemy
from sqlalchemy import create_engine
import sqlite3

# Import Spotify authentication
from spotify_auth import sp

# Database connection location
DATABASE_LOCATION = "sqlite:///my_played_tracks.sqlite"


# ----------------------------- # AUTHENTICATION # -----------------------------
print("Authentication successful!")

user = sp.current_user()

print(user)


# ----------------------------- # EXTRACT # -----------------------------

# Extract recently played songs from Spotify API
results = sp.current_user_recently_played(limit=30)



# ----------------------------- # TRANSFORM # -----------------------------

def check_if_valid_data(df: pd.DataFrame) -> bool:
    if df.empty:
        print("No songs downloaded. Finishing execution")
        return False
    
    if pd.Series(df["played_at"]).is_unique:
        pass
    else:
        raise Exception("Primary key is violated. Duplicate entries found.")
    
    if df.isnull().values.any():
        raise Exception("Null values found.")
    
    # Create yesterday timestamp
    yesterday = datetime.datetime.now() - datetime.timedelta(days = 1)
    yesterday = yesterday.replace(hour = 0, minute = 0, second = 0, microsecond = 0)

    


today = datetime.datetime.now()
yesterday = today - datetime.timedelta(days=1)
yesterday_unix_timestamp = int(yesterday.timestamp()) * 1000


song_names = []
artist_names = []
played_at_list = []
timestamps = []

# Extract required fields from raw JSON data
for song in results["items"]:
    song_names.append(song["track"]["name"])
    artist_names.append(song["track"]["album"]["artists"][0]["name"])
    played_at_list.append(song["played_at"])
    timestamps.append(song["played_at"][0:10])


song_dict = {
    "song_name": song_names,
    "artist_name": artist_names,
    "played_at": played_at_list,
    "timestamp": timestamps
}


song_df = pd.DataFrame(song_dict, columns = ["song_name", "artist_name", "played_at", "timestamp"])
print(song_df)
    

# Validate transformed data
if check_if_valid_data(song_df):
    print("Data valid, proceed to Load stage.")




# ----------------------------- # LOAD # -----------------------------

# Create database engine connection
engine = sqlalchemy.create_engine(DATABASE_LOCATION)
conn = sqlite3.connect('my_played_tracks.sqlite')
cursor = conn.cursor()


# Create table if not exists
sql_query = """
CREATE TABLE IF NOT EXISTS my_played_tracks(
    song_name VARCHAR(200),
    artist_name VARCHAR(200),
    played_at VARCHAR(200),
    timestamp VARCHAR(200),
    CONSTRAINT primary_key_constraint PRIMARY KEY (played_at)
    )
    """

cursor.execute(sql_query)
print("Database opened successfully")

# Load dataframe into SQLite database
try:
    song_df.to_sql("my_played_tracks", engine, index = False, if_exists="append")
except:
    print("Data already exists in the database")

    conn.close()
    print("Database closed successfully")