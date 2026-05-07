from mapbook_lib.model import users

from mapbook_lib.model import read_users, add_users, remove_users, update_user

def main():
    while True:
        print("====MENU====")
        print("0-zakoncz program")
        print("1-wyswietl znajomych")
        print("2-dodanie znajomego")
        print("3-usuwanie znajomego")
        print("4-update znajomego")
        print("5-update posta")
        choice = (input("wybierz opcje w menu: "))


        print(f"wybrano opcje {choice}")
        if choice == "0":
            break
        if choice == "1":
            read_users(users)
        if choice == "2":
            add_users(users)
        if choice == "3":
            remove_users(users)
        if choice == "4":
            update_user(users)
        if choice == "5":
            update_user_post(users)
if __name__ == "__main__":
    main()