import os
from pathlib import Path
import pandas as pd
import mysql.connector

# ── 1. CONNEXION À MYSQL
conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    port=int(os.getenv("MYSQL_PORT", "3307")),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.environ["MYSQL_PASSWORD"],
    database=os.getenv("MYSQL_DATABASE", "netflix_db")
)
cursor = conn.cursor()
print("✅ Connexion réussie !")

# ── 2. CHARGEMENT DU CSV
df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "netflix_titles.csv")
print(f"✅ Dataset chargé : {len(df)} lignes")

# ── 3. NETTOYAGE
df['director']   = df['director'].fillna('Unknown')
df['country']    = df['country'].fillna('Unknown')
df['listed_in']  = df['listed_in'].fillna('Unknown')
df['rating']     = df['rating'].fillna('Unknown')
df['date_added'] = df['date_added'].str.strip()
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['date_added'] = df['date_added'].dt.strftime('%Y-%m-%d')
df['date_added'] = df['date_added'].where(df['date_added'].notna(), None)
print("✅ Nettoyage terminé !")

# ── 4. INSÉRER DANS TITLES
print("⏳ Insertion des titres...")
for _, row in df.iterrows():
    cursor.execute("""
        INSERT IGNORE INTO titles (show_id, type, titre, date_ajout, annee_sortie, rating, duree, description)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row['show_id'],
        row['type'],
        row['title'],
        row['date_added'] if pd.notna(row['date_added']) else None,
        int(row['release_year']) if pd.notna(row['release_year']) else None,
        row['rating'],
        row['duration'],
        row['description']
    ))
conn.commit()
print("✅ Titres insérés !")

# ── 5. INSÉRER LES PAYS
print("⏳ Insertion des pays...")
for _, row in df.iterrows():
    cursor.execute("SELECT id FROM titles WHERE show_id = %s", (row['show_id'],))
    result = cursor.fetchone()
    if not result:
        continue
    title_id = result[0]
    pays_list = [p.strip() for p in str(row['country']).split(',')]
    for pays in pays_list:
        if pays == '' or pays == 'nan':
            continue
        cursor.execute("INSERT IGNORE INTO countries (pays) VALUES (%s)", (pays,))
        cursor.execute("SELECT id FROM countries WHERE pays = %s", (pays,))
        country_id = cursor.fetchone()[0]
        cursor.execute("INSERT IGNORE INTO title_country VALUES (%s, %s)", (title_id, country_id))
conn.commit()
print("✅ Pays insérés !")

# ── 6. INSÉRER LES RÉALISATEURS
print("⏳ Insertion des réalisateurs...")
for _, row in df.iterrows():
    cursor.execute("SELECT id FROM titles WHERE show_id = %s", (row['show_id'],))
    result = cursor.fetchone()
    if not result:
        continue
    title_id = result[0]
    directors_list = [d.strip() for d in str(row['director']).split(',')]
    for director in directors_list:
        if director == '' or director == 'nan':
            continue
        cursor.execute("INSERT IGNORE INTO directors (nom) VALUES (%s)", (director,))
        cursor.execute("SELECT id FROM directors WHERE nom = %s", (director,))
        director_id = cursor.fetchone()[0]
        cursor.execute("INSERT IGNORE INTO title_director VALUES (%s, %s)", (title_id, director_id))
conn.commit()
print("✅ Réalisateurs insérés !")

# ── 7. INSÉRER LES GENRES
print("⏳ Insertion des genres...")
for _, row in df.iterrows():
    cursor.execute("SELECT id FROM titles WHERE show_id = %s", (row['show_id'],))
    result = cursor.fetchone()
    if not result:
        continue
    title_id = result[0]
    genres_list = [g.strip() for g in str(row['listed_in']).split(',')]
    for genre in genres_list:
        if genre == '' or genre == 'nan':
            continue
        cursor.execute("INSERT IGNORE INTO genres (genre) VALUES (%s)", (genre,))
        cursor.execute("SELECT id FROM genres WHERE genre = %s", (genre,))
        genre_id = cursor.fetchone()[0]
        cursor.execute("INSERT IGNORE INTO title_genre VALUES (%s, %s)", (title_id, genre_id))
conn.commit()
print("✅ Genres insérés !")

cursor.close()
conn.close()
print("🎉 Import terminé avec succès !")