# from dataclasses import asdict, dataclass
from typing import Any, TypedDict

# в рамках экзамена использование классов запрещено
# @dataclass
# class Book:
#     id: int
#     title: str
#     author: str
#     year: int
#     pages: int
#     is_read: bool

#     def to_dict(self) -> dict[str, Any]:
#         return asdict(self)

#     @classmethod
#     def from_dict(cls, data: dict[str, Any]) -> Self:
#         return cls(
#             id=int(data["id"]),
#             title=str(data["title"]),
#             author=str(data["author"]),
#             year=int(data["year"]),
#             pages=int(data["pages"]),
#             is_read=bool(data.get("is_read", False)),
#         )


Book = TypedDict(  # noqa: UP013 линтер ругается.
    "Book",
    {
        "id": int,
        "title": str,
        "author": str,
        "year": int,
        "pages": int,
        "is_read": bool,
    },
)


# def create_book(
#     book_id: int,
#     title: str,
#     author: str,
#     year: int,
#     pages: int,
#     is_read: bool = False
# ) -> Book:
#     return {
#         "id": book_id,
#         "title": title,
#         "author": author,
#         "year": year,
#         "pages": pages,
#         "is_read": is_read,
#     }


# строковые значения нормализуются, известные истинные маркеры дают True остальные False
# нестандартные строковые значения обрабатываются через truthiness.
def book_from_dict(data: dict[str, Any]) -> Book:
    raw_is_read = data.get("is_read", False)
    if isinstance(raw_is_read, str):
        is_read = raw_is_read.strip().lower() in {"true", "1", "yes"}
    else:
        is_read = bool(raw_is_read)
    return {
        "id": int(data["id"]),
        "title": str(data["title"]),
        "author": str(data["author"]),
        "year": int(data["year"]),
        "pages": int(data["pages"]),
        "is_read": is_read,
    }
