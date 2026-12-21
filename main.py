import sqlite3

from data_layer.database import create_tables

def main():
    create_tables("wardrobe.db")
    with sqlite3.connect("wardrobe.db") as connection:
        cursor = connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        print(cursor.fetchall())
    print("Database aangemaakt")
    
if __name__ == "__main__":
    main()
    
