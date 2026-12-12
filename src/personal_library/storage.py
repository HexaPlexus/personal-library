import json
from pathlib import Path
from typing import Any

from personal_library.models import Book, book_from_dict


def save_book(books: list[Book], file_path: Path) -> bool:
    #    data: list[dict[str, Any]] = []

    try:
        with open(file=file_path, mode="w", encoding="utf-8") as json_book:
            json.dump(books, fp=json_book, ensure_ascii=False, indent=4)
            return True
    except (OSError, TypeError):
        return False


def load_books(file_path: Path) -> list[Book]:
    books: list[Book] = []
    try:
        with open(file=file_path, encoding="utf-8") as json_book:
            raw_data: list[dict[str, Any]] = json.load(json_book)

        for item in raw_data:
            books.append(book_from_dict(item))
        return books
    except FileNotFoundError:
        return []

    except (OSError, TypeError, KeyError, ValueError) as e:
        raise ValueError("Файл библиотеки повреждён") from e
