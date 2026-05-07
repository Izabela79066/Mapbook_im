# definicja prostej struktury danych obejmujacej przykladowego ujzytkownika
from os import remove

users = [
    {"name": "iza", "location": "bobrowa",
     "posts": ["sprzedma mercedasa", "kupie skrzynie biegow", "ratunku co robic po wypadku",
               "kto dzisiaj idzie biegac"]},
    {"name": "daniel", "location": "legionowo", "posts": ["moj kod nie dziala pomocya"]},
    {"name": "kamil", "location": "debica", "posts": ["czy ktos zrobil sprawozdanie"]},
]


def read_users(users_data: list) -> None:
    for user in users_data:
        print(f'twoj znajomy {user["name"]} z miejscowosci {user["location"]} opublikowal post {user["posts"][-1]}')


def add_users(users_data: list) -> None:
    users_data.append({"name": input("podaj imie uzytkownika: "), "location": input("podaj moja lokalizacje:"),
                       "posts": ["dolaczam do znajomych"]})


def remove_users(users_data: list) -> None:
    user_to_remove = input("podaj imie znajomego do usuniecia: ")
    for user in users_data:
        if user["name"] == user_to_remove:
            users.remove(user)


def update_user(users_data: list) -> None:
    user_to_update = input("podaj imie znajomego do update: ")
    for user in users_data:
        if user["name"] == user_to_update:
            user["name"] = input("podaj imie uzytkownika: ")
            user["location"] = input("podaj nowa lokalizacje:")

def update_user_post(users_data: list) -> None:
    user_to_update = input("podaj imie znajomego do update: ")
    for user in users_data:
        if user["name"] == user_to_update:
            user["posts"].append(input("co slychac?:"))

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
