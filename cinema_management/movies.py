def add_movie(movies):
    title = input("название:").strip()
    if not title:
       return print("название не может быть пустым")
    genre = input("жанр: ").strip()
    try:
        duration = int(input("длительность (мин):"))
        if duration <= 0:
            raise ValueError 
    except ValueError:
        return print ("длительностть должна быть положительным числом:")

    movie_id = ma((m["id"] for m in movies), default=0) +1
    movies.append({"id": movie_id, "title": title, "genre": genre, "duration": duration})
    print("фильм добавлен")


def show_movies(movies):
    if not movies:
        return print("список пуст")
    for m in movies:
        print(f"{m['id']}. {m['title']} ({m['genre']}) - {m['duration']} мин")


def delete_movie(movies):
    try:
        movie_id = int(input("ID для удаления:"))     
    except ValueError:
        return print("некорректный ID")

    for m in movies:
        if m["id"] == movie_id:
            movies.remove(m)
            return print("фильм уже удален")
        print("фильм с таким ID не найден")