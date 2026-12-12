"""Точка оркестрации CLI-приложения и связка слоёв ввода, логики и хранилища."""

from pathlib import Path

from personal_library import cli, library, storage
from personal_library.models import Book


def run(file_path: Path = Path("books.json")) -> None:  # noqa: C901, PLR0912
    """Загружает библиотеку и запускает основной цикл обработки команд."""
    try:
        books = storage.load_books(file_path)
        while True:
            command: str = cli.user_command_input()
            match command:
                case "add":
                    title, author, year, pages = cli.add_book()
                    library.add_book(title, author, year, pages, books)
                    if not storage.save_book(books, file_path):
                        cli.save_err()
                case "list":
                    cli.books_list(books)
                case "search":
                    title, author = cli.search_book()
                    found_books: list[Book] = library.search_book(books, title, author)
                    cli.books_list(found_books)
                case "read":
                    book_id = cli.prompt_book_id()
                    if not library.set_read_status(books, book_id):
                        print("error setting status")
                    elif not storage.save_book(books, file_path):
                        cli.save_err()
                case "remove":
                    book_id = cli.prompt_book_id()
                    if not library.remove(books, book_id):
                        print("book deletion error")
                    elif not storage.save_book(books, file_path):
                        cli.save_err()
                case "stats":
                    stats = library.show_stats(books)
                    cli.show_stats(stats)
                case "quit":
                    cli.quit()
                    break
                case _:
                    cli.print_invalid_input()
    except ValueError as err:
        cli.print_err(err)


if __name__ == "__main__":
    run()
