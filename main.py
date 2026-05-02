from sys import exit

from utils import print_menu, print_error_menu, print_main_menu
from handles import (
    handle_task_qushish,
    handle_taskni_korsatish,
    vazifa_tafsilotlarini_korsatish,
    tugallangan_qilish,
    tugallanmagan_qilish,
    vazifani_ochirish,
    vazifani_qidirish,
    handle_membership,
    loginda_ishlash,
)

def main() -> None:
    joriy_user = None
    while True:
        if joriy_user is None:
            print_main_menu()
            option = input("> ")
            if option == "1":
                handle_membership()
            elif option == "2":
                joriy_user = loginda_ishlash()
                if joriy_user is None:
                    print("Login yoki parol xato!")
            elif option == "0":
                exit()
            else:
                print("Bunday tanlov yo'q!")
        
        else:
            print_menu()
            option = input("> ")
            if option == "1":
                handle_task_qushish(joriy_user)
            elif option == "2":
                handle_taskni_korsatish(joriy_user)
            elif option == "3":
                vazifa_tafsilotlarini_korsatish(joriy_user)
            elif option == "4":
                tugallangan_qilish(joriy_user)
            elif option == "5":
                tugallanmagan_qilish(joriy_user)
            elif option == "6":
                vazifani_ochirish(joriy_user)
            elif option == "7":
                vazifani_qidirish(joriy_user)
            elif option == "8":
                joriy_user = None
                print("Tizimdan chiqdingiz.")
            elif option == "0":
                exit()
            else:
                print_error_menu()

main()
