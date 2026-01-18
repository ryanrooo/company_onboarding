from onboarding import Onboarding
from db import DB

while True:
    print('Choose an option:')
    print('1. Onboard a new employee')
    print('2. Offboard an existing employee')
    choice = input('Enter 1 or 2: ').strip()
    if choice == '1':
        user = Onboarding(input("Enter Employee first name: "), input("Enter Employee last name: "), input("Enter Employee salary (optional): "))
        print('Confirm user details:')
        print(f"First Name: {user.first_name}")
        print(f"Last Name: {user.last_name}")
        print(f"Salary: {user.salary if user.salary else 'Not provided'}")
        while True:
            confirm = input("Is the information correct? (y/n): ").lower()
            if confirm == 'y':
                query = user.insert_user_to_db()
                DB.execute_query(query)
                print(f"User {user.first_name} {user.last_name} has been successfully onboarded.")
                break
            elif confirm == 'n':
                print("Let's re-enter the details.")
                break
            else:
                print("Please enter 'y' for yes or 'n' for no.")
        if confirm == 'y':
            break
    elif choice == '2':
        email = input("Enter Employee email to offboard: ").strip()
        user = Onboarding(email=email)
        query = user.delete_user_from_db()
        DB.execute_query(query)
        print(f"User with email {email} has been successfully offboarded.")
        continue
    else:
        print("Invalid choice. Please enter 1 or 2.")