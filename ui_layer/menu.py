from service_layer.wardrobe_service import Wardrobe
from service_layer.outfit_service import OutfitService
from Domain.clothing import Clothes
from Domain.outfit import Outfit
import csv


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
    wardrobe = Wardrobe("wardrobe.db")
    outfit_service = OutfitService("wardrobe.db")
    
    while True:
        show_menu()
        
        choice = input("\nChoose an option: ").strip()
        
        if (choice == "0"):
            print("Goodbye.")
            break
        
        elif (choice == "1"):
            name = input("Clothing name: ")
            type_clothes = input("Clothing type: ")
            season = input("Season: ")
            washed = input("Washed? (yes/no): ").strip().lower() == "yes"
        
            clothes = Clothes(None, name, type_clothes, season, washed)
        
            wardrobe.add_clothes(clothes)
        
            print("Clothing added successfully!")
            
            
            
        elif (choice == "2"):
            clothes = wardrobe.list_clothes()

            if clothes:
                for item in clothes:
                    print(item)
            else:
                print("Your wardrobe is empty.")
        
        
        elif (choice == "3"):
            keyword = input("Search clothing name: ").strip()
            
            results = wardrobe.search_clothes(keyword)
            
            if results:
                for item in results:
                    print(item)
            else: 
                print("No clothes found.")
            
            
            
        elif (choice == "4"):
            try:
                clothes_id = int(input("Clothing ID: "))
        
                name = input("New name (Enter to skip): ").strip()
                type_clothes = input("New type (Enter to skip): ").strip()
                season = input("New season (Enter to skip): ").strip()
                washed = input("Washed? (yes/no, Enter to skip): ").strip().lower()

                if washed == "":
                    washed_value = None
                elif washed == "yes":
                    washed_value = True
                elif washed == "no":
                    washed_value = False
                else:
                    print("Invalid washed value.")
                    continue

                result = wardrobe.update_clothes(
                    clothes_id,
                    name=name or None,
                    type_clothes=type_clothes or None,
                    season=season or None,
                    washed=washed_value
                )

                if result:
                    print("Clothing updated successfully!")
                else:
                    print("No clothing updated.")

            except ValueError:
                print("Please enter a valid ID.")
    
            
        elif (choice == "5"):
            try:
                clothes_id = int(input("Clothing ID to delete: "))
        
                result = wardrobe.delete_clothes(clothes_id)
        
                if result:
                    print("Clothing deleted successfully!")
                else:
                    print("Clothing not found.")

            except ValueError:
                print("Please enter a valid ID.")
            
            
        elif (choice == "6"):
            try:
                clothes_id = int(input("Clothing ID to wash: "))
        
                result = wardrobe.wash_clothes(clothes_id)
        
                if result:
                    print("Clothing marked as washed!")
                else:
                    print("Clothing not found.")
        
            except ValueError:
                print("Please enter a valid ID.")

        
        elif (choice == "7"):
            clothes = wardrobe.washed_clothes()
            
            if clothes:
                for item in clothes:
                    print(item)
            else:
                print("No washed clothes found.")
        
        
        elif (choice == "8"):
            clothes = wardrobe.dirty_clothes()

            if clothes:
                for item in clothes:
                    print(item)
            else:
                    print("No dirty clothes found.")
            
        
        elif (choice == "9"):
            name = input("Outfit name: ")
            occasion = input("ocassion: ")
        
            outfit = Outfit(None, name, occasion)
            
            outfit_service.add_outfit(outfit)
        
            print("Outfit added successfully!")
            
            
        
        elif (choice == "10"):
            outfits = outfit_service.list_outfits()

            if outfits:
                for outfit in outfits:
                    print(outfit)
            else:
                print("Your wardrobe is empty.")
        
        elif (choice == "11"):
            keyword = input("Search outfit name: ").strip()
            
            results = outfit_service.search_outfit(keyword)
            
            if results:
                for outfit in results:
                    print(outfit)
            else: 
                print("No outfit found.")
    
        
        elif (choice == "12"):
            try:
                outfit_id = int(input("Outfit ID: "))
        
                name = input("New name (Enter to skip): ").strip()
                occasion  = input("New type (Enter to skip): ").strip()


                result = outfit_service.update_outfit(
                    outfit_id,
                    name=name or None,
                    occasion =occasion  or None,
                )

                if result:
                    print("Outfit updated successfully!")
                else:
                    print("No Outfit updated.")

            except ValueError:
                print("Please enter a valid ID.")
        
        elif (choice == "13"):
            try:
                outfit_id = int(input("Outfit ID to delete: "))
        
                result = outfit_service.delete_outfit(outfit_id)
        
                if result:
                    print("Outfit deleted successfully!")
                else:
                    print("Outfit not found.")

            except ValueError:
                print("Please enter a valid ID.")
        
        elif (choice == "14"):
            outfit = outfit_service.random_outfit()
        
            if outfit:
                print(f"Your random outfit: {outfit}")
            else:
                print("No outfits available.")
        
        elif (choice == "15"):
            clothes = wardrobe.list_clothes()

            if clothes is None:
                print("Could not retrieve clothes.")
                   
            else:
                with open("wardrobe_report.csv", "w", newline="", encoding="utf-8") as file:
                   writer = csv.writer(file)
        
                   writer.writerow(["ID", "Name", "Type", "Season", "Washed"])
                   writer.writerows(clothes)
        
                print("Wardrobe exported successfully!")

