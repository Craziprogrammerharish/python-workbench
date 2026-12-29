## Exercise 36 - Designing and Debugging



# Game flow: Control Room -> Server Room -> Recovery

def control_room():
    print("Welcome to the AI Research Lab.")
    print("1. Enter server room")
    print("2. Exit")

    choice = input("> ")

    if choice == "1":
        server_room()
    elif choice == "2":
        print("Game over.")
    else:
        print("Invalid choice.")
        control_room()


def server_room():
    print("The AI server has stopped working.")

    attempts = 3

    # Allow three attempts to enter the access code.
    while attempts > 0:

        password = input("Enter access code: ")

        if password == "1234":
            recovery_room()
            return
        else:
            attempts -= 1
            print(f"Attempts remaining: {attempts}")

    print("Access denied. Game over.")


def recovery_room():
    print("1. Restart the server")
    print("2. Shut down the server")

    choice = input("> ")

    if choice == "1":
        print("Server restored successfully. You win!")
    elif choice == "2":
        print("Server shut down. Game over.")
    else:
        print("Invalid choice.")
        recovery_room()


# Start the game.
control_room()

# No standalone program in the book.
# Draw a map for your own game, then write its rooms and choices.
# Use functions, loops and conditions. Test and debug one part at a time.
