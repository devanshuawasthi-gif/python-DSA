# ---------------- COMPANY LOGIN SYSTEM USING HASHING ----------------

users = {
    "admin": "admin123",
    "devansh": "python123",
    "rahul": "rahul@123",
    "priya": "priya@123"
}

while True:

    print("\n========== COMPANY LOGIN SYSTEM ==========")
    print("1. Display All Users")
    print("2. Register User")
    print("3. Login")
    print("4. Search User")
    print("5. Update Password")
    print("6. Delete User")
    print("7. Count Total Users")
    print("8. Display Usernames")
    print("9. Display Passwords")
    print("10. Display Username & Password")
    print("11. Clear All Users")
    print("12. Exit")

    choice = int(input("\nEnter Your Choice: "))

    # ----------------------------------------------------
    # Display All Users
    # ----------------------------------------------------
    if choice == 1:
        print("\nAll Users:")
        print(users)

    # ----------------------------------------------------
    # Register User (Insert)
    # ----------------------------------------------------
    elif choice == 2:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username in users:
            print("Username already exists.")
        else:
            users[username] = password
            print("Registration Successful.")

    # ----------------------------------------------------
    # Login (Search + Access)
    # ----------------------------------------------------
    elif choice == 3:
        username = input("Enter Username: ")
        password = input("Enter Password: ")

        if username in users:
            if users[username] == password:
                print("Login Successful.")
            else:
                print("Incorrect Password.")
        else:
            print("User Not Found.")

    # ----------------------------------------------------
    # Search User
    # ----------------------------------------------------
    elif choice == 4:
        username = input("Enter Username: ")

        if username in users:
            print("User Found.")
            print("Password:", users[username])
        else:
            print("User Not Found.")

    # ----------------------------------------------------
    # Update Password
    # ----------------------------------------------------
    elif choice == 5:
        username = input("Enter Username: ")

        if username in users:
            new_password = input("Enter New Password: ")
            users[username] = new_password
            print("Password Updated Successfully.")
        else:
            print("User Not Found.")

    # ----------------------------------------------------
    # Delete User
    # ----------------------------------------------------
    elif choice == 6:
        username = input("Enter Username: ")

        if username in users:
            del users[username]
            print("User Deleted Successfully.")
        else:
            print("User Not Found.")

    # ----------------------------------------------------
    # Count Users
    # ----------------------------------------------------
    elif choice == 7:
        print("Total Users:", len(users))

    # ----------------------------------------------------
    # Display Usernames
    # ----------------------------------------------------
    elif choice == 8:
        print("\nUsernames:")
        for username in users.keys():
            print(username)

    # ----------------------------------------------------
    # Display Passwords
    # ----------------------------------------------------
    elif choice == 9:
        print("\nPasswords:")
        for password in users.values():
            print(password)

    # ----------------------------------------------------
    # Display Username & Password
    # ----------------------------------------------------
    elif choice == 10:
        print("\nUsers Information:")
        for username, password in users.items():
            print(username, ":", password)

    # ----------------------------------------------------
    # Clear All Users
    # ----------------------------------------------------
    elif choice == 11:
        users.clear()
        print("All Users Deleted.")

    # ----------------------------------------------------
    # Exit
    # ----------------------------------------------------
    elif choice == 12:
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")