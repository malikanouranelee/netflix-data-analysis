USE netflix_db;

-- Index pour accélérer les recherches
CREATE INDEX idx_titles_type     ON titles(type);
CREATE INDEX idx_titles_annee    ON titles(annee_sortie);
CREATE INDEX idx_tc_title        ON title_country(title_id);
CREATE INDEX idx_tc_country      ON title_country(country_id);
CREATE INDEX idx_td_title        ON title_director(title_id);
CREATE INDEX idx_td_director     ON title_director(director_id);
CREATE INDEX idx_tg_title        ON title_genre(title_id);
CREATE INDEX idx_tg_genre        ON title_genre(genre_id);