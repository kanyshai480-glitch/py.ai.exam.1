
def add_hall(halls):
    name = input("Введите название зала: ").strip()

    if name == "":
        print("Ошибка: название зала не должно быть пустым")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats_per_row = int(input("Введите количество мест в каждом ряду: "))

        if rows <= 0 or seats_per_row <= 0:
            print("Ошибка: количество рядов и мест должно быть положительным числом")
            return

    except ValueError:
        print("Ошибка: введите целое число")
        return

    hall_id = max((hall["id"] for hall in halls), default=0) + 1

    new_hall = {
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }

    halls.append(new_hall)
    print(f"Зал '{name}' успешно добавлен!")






def show_halls(halls):
    if not halls:
        print("Список залов пока пуст.")
        return

    print("\nСписок доступных залов:")

    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]

        print(
            f"ID: {hall['id']} | "
            f"Название: {hall['name']} | "
            f"Вместимость: {capacity} мест"
        )

def count_halls(halls):
    print("Количество залов:", len(halls))

