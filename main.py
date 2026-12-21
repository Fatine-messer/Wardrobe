from data_layer.database import create_tables

def main():
    create_tables("wardrobe.db")
    print("Database aangemaakt")
    
if __name__ == "__main__":
    main()
    
