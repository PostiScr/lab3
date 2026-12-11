import random

MIN_DIGITS = 1
MAX_DIGITS = 10
MIN_SECONDS = 1
MAX_SECONDS = 10

class MemoryTestError(Exception):
    """Базовое исключение для логики теста памяти"""


class InvalidDigitsError(MemoryTestError):
    """Некорректное количество цифр"""


class InvalidSecondsError(MemoryTestError):
    """Некорректное время показа"""


class EmptyAnswerError(MemoryTestError):
    """Пустой ответ пользователя"""


class NotDigitsError(MemoryTestError):
    """Ответ содержит не только цифры"""

def validate_digits(value):
    """Проверяет количество цифр и возвращает целое число"""
    try:
        digits = int(value)
    except (TypeError, ValueError):
        raise InvalidDigitsError(
            f"Количество цифр должно быть целым числом "
            f"от {MIN_DIGITS} до {MAX_DIGITS}"
        )
    if not MIN_DIGITS <= digits <= MAX_DIGITS:
        raise InvalidDigitsError(
            f"Количество цифр должно быть от {MIN_DIGITS} до {MAX_DIGITS}"
        )
    return digits

def validate_seconds(value):
    """Проверяет время показа в секундах"""
    try:
        seconds = int(value)
    except (TypeError, ValueError):
        raise InvalidSecondsError(
            f"Время показа должно быть целым числом "
            f"от {MIN_SECONDS} до {MAX_SECONDS} с"
        )
    if not MIN_SECONDS <= seconds <= MAX_SECONDS:
        raise InvalidSecondsError(
            f"Время показа должно быть от {MIN_SECONDS} до {MAX_SECONDS} с"
        )
    return seconds

def generate_number(digits):
    """Генерирует случайное число заданной длины"""
    number = random.randint(10 ** (digits - 1), 10 ** digits - 1)
    return str(number)

def check_answer(user_answer, expected):
    """Проверяет ответ пользователя"""
    answer = (user_answer or "").strip()
    if not answer:
        raise EmptyAnswerError("Введите число")
    if not answer.isdigit():
        raise NotDigitsError("Ответ должен содержать только цифры")
    return answer == expected

class Score:
    """Счётчик верных ответов и общего числа попыток"""

    def __init__(self):
        self.correct = 0
        self.total = 0

    def register(self, is_correct):
        """Учитывает одну попытку"""
        self.total += 1
        if is_correct:
            self.correct += 1

    def reset(self):
        """Сбрасывает счётчик"""
        self.correct = 0
        self.total = 0

    def as_text(self):
        """Возвращает строку для отображения на экране"""
        return f"Счёт: {self.correct} / {self.total}"