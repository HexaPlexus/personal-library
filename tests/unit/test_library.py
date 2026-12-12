from personal_library import library
from personal_library.models import Book


def test_add_book() -> None:
    books: list[Book] = []
    library.add_book("Дюна", "фрэнк Герберт", 1965, 700, books)

    assert len(books) == 1
    assert books[0]["id"] == 1
    assert books[0]["title"] == "Дюна"
    assert not books[0]["is_read"]


def test_remove_existing_book() -> None:
    books: list[Book] = [
        Book(
            id=1,
            title="Дюна",
            author="Фрэнк Герберт",
            year=1965,
            pages=700,
            is_read=False,
        ),
        Book(
            id=2,
            title="Дракула",
            author="Брэм Кокер",
            year=1897,
            pages=416,
            is_read=False,
        ),
    ]
    result = library.remove(books, 1)

    assert result is True
    assert len(books) == 1
    assert books[0]["id"] == 2


def test_remove_non_existing_book() -> None:
    books: list[Book] = [
        Book(
            id=1,
            title="Дюна",
            author="Фрэнк Герберт",
            year=1965,
            pages=700,
            is_read=False,
        )
    ]

    result = library.remove(books, 400)

    assert result is False
    assert len(books) == 1


def test_empty_stats() -> None:
    books: list[Book] = []
    stats = library.show_stats(books)

    assert stats is None


def test_book_finding() -> None:
    books: list[Book] = [
        Book(
            id=1,
            title="Дюна",
            author="Фрэнк Герберт",
            year=1965,
            pages=700,
            is_read=False,
        )
    ]

    book_name = "Дюна"
    book_author = "Фрэнк Герберт"

    founded_books = library.search_book(books, book_name, book_author)

    assert books[0] in founded_books

    founded_books_only_title = library.search_book(books, book_name, "")

    assert books[0] in founded_books_only_title

    founded_books_only_author = library.search_book(books, "", book_author)

    assert books[0] in founded_books_only_author
