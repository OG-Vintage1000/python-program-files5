# Note: This is an incomplete listmanager file
new_list = []
running = True

def menu():
    print("List editor - Choose an option:\n" \
    "1. Add a number to the list\n" \
    "2. Remove a number from the list\n" \
    "3. Display your current list\n" \
    "4. Quit")

def add_num():
    num = int(input("Give me a number: "))
    new_list.append(num)
    print(f"The updated list is {new_list}.")

def rem_num():
    index = int(input("Choose an index to remove a value: "))
    new_list.pop(index)
    print(f"The updated list is {new_list}.")

def display():
    if not new_list:
        print("No values in list.")
        return

    print("Current list contents: ")
    for item in new_list:
        print(f"Here is the current list: {item}")

def exit():
    # nonlocal running            # Won't work at this level, nonlocal is not in nested function here
    print("Leaving menu")
    running = False

def list_choices():
    running = True
    while running:
        # Show menu here
        menu()
        # Add contents to a given list
        add_num()
        # Remove contents from a given list
        rem_num()
        # Display contents of a list
        display()
        # Quit
        exit()

        choice = int(input("Select an option from the menu: "))
        if choice == 1:
            add_num()
        elif choice == 2:
            rem_num()
        elif choice == 3:
            display()
        elif choice == 4:
            exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":        
    menu()


