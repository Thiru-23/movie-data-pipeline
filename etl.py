import pandas as pd
import sqlite3
import requests
import time

TMDB_API_KEY = "a00ead3c0fdf694b0be5f5a5675f087f"
DB_NAME = "movies.db"

# ------------------ DB CONNECTION ------------------
conn = sqlite3.connect(DB_NAME, timeout=30)
cursor = conn.cursor()

# ------------------ CREATE TABLES ------------------
with open("schema.sql", "r") as f:
    cursor.executescript(f.read())
conn.commit()

# ------------------ LOAD CSV FILES ------------------
movies_df = pd.read_csv("movies.csv")
ratings_df = pd.read_csv("ratings.csv")

# ------------------ TMDb FUNCTIONS ------------------

def fetch_movie_details(title):
    try:
        search_url = "https://api.themoviedb.org/3/search/movie"
        params = {
            "api_key": TMDB_API_KEY,
            "query": title
        }

        res = requests.get(search_url, params=params, timeout=5)
        if res.status_code != 200:
            return {"director": "Unknown", "popularity": 0}

        data = res.json()
        if not data.get("results"):
            return {"director": "Unknown", "popularity": 0}

        movie_id = data["results"][0]["id"]

        credits_url = f"https://api.themoviedb.org/3/movie/{movie_id}/credits"
        credits = requests.get(
            credits_url,
            params={"api_key": TMDB_API_KEY},
            timeout=5
        ).json()

        director = "Unknown"
        for crew in credits.get("crew", []):
            if crew.get("job") == "Director":
                director = crew.get("name")
                break

        return {"director": director, "popularity": 0}

    except Exception:
        return {"director": "Unknown", "popularity": 0}


# ------------------ INSERT MOVIES ------------------
for _, row in movies_df.head(100).iterrows():
    movie_id = int(row["movieId"])
    title = row["title"]
    genres = row["genres"]

    release_year = None
    if "(" in title:
        release_year = title.split("(")[-1].replace(")", "")

    tmdb_data = fetch_movie_details(title)
    time.sleep(0.2)  # API rate limit

    cursor.execute("""
        INSERT OR IGNORE INTO movies
        (movie_id, title, release_year, director, popularity)
        VALUES (?, ?, ?, ?, ?)
    """, (
        movie_id,
        title,
        release_year,
        tmdb_data["director"],
        tmdb_data["popularity"]
    ))

    for genre in genres.split("|"):
        cursor.execute("""
            INSERT INTO genres (movie_id, genre)
            VALUES (?, ?)
        """, (movie_id, genre))

conn.commit()

# ------------------ INSERT RATINGS ------------------
ratings_df = ratings_df[["movieId", "rating"]]

for _, row in ratings_df.iterrows():
    cursor.execute("""
        INSERT INTO ratings (movie_id, rating)
        VALUES (?, ?)
    """, (int(row["movieId"]), float(row["rating"])))

conn.commit()
conn.close()

print("✅ ETL completed successfully")
