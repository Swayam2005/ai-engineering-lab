
from api import (
    fetch_all_users,
    fetch_user_by_id,
    save_users_to_file,
    load_users_from_file
)


def display_menu():
    print("\n===== USER INFORMATION MANAGER =====")
    print("1. Fetch all users")
    print("2. Search user by ID")
    print("3. Save users to JSON")
    print("4. Read users from JSON")
    print("5. Exit")


def main():
    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            users = fetch_all_users()

            if users is not None:
                print(f"\nTotal Users: {len(users)}")

                for user in users:
                    print("\n----------------------------")
                    print("ID:", user["id"])
                    print("Name:", user["name"])
                    print("Email:", user["email"])

        elif choice == "2":
            try:
                user_id = int(input("Enter User ID: "))

                if user_id < 1:
                    print("User ID must be greater than 0.")
                    continue

                user = fetch_user_by_id(user_id)

                if user is not None:
                    print("\n===== USER DETAILS =====")
                    print("ID:", user["id"])
                    print("Name:", user["name"])
                    print("Username:", user["username"])
                    print("Email:", user["email"])
                    print("Phone:", user["phone"])
                    print("Website:", user["website"])
                    print("City:", user["address"]["city"])
                else:
                    print("User not found.")

            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == "3":
            users = fetch_all_users()

            if users is not None:
                save_users_to_file(users)

        elif choice == "4":
            users = load_users_from_file()

            if users is not None:
                print(f"\nTotal Saved Users: {len(users)}")

                for user in users:
                    print(f"{user['id']}. {user['name']}")

        elif choice == "5":
            print("\nExiting User Information Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
