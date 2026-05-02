from getpass import getpass

from db import(
    Task_Qoshish,
    barcha_tasklar,
    Taskni_Bajarilganlar,
    Taskni_Bajarilmaganlar,
    Task_Ochirish,
    get_user_by_username,
    user_qushish,
)


def handle_task_qushish(joriy_user):
    print("--Yangi Task Qushish--")
    title = input("Title: ")
    tavsif = input("tavsif: ")

    Task_Qoshish(title, tavsif, joriy_user["id"])

    print("Vazifa muvaffaqiyatli q\'shildi.")


def handle_taskni_korsatish(joriy_user):
    tasks = barcha_tasklar()
    for mashq in tasks:
        if mashq["user_id"] == joriy_user["id"]:
            if mashq["holati"] == False:
                print(mashq["id"], mashq["title"], "bajarilmagan")
            else:
                print(mashq["id"], mashq["title"], "bajarilgan")


def vazifa_tafsilotlarini_korsatish(joriy_user):
    id = int(input("task id: "))
    tasks = barcha_tasklar()
    for mashq in tasks:
        if mashq["user_id"] == joriy_user["id"]:
            if mashq["id"] == id:
                if mashq["holati"] == False:
                    print(
                        mashq["id"], mashq["title"], mashq["tavsif"], "bajarilmagan"
                    )
                else:
                    print(mashq["id"], mashq["title"], mashq["tavsif"], "bajarilgan")


def tugallangan_qilish(joriy_user):
    id = int(input("Task id: "))
    if Taskni_Bajarilganlar(id, joriy_user["id"]):
        print("task bajarildi")
    else:
        print("task topilmadi")


def tugallanmagan_qilish(joriy_user):
    id = int(input("Task id: "))
    if Taskni_Bajarilmaganlar(id, joriy_user["id"]):
        print("task bajarilmadi")
    else:
        print("task topilmadi")


def vazifani_ochirish(joriy_user):
    id = int(input("Task id: "))
    if Task_Ochirish(id, joriy_user["id"]):
        print("task ochirildi")
    else:
        print("task topilmadi")


def vazifani_qidirish(joriy_user):
    Qidirish = input("Qidirish: ")
    tasks = barcha_tasklar()
    for mashq in tasks:
        if (
            mashq["user_id"] == joriy_user["id"]
            and Qidirish.lower() in mashq["title"]
            or Qidirish.lower() in mashq["tavsif"]
        ):
            print(mashq["id"], mashq["title"], mashq["tavsif"], "bajarilmagan")


def handle_membership():  #membership-a'zolik
    user_ismi = input("user_ismi: ")
    kodi = getpass("kodi: ")
    tasdiqlang = getpass("tasdiqlang: ")

    mavjud_user = get_user_by_username(user_ismi)
    if mavjud_user != False:
        print("foydalanuvchi nomi allaqachon mavjud.")
        return

    if kodi != tasdiqlang:
        print("kod va tasdiqlangan_kod teng emas.")
        return

    user_qushish(user_ismi, kodi)
    print("siz muvaffaqiyatli royxatdan o\'tdingiz.")


def loginda_ishlash():
    user_ismi = input("user_ismi: ")
    kodi = getpass("kod: ")

    mavjud_user = get_user_by_username(user_ismi)
    if mavjud_user == False:
        print("Foydalanuvchi topilmadi.")
        return

    if mavjud_user["kodi"] != kodi:
        print("password xato")
        return

    print("siz muvaffaqiyatli login boldingiz.")

    return mavjud_user
