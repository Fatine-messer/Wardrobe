from data_layer.database import create_tables
from data_layer.clothing_repository import ClothingRepository
from Domain.clothing import Clothes

def main():
    create_tables("wardrobe.db")
    repository = ClothingRepository("wardrobe.db")
    
    print(repository.list_clothes())
    print("Database aangemaakt")
    
if __name__ == "__main__":
    main()
    
