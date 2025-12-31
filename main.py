from database import SessionLocal, engine, base
from crud import create_user, get_users, get_user_by_id, update_user, delete_user

def init_db():
    base.metadata.create_all(bind = engine)

def display_menu():
    print('-'*50)
    print('PRESS 1-6 to perform CRUD operations')
    print('1: Create User')
    print('2: Read all users')
    print('3: Read user by id')
    print('4: Update user by id')
    print('5: Delete user by id')
    print('6: Exit')

def get_int_id(user_id):
    while True:
        try:
            return int(input(user_id))
        except ValueError:
            print('Invalid input, please enter a number only.')

def create_user_menu():
    print('Enter user details')
    name = input('Enter Name: ').strip()
    email = input('Enter Email: ').strip()
    print(f"Creating user with Name: {name} and Email: {email}")
    return name, email

def read_id_user_menu():
    id = get_int_id('Enter id: ')
    return id

def update_user_menu():
    print('Enter id to be updated')
    id = get_int_id('Enter id: ')
    name = input('Enter Name(press enter to skip): ').strip()
    email = input('Enter email(press enter to skip): ').strip()
    return id, name or None, email or None

def delete_user_menu():
    print('Enter id that should be deleted')
    id = get_int_id('Enter id: ')
    print(f'Deleting entry with id: {id}')
    return id

def main():
    print("Initializing the database")
    init_db()
    print("database initialized")
    db = SessionLocal()
    try:
        while True:
            display_menu()
            choice = get_int_id('Enter your choice: ')
            if choice == 1:
                name, email = create_user_menu()
                create_user(db, name, email)
            
            elif choice == 2:
                user_info = get_users(db)
                if not user_info:
                    print('No users found')
                else:
                    for user in user_info:
                        print(user.id, user.name, user.email)
            
            elif choice == 3:
                id = read_id_user_menu()
                user_info = get_user_by_id(db, id)
                if not user_info:
                    print('id not present')
                else:
                    print(user_info.id, user_info.name, user_info.email)

            elif choice == 4:
                id, name, email = update_user_menu()
                update_user(db, id, name, email)
                if not user_info:
                    print('id not present')
                else:
                    print(f'User with id: {id} updated')
            
            elif choice == 5:
                id = delete_user_menu()
                delete_user(db, id)
                if not user_info:
                    print('id not present')
                else:
                    print(f'User with id: {id} deleted')
            
            elif choice == 6:
                print('Exiting')
                break
            else:
                print('Invalid choice')
    finally:
        db.close()

if __name__ == "__main__":
    main()