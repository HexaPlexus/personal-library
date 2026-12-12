from pathlib import Path

from personal_library import storage
from personal_library.models import Book


def test_storage_save_load(tmp_path: Path) -> None:
    file_path = tmp_path / "books.json"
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

    assert storage.save_book(books, file_path) is True
    loaded_books = storage.load_books(file_path)
    assert loaded_books == books


def test_load_missing_file(tmp_path: Path) -> None:
    file_path = tmp_path / "missing.json"
    assert storage.load_books(file_path) == []
