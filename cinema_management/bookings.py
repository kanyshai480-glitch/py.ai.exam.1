def add_booking(bookings, sessions, halls):
    if len(sessions) == 0:
        print("Сеансов пока нет")
        return

    for s in sessions:
        print(s["id"], "- Фильм:", s["movie_id"], "Зал:", s["hall_id"], s["date"], s["time"])

    try:
        s_id = int(input("Введи ID сеанса: "))
    except:
        print("Надо ввести число")
        return

    cur_session = 0
    for s in sessions:
        if s["id"] == s_id:
            cur_session = s

    if cur_session == 0:
        print("Такого сеанса нет")
        return

    cur_hall = 0
    for h in halls:
        if h["id"] == cur_session["hall_id"]:
            cur_hall = h

    if cur_hall == 0:
        print("Зал не найден")
        return

    print("Зал:", cur_hall["name"], "Рядов:", cur_hall["rows"], "Мест:", cur_hall["seats_per_row"])

    name = input("Имя клиента: ")
    if name == "":
        print("Имя пустое")
        return

    try:
        row = int(input("Ряд: "))
        seat = int(input("Место: "))
    except:
        print("Ряд и место должны быть числами")
        return

    if row < 1 or row > cur_hall["rows"] or seat < 1 or seat > cur_hall["seats_per_row"]:
        print("Нет такого места в зале")
        return

    for b in bookings:
        if b["session_id"] == s_id and b["row"] == row and b["seat"] == seat:
            print("Место уже занято")
            return

    new_id = 1
    if len(bookings) > 0:
        new_id = bookings[-1]["id"] + 1

    booking = {
        "id": new_id,
        "session_id": s_id,
        "customer_name": name,
        "row": row,
        "seat": seat
    }
    bookings.append(booking)
    print("Готово! ID брони:", new_id)


def show_bookings(bookings, sessions):
    if len(bookings) == 0:
        print("Бронирований нет")
        return

    for b in bookings:
        date = ""
        time = ""
        for s in sessions:
            if s["id"] == b["session_id"]:
                date = s["date"]
                time = s["time"]
        print("ID:", b["id"], "| Сеанс:", b["session_id"], date, time, "| Клиент:", b["customer_name"], "| Ряд:", b["row"], "Место:", b["seat"])


def cancel_booking(bookings):
    if len(bookings) == 0:
        print("Бронирований нет")
        return

    try:
        b_id = int(input("ID брони для отмены: "))
    except:
        print("Введи число")
        return

    for i in range(len(bookings)):
        if bookings[i]["id"] == b_id:
            bookings.pop(i)
            print("Бронь отменена")
            return

    print("Бронь не найдена")
