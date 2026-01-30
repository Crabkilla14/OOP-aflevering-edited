import sqlite3
from film import Film


class Database:
    def __init__(self, db_name="film.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS films (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                year INTEGER NOT NULL
            )
        """)
        self.conn.commit()

    
    def insert(self, film: Film):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO films (title, year) VALUES (?, ?)",
            (film.title, film.year)
        )
        self.conn.commit()
        film.id = cursor.lastrowid
        return film

    
    def load_all(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, year FROM films")
        rows = cursor.fetchall()
        return [Film(title, year, film_id) for film_id, title, year in rows]

    
    def load(self, film_id: int):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, title, year FROM films WHERE id = ?",
            (film_id,)
        )
        row = cursor.fetchone()
        if row:
            return Film(row[1], row[2], row[0])
        return None

    
    def update(self, film: Film):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE films SET title = ?, year = ? WHERE id = ?",
            (film.title, film.year, film.id)
        )
        self.conn.commit()

    
    def delete(self, film_id: int):
        cursor = self.conn.cursor()
        cursor.execute(
            "DELETE FROM films WHERE id = ?",
            (film_id,)
        )
        self.conn.commit()
