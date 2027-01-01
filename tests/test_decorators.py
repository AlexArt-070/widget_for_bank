import pytest
from src.decorators import log


def test_log_console_success(capsys):
    @log()
    def add(a, b):
        return a + b

    result = add(1, 2)
    captured = capsys.readouterr()
    assert result == 3
    assert "add ok" in captured.out


def test_log_console_error(capsys):
    @log()
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(1, 0)
    captured = capsys.readouterr()
    assert "divide error" in captured.out
    assert "Inputs: (1, 0), {}" in captured.out


def test_log_file(tmp_path):
    """Тест логирования в файл."""
    log_file = tmp_path / "test.log"

    @log(filename=str(log_file))
    def multiply(a, b):
        return a * b

    result = multiply(3, 4)
    assert result == 12
    content = log_file.read_text(encoding="utf-8")
    assert "multiply ok" in content


def test_log_error_with_kwargs(capsys):
    """Тест ошибки с именованными аргументами."""

    @log()
    def func(a, b):
        raise ValueError("test error")

    with pytest.raises(ValueError):
        func(1, b=2)
    captured = capsys.readouterr()
    assert "func error" in captured.out
    assert "Inputs: (1,), {'b': 2}" in captured.out


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (10, 20, 30),
    ],
)
def test_log_parametrize(capsys, a, b, expected):
    """Параметризованный тест успешного выполнения."""

    @log()
    def add(x, y):
        return x + y

    result = add(a, b)
    assert result == expected
    captured = capsys.readouterr()
    assert "add ok" in captured.out
