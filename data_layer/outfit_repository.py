import sqlite3


class OutfitRepository:

    def __init__(self, db_path):
        self.db_path = db_path



    def add_outfit(self, outfit):
        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                query = """
                INSERT INTO outfits (name, occasion)
                VALUES (?, ?)
                """

                cursor.execute(query, (outfit.name, outfit.occasion))
                connection.commit()

        except sqlite3.Error as e:
            print(f"Database fout: {e}")



    def search_outfit(self, keyword):
        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                query = """
                SELECT id, name, occasion
                FROM outfits
                WHERE name LIKE ?
                """

                cursor.execute(query, (f"%{keyword}%",))
                return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return []




    def list_outfits(self):
        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                query = """
                SELECT id, name, occasion
                FROM outfits
                """

                cursor.execute(query)
                return cursor.fetchall()

        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return []



    def delete_outfit(self, outfit_id):
        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                query = """
                DELETE FROM outfits
                WHERE id = ?
                """

                cursor.execute(query, (outfit_id,))
                connection.commit()

                return cursor.rowcount

        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return 0



    def update_outfit(self, outfit_id, name=None, occasion=None):
        changes = []
        parameters = []

        if name is not None:
            changes.append("name = ?")
            parameters.append(name)

        if occasion is not None:
            changes.append("occasion = ?")
            parameters.append(occasion)

        if not changes:
            return 0

        parameters.append(outfit_id)

        query = f"""
        UPDATE outfits
        SET {', '.join(changes)}
        WHERE id = ?
        """

        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                cursor.execute(query, tuple(parameters))
                connection.commit()

                return cursor.rowcount

        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return 0



    def random_outfit(self):
        try:
            with sqlite3.connect(self.db_path) as connection:
                cursor = connection.cursor()

                query = """
                SELECT id, name, occasion
                FROM outfits
                ORDER BY RANDOM()
                LIMIT 1
                """

                cursor.execute(query)
                return cursor.fetchone()

        except sqlite3.Error as e:
            print(f"Database fout: {e}")
            return None