CREATE DATABASE netflix_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE netflix_db;

CREATE TABLE titles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    show_id VARCHAR(20) UNIQUE,
    type VARCHAR(10),
    titre VARCHAR(255),
    date_ajout DATE,
    annee_sortie INT,
    rating VARCHAR(20),
    duree VARCHAR(50),
    description TEXT
);

CREATE TABLE countries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pays VARCHAR(100) UNIQUE
);

CREATE TABLE directors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(255) UNIQUE
);

CREATE TABLE genres (
    id INT AUTO_INCREMENT PRIMARY KEY,
    genre VARCHAR(100) UNIQUE
);

CREATE TABLE title_country (
    title_id INT,
    country_id INT,
    PRIMARY KEY (title_id, country_id),
    FOREIGN KEY (title_id) REFERENCES titles(id),
    FOREIGN KEY (country_id) REFERENCES countries(id)
);

CREATE TABLE title_director (
    title_id INT,
    director_id INT,
    PRIMARY KEY (title_id, director_id),
    FOREIGN KEY (title_id) REFERENCES titles(id),
    FOREIGN KEY (director_id) REFERENCES directors(id)
);

CREATE TABLE title_genre (
    title_id INT,
    genre_id INT,
    PRIMARY KEY (title_id, genre_id),
    FOREIGN KEY (title_id) REFERENCES titles(id),
    FOREIGN KEY (genre_id) REFERENCES genres(id)
);