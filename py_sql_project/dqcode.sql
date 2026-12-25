CREATE DATABASE IF NOT EXISTS favourite_collection;
USE favourite_collection;

CREATE TABLE IF NOT EXISTS favourites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(10) NOT NULL,
    title VARCHAR(255) NOT NULL,
    creator VARCHAR(255) NOT NULL,
    year INT NOT NULL,
    rating INT NOT NULL
);

CREATE TABLE IF NOT EXISTS watch_list (
    id INT AUTO_INCREMENT PRIMARY KEY,
    type VARCHAR(10) NOT NULL,
    title VARCHAR(255) NOT NULL
);

-- Original project data. Run these INSERT statements only once.
INSERT INTO favourites (type, title, creator, year, rating) VALUES
('MOVIE', 'Interstellar', 'Christopher Nolan', 2014, 9),
('SONG', 'Sivantha kangal', 'Logii', 2022, 9);

INSERT INTO watch_list (type, title) VALUES
('SONG', 'Sivantha kangal'),
('MOVIE', 'doomstay');
