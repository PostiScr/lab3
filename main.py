import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from memory_logic import (
    EmptyAnswerError,
    InvalidDigitsError,
    InvalidSecondsError,
    NotDigitsError,
    Score,
    check_answer,
    generate_number,
    validate_digits,
    validate_seconds,
)
from window_settings import (
    DEFAULT_HEIGHT,
    DEFAULT_WIDTH,
    WindowSizeError,
    parse_size,
)


class NumberMemoryApp:
    """Главное приложение"""

    def __init__(self, root):
        """Создаёт окно, меню и виджеты"""
        self.root = root
        self.root.title("Тест памяти: запоминание чисел")
        self.root.geometry(f"{DEFAULT_WIDTH}x{DEFAULT_HEIGHT}")
        self.root.minsize(400, 350)

        # Настройки раунда
        self.digits_count = 5
        self.show_seconds = 3

        # Состояние игры
        self.current_number = ""
        self.score = Score()

        self._build_menu()
        self._build_ui()

    def _build_menu(self):
        """Создаёт строку меню"""
        menubar = tk.Menu(self.root)

        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="Новая игра", command=self.start_round)
        game_menu.add_command(label="Сброс счёта", command=self.reset_score)
        game_menu.add_separator()
        game_menu.add_command(label="Выход", command=self.root.quit)
        menubar.add_cascade(label="Игра", menu=game_menu)

        settings_menu = tk.Menu(menubar, tearoff=0)
        settings_menu.add_command(label="Настройки…",
                                  command=self.open_settings)
        settings_menu.add_command(label="Размер окна…",
                                  command=self.open_size_dialog)
        settings_menu.add_separator()
        settings_menu.add_command(
            label="Исходный размер", command=self.reset_size
        )
        menubar.add_cascade(label="Настройки", menu=settings_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Как играть", command=self.show_help)
        help_menu.add_command(label="О программе", command=self.show_about)
        menubar.add_cascade(label="Справка", menu=help_menu)

        self.root.config(menu=menubar)

    def _build_ui(self):
        """Создаёт основные виджеты."""
        self.score_label = ttk.Label(
            self.root, text=self.score.as_text(), font=("Arial", 11)
        )
        self.score_label.pack(anchor=tk.W, padx=10, pady=5)

        self.info_label = ttk.Label(
            self.root,
            text="Нажмите «Новая игра», чтобы начать.",
            font=("Arial", 12),
            wraplength=460,
            justify=tk.CENTER,
        )
        self.info_label.pack(pady=10)

        self.number_label = ttk.Label(
            self.root, text="", font=("Consolas", 36, "bold")
        )
        self.number_label.pack(pady=15)

        answer_frame = ttk.Frame(self.root)
        answer_frame.pack(pady=10)

        ttk.Label(answer_frame, text="Введите число:").pack(
            side=tk.LEFT, padx=5
        )
        self.answer_entry = ttk.Entry(
            answer_frame, font=("Consolas", 14), width=15, state="disabled"
        )
        self.answer_entry.pack(side=tk.LEFT, padx=5)
        self.answer_entry.bind(
            "<Return>", lambda _event: self.check_user_answer()
        )

        self.check_button = ttk.Button(
            answer_frame, text="Проверить",
            command=self.check_user_answer, state="disabled",
        )
        self.check_button.pack(side=tk.LEFT, padx=5)

        self.start_button = ttk.Button(
            self.root, text="Новая игра", command=self.start_round
        )
        self.start_button.pack(pady=10)

        self.status_label = ttk.Label(self.root, text="", foreground="blue")
        self.status_label.pack(fill=tk.X, padx=10, pady=5)

        # Адаптивная ширина текста при изменении размера окна
        self.root.bind("<Configure>", self._on_resize)

    def _on_resize(self, event):
        """Подстраивает перенос текста под ширину окна."""
        if event.widget is self.root:
            self.info_label.configure(
                wraplength=max(200, event.width - 60)
            )

    def start_round(self):
        """Стартует новый раунд: показывает число."""
        try:
            self.current_number = generate_number(self.digits_count)
        except InvalidDigitsError as error:
            messagebox.showerror("Ошибка настроек", str(error))
            return

        self.status_label.configure(text="")
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.configure(state="disabled")
        self.check_button.configure(state="disabled")
        self.start_button.configure(state="disabled")

        self.number_label.configure(
            text=self.current_number, foreground="black"
        )
        self.info_label.configure(
            text=f"Запомните число. Оно исчезнет через "
                 f"{self.show_seconds} с."
        )
        self.root.after(self.show_seconds * 1000, self._hide_number)

    def _hide_number(self):
        """Прячет число и разрешает ввод."""
        self.number_label.configure(text="?")
        self.info_label.configure(
            text="Введите число, которое вы запомнили."
        )
        self.answer_entry.configure(state="normal")
        self.answer_entry.focus_set()
        self.check_button.configure(state="normal")

    def check_user_answer(self):
        """Проверяет ответ пользователя."""
        try:
            is_correct = check_answer(
                self.answer_entry.get(), self.current_number
            )
        except EmptyAnswerError as error:
            messagebox.showwarning("Внимание", str(error))
            return
        except NotDigitsError as error:
            messagebox.showerror("Ошибка ввода", str(error))
            return

        self.score.register(is_correct)
        self.score_label.configure(text=self.score.as_text())

        if is_correct:
            self.status_label.configure(text="Верно!", foreground="green")
            self.number_label.configure(
                text=self.current_number, foreground="green"
            )
        else:
            self.status_label.configure(
                text=f"Неверно. Было: {self.current_number}",
                foreground="red",
            )
            self.number_label.configure(
                text=self.current_number, foreground="red"
            )

        self.answer_entry.configure(state="disabled")
        self.check_button.configure(state="disabled")
        self.start_button.configure(state="normal")
        self.info_label.configure(
            text="Нажмите «Новая игра», чтобы продолжить."
        )

    def reset_score(self):
        """Обнуляет счёт."""
        self.score.reset()
        self.score_label.configure(text=self.score.as_text())
        self.status_label.configure(text="Счёт сброшен.", foreground="blue")

    def open_settings(self):
        """Открывает модальное окно настроек раунда."""
        SettingsDialog(self.root, self)

    def open_size_dialog(self):
        """Открывает диалог ввода размера окна."""
        current = f"{self.root.winfo_width()} {self.root.winfo_height()}"
        answer = simpledialog.askstring(
            "Размер окна",
            "Введите ширину и высоту через пробел, например: 500 400.",
            initialvalue=current,
            parent=self.root,
        )
        if answer is None:
            return
        try:
            width, height = parse_size(answer)
        except WindowSizeError as error:
            messagebox.showerror("Ошибка размера", str(error))
            return
        self.root.geometry(f"{width}x{height}")

    def reset_size(self):
        """Возвращает исходный размер окна."""
        self.root.geometry(f"{DEFAULT_WIDTH}x{DEFAULT_HEIGHT}")

    def show_help(self):
        """Показывает справку с текущими параметрами."""
        messagebox.showinfo(
            "Как играть",
            "1. Нажмите «Новая игра».\n"
            "2. Запомните показанное число.\n"
            "3. Введите его в поле ввода.\n"
            "4. Нажмите «Проверить».\n\n"
            f"Длина числа: {self.digits_count} цифр.\n"
            f"Время показа: {self.show_seconds} с.",
        )

    def show_about(self):
        """Показывает сведения о программе."""
        messagebox.showinfo(
            "О программе",
            "Тест памяти: запоминание чисел\n"
            "Лабораторная работа №3\n"
            "Версия 1.0",
        )


class SettingsDialog(tk.Toplevel):
    """Модальное окно настроек раунда."""

    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title("Настройки")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        frame = ttk.Frame(self, padding=15)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="Количество цифр:").grid(
            row=0, column=0, sticky=tk.W, pady=5
        )
        self.digits_var = tk.StringVar(value=str(app.digits_count))
        ttk.Spinbox(
            frame, from_=1, to=10, textvariable=self.digits_var, width=8
        ).grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Время показа (с):").grid(
            row=1, column=0, sticky=tk.W, pady=5
        )
        self.seconds_var = tk.StringVar(value=str(app.show_seconds))
        ttk.Spinbox(
            frame, from_=1, to=10, textvariable=self.seconds_var, width=8
        ).grid(row=1, column=1, pady=5)

        buttons = ttk.Frame(frame)
        buttons.grid(row=2, column=0, columnspan=2, pady=15)
        ttk.Button(buttons, text="OK", command=self._apply).pack(
            side=tk.LEFT, padx=5
        )
        ttk.Button(buttons, text="Отмена", command=self.destroy).pack(
            side=tk.LEFT, padx=5
        )

    def _apply(self):
        """Сохраняет настройки, если значения корректны."""
        try:
            digits = validate_digits(self.digits_var.get())
            seconds = validate_seconds(self.seconds_var.get())
        except (InvalidDigitsError, InvalidSecondsError) as error:
            messagebox.showerror("Ошибка настроек", str(error), parent=self)
            return
        self.app.digits_count = digits
        self.app.show_seconds = seconds
        self.destroy()


def main():
    """Точка входа."""
    try:
        root = tk.Tk()
        NumberMemoryApp(root)
        root.mainloop()
    except Exception as error:  # защита от выхода при сбое
        print(f"Критическая ошибка: {error}")


if __name__ == "__main__":
    main()