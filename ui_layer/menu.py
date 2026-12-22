def menu_line(text):
    print(f"| {text:^28} |")


def show_menu():
    print("\n" + "=" * 32)

    menu_line("MY WARDROBE")
    menu_line("")

    menu_line("CLOTHES")
    menu_line("")
    menu_line("1. Add clothes")
    menu_line("2. View all clothes")
    menu_line("3. Search clothes")
    menu_line("4. Update clothes")
    menu_line("5. Delete clothes")
    menu_line("6. Wash clothes")
    menu_line("7. View washed clothes")
    menu_line("8. View dirty clothes")

    menu_line("")
    menu_line("OUTFITS")
    menu_line("")
    menu_line("9. Add outfit")
    menu_line("10. View all outfits")
    menu_line("11. Search outfit")
    menu_line("12. Update outfit")
    menu_line("13. Delete outfit")
    menu_line("14. Random outfit")

    menu_line("")
    menu_line("REPORTS")
    menu_line("")
    menu_line("15. Export wardrobe to CSV")

    menu_line("")
    menu_line("0. Exit")
    print("=" * 32)



def start_menu():
    while True:
        show_menu()
        
        choice = input("\nChoose an option: ").strip()
        
        if (choice == "0"):
            print("Goodbye.")
        
        elif (choice == "1"):
            print("Add Clothes selected")
            
        elif (choice == "2"):
            print("View clothes selected")
            
        else:
            print("Invalid option.")
