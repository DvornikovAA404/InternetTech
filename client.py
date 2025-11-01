import requests


def get_all():
    r1 = requests.get("http://127.0.0.1:8000/books")
    return r1.json()


def get_name(name: str):
    r1 = requests.get(f"http://127.0.0.1:8000/books?{name}")
    return r1.json()


def get_id(id: int = 1):
    r2 = requests.get(f"http://127.0.0.1:8000/books/{id}")
    return r2.json()


def post_new(
    id: int = 1, title: str = "New", author: str = "New post", year: int = 1900
):
    newpost = {"id": id, "title": title, "author": author, "year": year}
    r3 = requests.post("http://127.0.0.1:8000/books", json=newpost)
    return r3


def put_new(
    id: int = 1,
    nid: int = 1,
    title: str = "New",
    author: str = "New post",
    year: int = 1900,
):
    newpost = {"id": nid, "title": title, "author": author, "year": year}
    r4 = requests.put(f"http://127.0.0.1:8000/book/{id}", json=newpost)
    return r4


get_all()
get_id(1)
post_new(1, "AAA", "BBB", 1902)
put_new(1, 1, "AAA", "BBB", 1901)
get_name("ЛевТолстой")
