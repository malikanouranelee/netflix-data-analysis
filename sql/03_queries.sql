USE netflix_db;

-- QUESTION 1 : Quel pays produit le plus de contenus ?
SELECT c.pays, COUNT(*) AS nb_contenus
FROM titles t
JOIN title_country tc ON t.id = tc.title_id
JOIN countries c ON tc.country_id = c.id
GROUP BY c.pays
ORDER BY nb_contenus DESC
LIMIT 10;
-- QUESTION 2 : évolution films vs series par année
SELECT annee_sortie, type, COUNT(*) AS nb
FROM titles
WHERE annee_sortie IS NOT NULL AND annee_sortie >= 2000
GROUP BY annee_sortie, type
ORDER BY annee_sortie;
-- QUESTION 3 : top 10 réalisateurs
WITH classement AS (
    SELECT d.nom, COUNT(*) AS nb_titres,
    RANK() OVER (ORDER BY COUNT(*) DESC) AS position
    FROM directors d
    JOIN title_director td ON d.id = td.director_id
    WHERE d.nom != 'Unknown'
    GROUP BY d.nom
)
SELECT * FROM classement WHERE position <= 10;
-- QUESTION 4 : durée moyenne de films par pays
SELECT c.pays, COUNT(*) AS nb_films,
    ROUND(AVG(CAST(REGEXP_REPLACE(t.duree, '[^0-9]', '') AS UNSIGNED)), 1) AS duree_moyenne_min
FROM titles t
JOIN title_country tc ON t.id = tc.title_id
JOIN countries c ON tc.country_id = c.id
WHERE t.type = 'Movie'
GROUP BY c.pays
HAVING nb_films >= 10
ORDER BY duree_moyenne_min DESC;
-- QUESTION 5 : genres les plus populaire
SELECT g.genre, COUNT(*) AS nb_contenus,
    RANK() OVER (ORDER BY COUNT(*) DESC) AS classement
FROM genres g
JOIN title_genre tg ON g.id = tg.genre_id
GROUP BY g.genre
ORDER BY nb_contenus DESC
LIMIT 15;

