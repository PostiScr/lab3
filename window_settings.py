"""Проверка размеров окна"""

MIN_WIDTH = 300
MAX_WIDTH = 1920
MIN_HEIGHT = 250
MAX_HEIGHT = 1080

DEFAULT_WIDTH = 500
DEFAULT_HEIGHT = 400

class WindowSizeError(ValueError):
    """Некорректный размер окна"""

def parse_size(text):
    """Разбирает строку вида «500 400» в пару чисел"""
    parts = (text or "").split()
    if len(parts) != 2:
        raise WindowSizeError(
            "Введите ширину и высоту через пробел, например: 500 400"
        )
    try:
        width = int(parts[0])
        height = int(parts[1])
    except ValueError:
        raise WindowSizeError("Ширина и высота должны быть целыми числами")
    validate_size(width, height)
    return width, height

def validate_size(width, height):
    """Проверяет ширину и высоту по границам"""
    if not MIN_WIDTH <= width <= MAX_WIDTH:
        raise WindowSizeError(
            f"Ширина должна быть от {MIN_WIDTH} до {MAX_WIDTH}."
        )
    if not MIN_HEIGHT <= height <= MAX_HEIGHT:
        raise WindowSizeError(
            f"Высота должна быть от {MIN_HEIGHT} до {MAX_HEIGHT}."
        )