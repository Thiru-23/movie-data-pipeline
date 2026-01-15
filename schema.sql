CREATE TABLE IF NOT EXISTS movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT,
    release_year INTEGER,
    director TEXT,
    popularity REAL
);

CREATE TABLE IF NOT EXISTS ratings (
    rating_id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    rating REAL,
    FOREIGN KEY(movie_id) REFERENCES movies(movie_id)
);

CREATE TABLE IF NOT EXISTS genres (
    movie_id INTEGER,
    genre TEXT,
    FOREIGN KEY(movie_id) REFERENCES movies(movie_id)
);
