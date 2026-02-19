# Analyse des Données Netflix 🎬

## Description
Analyse d'un dataset public Netflix (8807 titres) avec SQL avancé et Python.
Projet réalisé dans le cadre d'un apprentissage en Data Analysis.

## Technologies utilisées
- MySQL 9.6
- Python 3 (pandas, mysql-connector)
- MySQL Workbench

## Structure du projet
- `data/` : Dataset Netflix (netflix_titles.csv)
- `sql/01_create_tables.sql` : Création des tables
- `sql/03_queries.sql` : Requêtes business
- `sql/04_indexes.sql` : Optimisation des requêtes
- `python/clean_import.py` : Nettoyage et import des données

## Modélisation
Base de données relationnelle avec 7 tables :
- titles, countries, directors, genres
- title_country, title_director, title_genre

## Résultats des analyses
1. **Pays** : Les USA dominent avec 3690 contenus
2. **Évolution** : Pic de production entre 2018 et 2020
3. **Réalisateurs** : Top 10 des plus présents sur la plateforme
4. **Durée** : Durée moyenne des films par pays
5. **Genres** : Classement des genres les plus populaires

## Techniques SQL utilisées
- JOIN complexes
- CTE (WITH)
- Fonctions fenêtres (RANK, SUM OVER)
- REGEXP_REPLACE
- Index pour optimisation