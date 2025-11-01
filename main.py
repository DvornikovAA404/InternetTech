import uvicorn
from fastapi import FastAPI as fa
from fastapi import status, Query, Path
from fastapi.responses import HTMLResponse as hr
from pydantic import BaseModel, Field

tags_metadata = [
    {
        "name": "books",
        "description": "Операции: просмотр, добавление, изменение, удаление",
    }
]


class Book(BaseModel):
    id: int = Field(description="Уникальный идентификатор книги", json_schema_extra={"example": 1})
    title: str = Field(description="Название книги", json_schema_extra={"example": "Война и мир"})
    author: str = Field(description="Автор книги", json_schema_extra={"example": "Лев Толстой"})
    year: int = Field(description="Год публикации", json_schema_extra={"example": 1986})


db = [
    Book(id=1, title="Война и мир", author="Лев Толстой", year=1869),
    Book(id=2, title="Преступление и наказание", author="Фёдор Достоевский", year=1866),
    Book(id=3, title="Мастер и Маргарита", author="Михаил Булгаков", year=1967),
    Book(id=4, title="1984", author="Джордж Оруэлл", year=1949),
    Book(
        id=5,
        title="Гарри Поттер и философский камень",
        author="Джоан Роулинг",
        year=1997,
    ),
    Book(id=6, title="Властелин колец", author="Джон Толкин", year=1954),
    Book(id=7, title="Три товарища", author="Эрих Мария Ремарк", year=1936),
    Book(id=8, title="Алые паруса", author="Александр Грин", year=1923),
    Book(id=9, title="Евгений Онегин", author="Александр Пушкин", year=1833),
    Book(id=10, title="Анна Каренина", author="Лев Толстой", year=1877),
    Book(id=11, title="Идиот", author="Фёдор Достоевский", year=1869),
    Book(id=12, title="Граф Монте-Кристо", author="Александр Дюма", year=1844),
    Book(id=13, title="Убить пересмешника", author="Харпер Ли", year=1960),
    Book(id=14, title="Маленький принц", author="Антуан де Сент-Экзюпери", year=1943),
    Book(id=15, title="Божественная комедия", author="Данте Алигьери", year=1321),
    Book(id=16, title="Фауст", author="Иоганн Вольфганг Гёте", year=1808),
    Book(id=17, title="Портрет Дориана Грея", author="Оскар Уайльд", year=1890),
    Book(id=18, title="Процесс", author="Франц Кафка", year=1925),
    Book(id=19, title="О дивный новый мир", author="Олдос Хаксли", year=1932),
    Book(id=20, title="451 градус по Фаренгейту", author="Рэй Брэдбери", year=1953),
]

app = fa(
    title="API Электронной библиотеки",
    description="Сервис для управления каталогом книг",
    version="1.0.0",
    openapi_tags=tags_metadata,
)


@app.get("/books", tags="books", summary="Получить список всех книг",  
         responses={
             404: {"description": "Книга не найдена"}
    })
def get_book(author: str = Query(None, description="Фильтр по автору")):
    """
    Возвращает массив всех книг в библиотеке. Позволяет фильтровать по автору.
    """
    a = []
    if author:
        for book in db:
            if book.author == author:
                a.append(book)
    else:
        for i in range(0, len(db)):
            a.append(db[i].model_dump_json())
    if len(a) == 0:
        return hr(status_code=status.HTTP_404_NOT_FOUND)
    return a


@app.post(
    "/books",
    status_code=status.HTTP_201_CREATED,
    tags="books",
    summary="Добавить новую книгу",
    responses={
        201: {"description": "Запись успешно создана"}
    }
)
def post_book(jsn: Book):
    """
    Создает новую запись в библиотеке
    """
    db.append(jsn)


@app.get("/books/{book_id}", tags="books", summary="Получить книгу по айди",
    responses={
        404: {"description": "Книга не найдена"}
    })
def get_one(book_id: int = Path(..., description="ID книги для поиска", ge=1)):
    """
    Возвращает информацию о конкретной книге по её уникальному идентификатору
    """
    for book in db:
        if book.id == book_id:
            return book
        else:
            return hr("Not Found!", status_code=status.HTTP_404_NOT_FOUND)


@app.put("/book/{book_id}", tags="books", summary="Изменить данные о книге по айди",
    responses={
        404: {"description": "Книга не найдена"},
        201: {"description": "Запись создана"}
    })
def put_book(jsn: Book, book_id: int =  Path(..., description="ID обновляемой книги", ge=1)):
    """
    Обновляет информацию о конкретной книге по её уникальному идентификатору
    """
    for book in db:
        if book.id == book_id:
            ind = db.index(book)
            db[ind] = jsn
            return hr(status_code=status.HTTP_201_CREATED)
        return hr("Not Found!", status_code=status.HTTP_404_NOT_FOUND)


@app.delete("/book/{book_id}", tags="books", summary="Удалить данные о книге по айди",
    responses={
        404: {"description": "Книга не найдена"},
        200: {"description": "Запись успешно удалена"}
    })
def del_book(book_id: int = Path(..., description="ID удаляемой книги", ge=1)):
    """
    Удаляет запись конкретной книги по её уникальному идентификатору
    """
    for book in db:
        if book.id == book_id:
            db.remove(book)
            return hr(status_code=status.HTTP_200_OK)
    return hr("Not Found!", status_code=status.HTTP_404_NOT_FOUND)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
