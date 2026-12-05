# Netflix Data Analysis

A Python and MySQL project exploring a public Netflix catalog dataset of 8,807 titles. The goal is to transform raw catalog records into a relational database and answer analytical questions with SQL.

## Project structure

| Path | Purpose |
| --- | --- |
| [data/netflix_titles.csv](data/netflix_titles.csv) | Source dataset |
| [python/clean_import.py](python/clean_import.py) | Data cleaning and database import |
| [sql/01_create_tables.sql](sql/01_create_tables.sql) | Database schema |
| [sql/03_queries.sql](sql/03_queries.sql) | Analytical queries |
| [sql/04_index.sql](sql/04_index.sql) | Index optimization |

## Getting started

Install Python 3 and MySQL. Clone the repository, then install the Python dependencies:

```bash
git clone https://github.com/malikanouranelee/netflix-data-analysis.git
cd netflix-data-analysis
python -m pip install pandas mysql-connector-python
```

Execute `sql/01_create_tables.sql` on a fresh MySQL development instance. Configure your credentials through environment variables: MYSQL_HOST (default localhost), MYSQL_PORT (default 3307), MYSQL_USER (default root), MYSQL_DATABASE (default netflix_db), and required MYSQL_PASSWORD. Set the password locally, never commit it.

Run from the repository root:

```bash
python python/clean_import.py
```

Then run the analytical queries and optionally the index script using MySQL Workbench.

## Relational model

Seven tables: titles, countries, directors, genres, title_country, title_director, title_genre.

## Reported findings

- United States: 3,690 associated titles.
- Production activity peaks between 2018 and 2020, as reported in the original project.
- Additional analyses cover directors, movie duration by country and genre distribution.

Country associations may overlap; these results describe the dataset rather than the current Netflix catalog.

## Techniques

Python, pandas, MySQL, JOIN, CTE, window functions (RANK, SUM OVER), REGEXP_REPLACE and indexes.

Results are retained from the original project and have not been independently recalculated.
