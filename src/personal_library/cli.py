"""Консольный ввод, валидация пользовательских данных и форматирование вывода."""

from personal_library.models import Book


def is_empty(data: str | int | float) -> bool:
    if isinstance(data, str):
        return not data.strip()
    return False


def prompt_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if not is_empty(value):
            return value
        print("invalid input")


def prompt_positive_int(prompt: str) -> int:
    while True:
        raw_value = input(prompt).strip()
        try:
            number = int(raw_value)
            if is_positive(number):
                return number
            print("Error: number must be positive")
        except ValueError:
            print("Error: Please enter a valid number.")


def is_positive(data: int | float) -> bool:
    return data > 0


def show_stats(stats: dict[str | int, float] | None) -> None:
    if stats:
        print(
            f"Total books: {stats['total']}\n"
            f"Books read: {stats['read']}\n"
            f"Unread books: {stats['unread']}\n"
            f"Total pages: {stats['total_pages']}\n"
            f"Average pages: {stats['average_pages']:.1f}\n"
            f"Maximum number of pages in a book: {stats['max_page']}\n"
            f"Minimum number of pages in a book: {stats['min_page']}\n"
            f"Percentage of books read: {stats['read_rate']:.1f}"
        )
    else:
        print("Stats unavailable")


def print_invalid_input() -> None:
    print("Invalid input: please enter a command")


def save_err() -> None:
    print("Error: failed to save data.")


def books_list(books: list[Book]) -> None:
    if not books:
        print("No books found.")
        return

    for book in books:
        status = "[✓]" if book["is_read"] else "[ ]"
        print(
            f"[{book['id']}] {status} {book['title']} — {book['author']} "
            f"({book['year']}, {book['pages']} pages)"
        )


def add_book() -> tuple[str, str, int, int]:
    """Запрашивает данные новой книги и возвращает (title, author, year, pages)."""
    title = prompt_non_empty("Enter the book's title:\n> ")
    author = prompt_non_empty("Enter the book's author:\n> ")
    year = prompt_positive_int("Enter the book's year:\n> ")
    pages = prompt_positive_int("Enter amount of pages:\n> ")
    return title, author, year, pages


def search_book() -> tuple[str, str]:
    (
        """Запрашивает критерии поиска (title, author)."""
        """гарантирует, что хотя бы одно поле не пустое."""
    )
    title = input("Enter the book's title (can be empty):\n> ").lower().strip()
    if title:
        author = input("Enter the book's author (can be empty):\n> ").lower()
    else:
        author = prompt_non_empty(
            "Enter the book's author (cannot be empty):\n> "
        ).lower()
    return title, author


def prompt_book_id() -> int:
    return prompt_positive_int("Enter the book's ID\n> ")


def quit() -> None:
    print("Goodbye")


def print_err(err: ValueError) -> None:
    print(err)


def user_command_input() -> str:
    return (
        input(
            "Enter a command from the list below:\nadd\nlist\nsearch\n"
            "read\nremove\nstats\nquit\n> "
        )
        .lower()
        .strip()
    )
