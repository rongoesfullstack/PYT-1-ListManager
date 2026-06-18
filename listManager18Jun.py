# ==========================================
# GROCERY LIST MANAGER
# ==========================================


# ------------------------------------------
# LOAD LIST FROM FILE
# ------------------------------------------
# Reads saved items from file and returns them as a list
# If file does not exist, returns an empty list
def load_list():

    grocery_list = []

    try:
        file = open("savedList18Jun.txt", "r")

        # Read each line from file and remove newline characters
        for line in file:
            grocery_list.append(line.strip())

        file.close()

    except FileNotFoundError:
        grocery_list = []

    return grocery_list


# ------------------------------------------
# SAVE LIST TO FILE
# ------------------------------------------
# Writes the current list into the file (overwrites old data)
def save_list(grocery_list):

    file = open("savedList18Jun.txt", "w")

    for item in grocery_list:
        file.write(item + "\n")

    file.close()


# ------------------------------------------
# DISPLAY LIST
# ------------------------------------------
# Shows all items in the list in a clean format
def display_list(grocery_list):

    print("\n===================================")
    print("          GROCERY LIST")
    print("===================================")

    # If list is empty, show message
    if len(grocery_list) == 0:
        print("Your list is empty.")

    else:
        # Print each item with numbering
        for i in range(len(grocery_list)):
            print(f"{i + 1}. {grocery_list[i]}")

    print("===================================\n")


# ------------------------------------------
# ADD ITEMS
# ------------------------------------------
# Lets user add multiple items before returning to menu
def add_items(grocery_list):

    adding = True

    while adding:

        item = input("Enter an item to add: ")

        # Prevent blank input
        if item != "":
            grocery_list.append(item)
            print(item, "was added.")

        display_list(grocery_list)

        # Validate yes/no input
        valid_answer = False

        while not valid_answer:

            answer = input("Add another item? (y/n): ").lower()

            if answer == "y":
                valid_answer = True

            elif answer == "n":
                valid_answer = True
                adding = False

            else:
                print("Please enter y or n.")

    save_list(grocery_list)


# ------------------------------------------
# REMOVE ITEMS
# ------------------------------------------
# Lets user remove multiple items
def remove_items(grocery_list):

    removing = True

    while removing:

        display_list(grocery_list)

        choice = int(input("Enter item number to remove: "))

        # Validate item number
        if 1 <= choice <= len(grocery_list):
            removed = grocery_list.pop(choice - 1)
            print(removed, "was removed.")

        else:
            print("Invalid item number.")

        display_list(grocery_list)

        answer = input("Remove another item? (y/n): ").lower()

        if answer == "n":
            removing = False

    save_list(grocery_list)


# ------------------------------------------
# EDIT ITEMS
# ------------------------------------------
# Lets user change existing items
def edit_items(grocery_list):

    editing = True

    while editing:

        display_list(grocery_list)

        choice = int(input("Enter item number to edit: "))

        # Validate selection
        if 1 <= choice <= len(grocery_list):

            new_item = input("Enter new item: ")

            grocery_list[choice - 1] = new_item

            print("Item updated.")

        else:
            print("Invalid item number.")

        display_list(grocery_list)

        answer = input("Edit another item? (y/n): ").lower()

        if answer == "n":
            editing = False

    save_list(grocery_list)


# ------------------------------------------
# MOVE ITEMS
# ------------------------------------------
# Lets user move items to a new position
def move_items(grocery_list):

    moving = True

    while moving:

        display_list(grocery_list)

        old_position = int(input("Move which item number? "))
        new_position = int(input("Move to which position? "))

        # Validate positions
        if (1 <= old_position <= len(grocery_list)
                and 1 <= new_position <= len(grocery_list)):

            item = grocery_list.pop(old_position - 1)
            grocery_list.insert(new_position - 1, item)

            print("Item moved.")

        else:
            print("Invalid position.")

        display_list(grocery_list)

        answer = input("Move another item? (y/n): ").lower()

        if answer == "n":
            moving = False

    save_list(grocery_list)


# ------------------------------------------
# SORT LIST A-Z (NEW FEATURE)
# ------------------------------------------
# Sorts the grocery list alphabetically
def sort_list(grocery_list):

    grocery_list.sort()

    print("\nList sorted alphabetically (A-Z).")

    display_list(grocery_list)

    save_list(grocery_list)


# ------------------------------------------
# DISPLAY MENU
# ------------------------------------------
# Shows available options to the user
def display_menu():

    print("===================================")
    print("      GROCERY LIST MANAGER")
    print("===================================")
    print("1. View List")
    print("2. Add Items")
    print("3. Remove Items")
    print("4. Edit Items")
    print("5. Move Items")
    print("6. Sort List (A-Z)")
    print("7. Exit")
    print("===================================")


# ------------------------------------------
# MAIN PROGRAM LOOP
# ------------------------------------------
def main():

    grocery_list = load_list()

    running = True

    while running:

        display_menu()

        choice = input("Choose an option: ")

        # FIXED OPTION 1 (clear + pause so user can SEE output)
        if choice == "1":
            print("\nYOU SELECTED: VIEW LIST\n")
            display_list(grocery_list)
            input("Press Enter to return to menu...")

        elif choice == "2":
            add_items(grocery_list)

        elif choice == "3":
            remove_items(grocery_list)

        elif choice == "4":
            edit_items(grocery_list)

        elif choice == "5":
            move_items(grocery_list)

        elif choice == "6":
            sort_list(grocery_list)

        elif choice == "7":
            save_list(grocery_list)
            print("List saved. Goodbye!")
            running = False

        else:
            print("Invalid option. Try again.")


# ------------------------------------------
# START PROGRAM
# ------------------------------------------
main()