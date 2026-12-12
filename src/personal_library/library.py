from personal_library.models import Book


def add_book(
    book_title: str,
    book_author: str,
    book_year: int,
    book_pages: int,
    books: list[Book],
) -> None:
    books.append(
        Book(
            id=new_id(books),
            title=book_title,
            author=book_author,
            year=book_year,
            pages=book_pages,
            is_read=False,
        )
    )


def new_id(books: list[Book]) -> int:
    max_id = 0
    for book in books:
        max_id = max(max_id, book["id"])
    return max_id + 1


def show_stats(
    books: list[Book],
) -> dict[str | int, float] | None:
    if books:
        read = 0
        total_pages = 0
        max_page = 0
        min_page = books[0]["pages"]
        total = len(books)
        for book in books:
            if book["is_read"]:
                read += 1
            total_pages += book["pages"]
            max_page = max(max_page, book["pages"])
            min_page = min(min_page, book["pages"])
        average_pages = total_pages / total
        unread = total - read
        read_rate = read / total * 100
        stats: dict[str | int, float] = {
            "total": total,
            "read": read,
            "unread": unread,
            "total_pages": total_pages,
            "average_pages": average_pages,
            "max_page": max_page,
            "min_page": min_page,
            "read_rate": read_rate,
        }
        return stats
    return None


def search_book(books: list[Book], title: str, author: str) -> list[Book]:
    result: list[Book] = []
    title_query = title.strip().lower()
    author_query = author.strip().lower()

    for book in books:
        title_match = not title_query or title_query in book["title"].lower()
        author_match = not author_query or author_query in book["author"].lower()

        if title_match and author_match:
            result.append(book)
    return result


def set_read_status(books: list[Book], book_id: int) -> bool:
    for book in books:
        if book["id"] == book_id:
            book["is_read"] = not book["is_read"]
            return True
    return False


def remove(books: list[Book], book_id: int) -> bool:
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books.pop(index)
            return True
    return False
