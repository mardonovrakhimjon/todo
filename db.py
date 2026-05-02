import json    # ma'lumotlar bazasi


def faylni_oqish() -> list[dict]:
    f = open("db.json")
    tarkib = f.read()
    data = json.loads(tarkib)
    return data


def faylga_yozish(tasks: list[dict]):
    f = open("db.json", "w")
    tarkib = json.dumps(tasks, indent=4)
    f.write(tarkib)


def Task_Qoshish(title: str, tavsif: str, user_id: int):
    data = faylni_oqish()
    data["tasks"].append(
        {
            "id": data["joriy_id"],
            "title": title,
            "tavsif":tavsif,
            "holati": False,
            "user_id": user_id,
        }
    )
    data["joriy_id"] += 1
    faylga_yozish(data)


def Taskni_Bajarilganlar(id: int, user_id: int):
    data = faylni_oqish()
    for mashq in data["tasks"]:
        if mashq["user_id"] == user_id and mashq["id"] == id:
            mashq["holati"] = True
            faylga_yozish(data)
            return True
    return False


def Taskni_Bajarilmaganlar(id: int, user_id: int):
    data = faylni_oqish()
    for mashq in data["tasks"]:
        if mashq["user_id"] == user_id and mashq["id"] == id:
            mashq["holati"] = False
            faylga_yozish(data)
            return True
    return False


def Task_Ochirish(id: int, user_id: int):
    data = faylni_oqish()
    for mashq in data["tasks"]:
        if mashq["user_id"] == user_id and mashq["id"] == id:
            data["tasks"].remove(mashq)
            faylga_yozish(data)
            return True
    return False


def barcha_tasklar():
    data = faylni_oqish()
    return data["tasks"]


def get_user_by_username(user_ismi):
    data = faylni_oqish()

    for user in data["users"]:
        if user["user_ismi"] == user_ismi:
            return user
    else:
        return False


def user_qushish(user_ismi, kodi):
    data = faylni_oqish()

    yangi_user = {
        "id": data["joriy_user_id"],
        "user_ismi": user_ismi,
        "kodi": kodi,
    }
    data["users"].append(yangi_user)
    data["joriy_user_id"] += 1

    faylga_yozish(data)
