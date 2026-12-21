import sqlite3

def create_tables(db_path):
    with sqlite3.connect(db_path) as connection:
        cursor = connection.cursor()
        query = """
                CREATE TABLE IF NOT EXISTS clothes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                type_clothes TEXT NOT NULL,
                season TEXT NOT NULL,
                washed INTEGER NOT NULL DEFAULT 0
                    )
                """
        query_twee = """
                CREATE TABLE IF NOT EXISTS outfits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL, 
                occasion TEXT NOT NULL
                    )
                """
        cursor.execute(query)
        cursor.execute(query_twee)
        connection.commit()
        
    
