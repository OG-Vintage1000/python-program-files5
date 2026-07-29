new_task = []

def addon():

    while True:
        # must establish string input to exit first
        inside = (input("Enter an integer value or type 'exit' to quit: "))

        if inside.lower() == "exit":
            break

        try:
            item = int(inside)
            # here, need input as integer; gives exception if char, string, or float
            new_task.append(item)
        except ValueError:
            print("Invalid input. Please try again.")

    print(new_task)
    print()

def remove():
    print(new_task)
    try:
        num = int(input("Choose an index to remove: "))
        new_task.pop(num)
        print(new_task)
    except IndexError:
        print("Error: List index does not exist. Please try again.")

    print()

def display():
    print(new_task)
    print()

def manager():

    while True:
        print("Select from the following options: \n"
              "(A) Add an integer\n"
              "(R) Remove a number\n"
              "(D) Display the list\n"
              "(Q) Quit\n")

        choice = input("Please enter your choice (A/R/D/Q): ")
        if choice == "A":
            addon()                         # executes this append function
        elif choice == "R":
            remove()                        # executes this delete function
        elif choice == "D":
            display()                       # executes this listing function
        elif choice == "Q":
            print("Quitting...")            # quits this function
            break
        else:
            print("Invalid input. Please try again.")

manager()


