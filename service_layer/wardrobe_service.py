import sqlite3




class Wardrobe:
    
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
            
            
    
    def search_clothes(self):
        pass
    
    def delete_clothes(self):
        pass
    
    def update_clothes(self):
        pass
    
    def list_clothes(self):
        with sqlite3.connect(self.db_path) as dbconnectie:
            cursor = dbconnectie.cursor()
            query = "SELECT id, name, type_clothes, season, washed FROM clothes"
            cursor.execute(query)
            rows = cursor.fetchall()
            return rows
    
    def wash_clothes(self):
        pass
    
    def washed_clothes(self):
        pass
    
    def dirty_clothes(self):
        pass
    
    