from pathlib import Path

import pytest
from personal_library import app, storage
from personal_library.models import Book


def test_scenario_add_list_quit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # Эталон для сравнения, повышает читаемость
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
    file_path = tmp_path / "books.json"
    inputs = iter(["add", "Дюна", "Фрэнк Герберт", "1965", "700", "list", "quit"])

    def fake_input(prompt: str = "") -> str:
        return next(inputs)

    monkeypatch.setattr("builtins.input", fake_input)
    app.run(file_path)
    captured = capsys.readouterr()
    assert "Дюна" in captured.out
    assert "Goodbye" in captured.out
    assert books[0] in storage.load_books(file_path)
