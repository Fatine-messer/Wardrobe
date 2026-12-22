import sqlite3
from data_layer.database import create_tables


def add_example_data():

    db_path = "wardrobe.db"
    create_tables(db_path)

    clothes = [
        ("White Shirt", "Shirt", "Summer", 1),
        ("Blue Jeans", "Pants", "All Seasons", 1),
        ("Black Dress", "Dress", "Summer", 1),
        ("White Sneakers", "Shoes", "All Seasons", 0),
        ("Winter Jacket", "Jacket", "Winter", 1),
        ("Pink Hoodie", "Hoodie", "Winter", 0),
        ("Black Skirt", "Skirt", "Summer", 1),
        ("Grey Sweater", "Sweater", "Winter", 1),
        ("Beige Coat", "Coat", "Autumn", 0),
        ("Blue T-Shirt", "T-Shirt", "Summer", 1),
        ("Black Boots", "Shoes", "Winter", 1),
        ("Green Cardigan", "Cardigan", "Spring", 0)
    ]

    outfits = [
        ("School Day", "Casual"),
        ("Dinner Outfit", "Formal"),
        ("Weekend Look", "Everyday"),
        ("Summer Outfit", "Holiday"),
        ("Winter Outfit", "Everyday")
    ]

    with sqlite3.connect(db_path) as connection:

        cursor = connection.cursor()

        for name, type_clothes, season, washed in clothes:

            cursor.execute("""
                INSERT INTO clothes
                (name, type_clothes, season, washed)

                SELECT ?, ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM clothes
                    WHERE name = ?
                )
            """, (name, type_clothes, season, washed, name))

        for name, occasion in outfits:

            cursor.execute("""
                INSERT INTO outfits (name, occasion)

                SELECT ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM outfits
                    WHERE name = ?
                )
            """, (name, occasion, name))

        connection.commit()

    print("Example data added.")


if __name__ == "__main__":
    add_example_data()