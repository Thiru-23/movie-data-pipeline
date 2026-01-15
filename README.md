Movie Data Pipeline – Data Engineering Assignment
Overview

This project is a simple data pipeline created to understand how movie data can be collected, processed, and stored for analytics.
The pipeline reads movie and rating data from CSV files, enriches movie information using an external movie API, and loads the processed data into a relational database.

Initially, the assignment suggested using the OMDb API. However, during implementation, the OMDb API key was not being generated successfully. To continue the task without blocking progress, I used the TMDb (The Movie Database) API, which provides similar and reliable movie metadata.

-----------------------------------------------------------------------------------------------------------------------------------------------

Tools and Technologies Used

Python
Pandas
Requests
SQLite
TMDb API
DB Browser for SQLite

-----------------------------------------------------------------------------------------------------------------------------------------------

Project Structure

movie-data-pipeline/
│── etl.py
│── schema.sql
│── queries.sql
│── movies.db
│── movies.csv
│── ratings.csv
│── README.md

-----------------------------------------------------------------------------------------------------------------------------------------------

How to Run the Project

Step 1: Install Required Libraries
pip install pandas requests



Step 2: Get TMDb API Key

Create an account at https://www.themoviedb.org
Go to Settings → API
Generate an API key
Add the API key inside etl.py


Step 3: Run the ETL Script
python etl.py

After successful execution, the database (movies.db) will be created and populated.



Step 4: Run SQL Queries

Open movies.db using DB Browser for SQLite
Go to Execute SQL
Paste queries from queries.sql
Execute and view results

-----------------------------------------------------------------------------------------------------------------------------------------------

Database Design

The database contains three tables:

movies – stores movie details like title, release year, and director

ratings – stores user ratings for each movie
genres – stores genres in a normalized format

-----------------------------------------------------------------------------------------------------------------------------------------------

Design Decisions and Assumptions

SQLite was used for simplicity and easy setup

Although OMDb API was suggested, it could not be used due to API key generation issues

TMDb API was chosen as an alternative because it provides reliable movie metadata

API enrichment was limited to a subset of movies to avoid long execution time and rate limits

Missing or unmatched API results are handled safely with default values

The pipeline is safe to run multiple times

-----------------------------------------------------------------------------------------------------------------------------------------------

Challenges Faced and How I Solved Them

OMDb API Key Issue
The OMDb API key could not be generated successfully. To avoid blocking the assignment, I switched to TMDb API, which offers similar data and better reliability.

API Delays and Rate Limits
Calling the API for all movies caused delays. I limited the number of API calls and added timeouts to handle slow responses.

Database Lock Errors
This happened due to improper connection handling. I fixed it by managing commits properly and closing the database connection correctly.