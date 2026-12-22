from data_layer.database import create_tables
from ui_layer.menu import start_menu
from settings import DB_PATH


def main():
    create_tables(DB_PATH)
    start_menu(DB_PATH)
    
    
    
if __name__ == "__main__":
    main()
    
