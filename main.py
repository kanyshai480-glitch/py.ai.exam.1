import movies
import halls
import sessions
import bookings

movies_list = []
halls_list = []
sessions_list = []
bookings_list = []

a = 1
while a == 1:
    print("")
    print("=== КИНОТЕАТР ===")
    print("1 - Добавить фильм")
    print("2 - Показать фильмы")
    print("3 - Удалить фильм")
    print("4 - Добавить кинозал")
    print("5 - Показать кинозалы")
    print("6 - Создать сеанс")
    print("7 - Показать расписание")
    print("8 - Забронировать место")
    print("9 - Показать бронирования")
    print("10 - Отменить бронирование")
    print("0 - Выход")

    x = input("Введи цифру: ")

    if x == "1":
        movies.add_movie(movies_list)
    if x == "2":
        movies.show_movies(movies_list)
    if x == "3":
        movies.delete_movie(movies_list)
    if x == "4":
        halls.add_hall(halls_list)
    if x == "5":
        halls.show_halls(halls_list)
    if x == "6":
        sessions.add_session(sessions_list, movies_list, halls_list)
    if x == "7":
        sessions.show_sessions(sessions_list, movies_list, halls_list)
    if x == "8":
        bookings.add_booking(bookings_list, sessions_list, halls_list)
    if x == "9":
        bookings.show_bookings(bookings_list, sessions_list)
    if x == "10":
        bookings.cancel_booking(bookings_list)
    if x == "0":
        print("Пока")
        a = 0
    if x != "1" and x != "2" and x != "3" and x != "4" and x != "5" and x != "6" and x != "7" and x != "8" and x != "9" and x != "10" and x != "0":
        print("Не та цифра")

