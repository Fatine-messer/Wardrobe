import sqlite3




class ClothingRepository:
    
    def __init__(self, db_path):
        self.db_path = db_path
        
    
    def add_clothes(self, clothes):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = """
                INSERT INTO clothes (name, type_clothes, season, washed)
                VALUES (?,?,?,?)
                """
                parameters = (
                    clothes.name,
                    clothes.type_clothes,
                    clothes.season,
                    clothes.washed,
                )
                cursor.execute(query, parameters)
                dbconnectie.commit()
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            
            
    
    def search_clothes(self, keyword):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = """
                SELECT id, name, type_clothes, season, washed
                FROM clothes
                WHERE name LIKE ?
                """
                cursor.execute(query, (f"%{keyword}%",))
                rows = cursor.fetchall()
                return rows
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
    
    def delete_clothes(self, clothes_id):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = "DELETE FROM clothes WHERE id = ?"
                cursor.execute(query,(clothes_id,))
                dbconnectie.commit()
                return cursor.rowcount
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
    
    def update_clothes(self, clothes_id, name=None, type_clothes=None, season=None, washed=None):
        checks = [
            ("name = ?", name),
            ("type_clothes = ?", type_clothes),
            ("season = ?", season),
            ("washed = ?", washed),
        ]
        change = []
        parameters = []

        for col, value in checks:
            if value is not None:
                change.append(col)
                parameters.append(value)

        if not change:
            return 0

        parameters.append(clothes_id)
        query = f"UPDATE clothes SET {', '.join(change)} WHERE id = ?"

        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                cursor.execute(query, tuple(parameters))
                dbconnectie.commit()
                return cursor.rowcount
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return 0
    
    def list_clothes(self):
        try: 
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = "SELECT id, name, type_clothes, season, washed FROM clothes"
                cursor.execute(query)
                rows = cursor.fetchall()
                return rows
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
    
    def wash_clothes(self, clothes_id):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = "UPDATE clothes SET washed = ? WHERE id = ?"
                cursor.execute(query,(1, clothes_id))
                dbconnectie.commit()
                rows = cursor.rowcount
                return rows
        except sqlite3.Error as e: 
            print(f"Database fout: {e}")
    
    def washed_clothes(self):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = "SELECT id, name, type_clothes, season, washed FROM clothes WHERE washed = ?"
                cursor.execute(query,(1,))
                rows = cursor.fetchall()
                return rows
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
    
    def dirty_clothes(self):
        try:
            with sqlite3.connect(self.db_path) as dbconnectie:
                cursor = dbconnectie.cursor()
                query = "SELECT id, name, type_clothes, season, washed FROM clothes WHERE washed = ?"
                cursor.execute(query,(0,))
                rows = cursor.fetchall()
                return rows
        except sqlite3.Error as e:
            print(f"Database fout: {e}")
    