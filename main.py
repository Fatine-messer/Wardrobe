from data_layer.database import create_tables
from ui_layer.menu import start_menu

def main():
    create_tables("wardrobe.db")
    start_menu()
    
    
    
if __name__ == "__main__":
    main()
    
