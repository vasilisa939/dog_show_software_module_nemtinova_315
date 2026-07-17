import openpyxl
import os
import sys
import sqlite3
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QLineEdit, QMessageBox, QComboBox, QListWidget, QListWidgetItem, QTextEdit
)
from PyQt6.QtWidgets import QDialog, QDateEdit
from PyQt6.QtGui import QPixmap
from PyQt6.QtGui import QIntValidator

# Создание или подключение к базе данных
conn = sqlite3.connect('dog_show_nemtinova.db')
cursor = conn.cursor()




conn.commit()
def setup_database():


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Organizer (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT UNIQUE,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Dog (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        breed_id INTEGER,
        owner_id INTEGER,
        FOREIGN KEY (breed_id) REFERENCES Breed (id),
        FOREIGN KEY (owner_id) REFERENCES Owner (id)
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Breed (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        country TEXT NOT NULL,
        size TEXT NOT NULL
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Owner (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Judge (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Show (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        date TEXT NOT NULL,
        location TEXT NOT NULL,
        organizer_id INTEGER,
        judge_id INTEGER,
        dog_id INTEGER,
        FOREIGN KEY (organizer_id) REFERENCES Organizer (id),
        FOREIGN KEY (judge_id) REFERENCES Judge (id),
        FOREIGN KEY (dog_id) REFERENCES Dog (id)
    )""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Result (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        show_id INTEGER,
        dog_id INTEGER,
        score INTEGER,
        FOREIGN KEY (show_id) REFERENCES Show (id),
        FOREIGN KEY (dog_id) REFERENCES Dog (id)
    )""")

    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM Breed")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (1, 'Лабрадор', 'США', 'Большой')")
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (2, 'Пудель', 'Франция', 'Средний')")
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (3, 'Бигль', 'Великобритания', 'Средний')")
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (4, 'Далматин', 'Хорватия', 'Большой')")
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (5, 'Пекинес', 'Китай', 'Маленький')")
        cursor.execute("INSERT INTO Breed (id, name, country, size) VALUES (6, 'Овчарка', 'Германия', 'Большой')")

    cursor.execute("SELECT COUNT(*) FROM Owner")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Owner (id, name) VALUES (1, 'Алексей Захаров')")
        cursor.execute("INSERT INTO Owner (id, name) VALUES (2, 'Мария Захарова')")
        cursor.execute("INSERT INTO Owner (id, name) VALUES (3, 'Джейн Доу')")
        cursor.execute("INSERT INTO Owner (id, name) VALUES (4, 'Роман Иванов')")
        cursor.execute("INSERT INTO Owner (id, name) VALUES (5, 'Екатерина Петрова')")




    cursor.execute("SELECT COUNT(*) FROM Dog")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (1, 'Бобик', 3, 'Мальчик', 1, 1)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (2, 'Шарик', 5, 'Мальчик', 2, 2)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (3, 'Кексик', 8, 'Мальчик', 3, 3)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (4, 'Орео', 2, 'Девочка', 4, 4)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (5, 'Терминатор', 1, 'Девочка', 5, 5)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (6, 'Тюленчик', 0.5, 'Девочка', 5, 5)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (7, 'Пупсик', 1, 'Мальчик', 6, 1)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (8, 'Киви', 9, 'Девочка', 1, 4)")
        cursor.execute("INSERT INTO Dog (id, name, age, gender, breed_id, owner_id) VALUES (9, 'Булка', 5, 'Девочка', 3, 1)")


    conn.commit()


# Основной класс приложения
class AuthWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Авторизация")
        self.setGeometry(300, 300, 400, 200)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        layout.addWidget(self.email_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)

        btn_login = QPushButton("Войти")
        btn_login.clicked.connect(self.login)
        layout.addWidget(btn_login)

        btn_register = QPushButton("Регистрация")
        btn_register.clicked.connect(self.register)
        layout.addWidget(btn_register)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def login(self):
        email = self.email_input.text()
        password = self.password_input.text()

        # Проверка на данные для Организатора
        cursor.execute("SELECT name FROM Organizer WHERE email = ? AND password = ?", (email, password))
        user = cursor.fetchone()

        if user:
            role = "Организатор"
            self.main_menu = MainMenu(user[0], role)
            QMessageBox.information(self, "Успех", f"Добро пожаловать, {user[0]}!")
            self.main_menu.show()
            self.close()
            return

        # Проверка на данные для Судьи
        cursor.execute("SELECT name FROM Judge WHERE email = ? AND password = ?", (email, password))
        user = cursor.fetchone()

        if user:
            role = "Судья"
            self.main_menu = MainMenu(user[0], role)
            QMessageBox.information(self, "Успех", f"Добро пожаловать, {user[0]}!")
            self.main_menu.show()
            self.close()
            return

        # Если пользователь не найден
        QMessageBox.warning(self, "Ошибка", "Неверные данные для входа!")

    def register(self):
        self.registration_window = RegistrationWindow()
        self.registration_window.show()


class RegistrationWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Регистрация")
        self.setGeometry(300, 300, 400, 300)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Поле для выбора типа пользователя
        self.user_type = QComboBox()
        self.user_type.addItems(["Организатор", "Судья"])
        layout.addWidget(self.user_type)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("ФИО")
        layout.addWidget(self.name_input)

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Телефон")
        layout.addWidget(self.phone_input)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        layout.addWidget(self.email_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)

        btn_register = QPushButton("Зарегистрироваться")
        btn_register.clicked.connect(self.register)
        layout.addWidget(btn_register)

        self.setLayout(layout)

    def register(self):
        role = self.user_type.currentText()
        name = self.name_input.text().strip()
        phone = self.phone_input.text().strip()
        email = self.email_input.text().strip()
        password = self.password_input.text().strip()


        # Проверка на заполненность полей
        if not name or not phone or not email or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля регистрации!")
            return

        # Проверка телефона: только цифры
        if not phone.isdigit():
            QMessageBox.warning(self, "Ошибка", "Поле 'Телефон' должно содержать только цифры!")
            return



        # Проверка минимального количества цифр в телефоне
        min_phone_length = 10  # Минимальная длина телефона
        if len(phone) < min_phone_length:
            QMessageBox.warning(self, "Ошибка", f"Поле 'Телефон' должно содержать не менее {min_phone_length} цифр!")
            return

        if not all(c.isalpha() or c in " .-" for c in name):
            QMessageBox.warning(self, "Ошибка", "Поле 'ФИО' должно содержать только буквы, пробелы или точки!")
            return
        if len(name.replace(" ", "").replace(".", "").replace("-", "")) < 4:
            QMessageBox.warning(self, "Ошибка", "Поле 'ФИО' должно содержать не менее 4 букв!")
            return

        if len(password) < 6:  # Проверка минимальной длины пароля
            QMessageBox.warning(self, "Ошибка", "Пароль должен быть не менее 6 символов!")
            return

        if not self.is_valid_email(email):
            QMessageBox.warning(self, "Ошибка", "Введите действительный email-адрес!")
            return

        try:
            # Перед вставкой проверяем уникальность email и телефона во всех таблицах
            existing_contact_query = """
                SELECT 'Organizer' as role FROM Organizer WHERE phone = ? OR email = ?
                UNION
                SELECT 'Judge' as role FROM Judge WHERE phone = ? OR email = ?
            """
            cursor.execute(existing_contact_query, (phone, email, phone, email))
            existing_contact = cursor.fetchone()

            if existing_contact:
                role_conflict = existing_contact[0]
                QMessageBox.warning(self, "Ошибка", f"Email или телефон уже зарегистрированы!")
                return

            if role == "Организатор":
                # Регистрация организатора
                cursor.execute(
                    "INSERT INTO Organizer (name, phone, email, password) VALUES (?, ?, ?, ?)",
                    (name, phone, email, password)
                )
            elif role == "Судья":
                # Регистрация судьи
                cursor.execute(
                    "INSERT INTO Judge (name, phone, email, password) VALUES (?, ?, ?, ?)",
                    (name, phone, email, password)
                )

            conn.commit()
            QMessageBox.information(self, "Успех", "Регистрация прошла успешно!")
            self.close()

        except sqlite3.IntegrityError as e:
            QMessageBox.warning(self, "Ошибка", "Ошибка при регистрации: email или телефон уже используются!")

    def is_valid_email(self, email):
        # Проверка наличия одной "@" и её позиции
        if email.count("@") != 1:
            return False

        local_part, domain = email.split("@")  # Разделяем email на две части

        # Проверка имени пользователя (local part)
        if len(local_part) < 3 or not all(c.isalnum() or c in "._-" for c in local_part):
            return False

        # Проверка доменного имени
        if len(domain) < 3 or "." not in domain:
            return False

        # Проверка частей доменного имени
        domain_parts = domain.split(".")
        if len(domain_parts[-1]) < 2:  # Последняя часть после точки должна быть минимум 2 символа
            return False

        if not all(part.isalnum() and len(part) > 0 for part in domain_parts):
            return False

        return True




class MainMenu(QMainWindow):
    def __init__(self, username, role):
        super().__init__()
        self.username = username
        self.role = role
        self.setWindowTitle("Главное меню")
        self.setGeometry(300, 300, 500, 400)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Загрузка изображения
        image_label = QLabel(self)
        pixmap = QPixmap('dog_mainmenu.jpg')  # Путь к изображению в корне проекта
        image_label.setPixmap(pixmap)
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(image_label)

        welcome_label = QLabel()
        welcome_label.setText(
            f"<html><head/><body><p><span style='font-size:22pt; font-weight:600;'>Добро пожаловать, {self.username}!</span></p>"
            f"<p><span style='font-size:14pt;'>(роль: {self.role})</span></p></body></html>")
        layout.addWidget(welcome_label)

        description_label = QLabel(self)
        description_label.setText(
            "Выставка собак — это конкурс красоты, на котором специально обученные и аттестованные эксперты оценивают собак определённой породы в соответствии со стандартом и выбирают лучших.")
        description_label.setWordWrap(True)  # Позволяет тексту переноситься на следующую строку при необходимости
        layout.addWidget(description_label)

        btn_list_dogs = QPushButton("Список собак")
        btn_list_dogs.clicked.connect(self.show_dog_list)
        layout.addWidget(btn_list_dogs)

        # Кнопка "Создать выставку" доступна только организатору
        if self.role == "Организатор":
            btn_create_show = QPushButton("Создать выставку")
            btn_create_show.clicked.connect(self.open_create_show_window)
            layout.addWidget(btn_create_show)


        btn_my_shows = QPushButton("Выставки")
        btn_my_shows.clicked.connect(self.show_show_list)
        layout.addWidget(btn_my_shows)

        btn_results = QPushButton("Результаты выставок")
        btn_results.clicked.connect(self.show_results_list)
        layout.addWidget(btn_results)

        btn_enter_results = QPushButton("Выставить результаты")
        btn_enter_results.clicked.connect(self.enter_results)
        layout.addWidget(btn_enter_results)


        # Кнопка выхода
        btn_exit = QPushButton("Выход")
        btn_exit.clicked.connect(self.exit_application)
        layout.addWidget(btn_exit)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def show_dog_list(self):
        self.dog_list_window = DogListWindow()
        self.dog_list_window.show()

    def show_show_list(self):
        self.show_list_window = ShowListWindow(role=self.role)
        self.show_list_window.show()

    def show_results_list(self):
        self.results_window = ShowResultsWindow()
        self.results_window.show()

    def enter_results(self):
        self.enter_results_window = EnterResultsWindow()
        self.enter_results_window.exec()

        # Метод для открытия окна "Создать выставку"

    def open_create_show_window(self):
        self.create_show_window = CreateShowWindow()
        self.create_show_window.exec()

    def exit_application(self):
        QApplication.instance().quit()


class DogListWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Список собак")
        self.setGeometry(300, 300, 600, 600)

        layout = QVBoxLayout()

        self.dog_info = QTextEdit()
        self.dog_info.setReadOnly(True)
        layout.addWidget(self.dog_info)

        # Виджет для отображения изображения собаки
        self.dog_image_label = QLabel()
        self.dog_image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.dog_image_label)

        # Выпадающее меню для фильтрации по породам
        self.breed_filter = QComboBox()
        self.breed_filter.addItem("Все породы")
        cursor.execute("SELECT name FROM Breed")
        for row in cursor.fetchall():
            self.breed_filter.addItem(row[0])
        self.breed_filter.currentIndexChanged.connect(self.load_dogs)
        layout.addWidget(self.breed_filter)

        self.dog_list = QListWidget()
        self.load_dogs()
        layout.addWidget(self.dog_list)
        self.dog_list.itemClicked.connect(self.display_dog_info)

        # Добавляем кнопку редактирования (только для роли "Организатор")
        self.edit_button = QPushButton("Редактировать информацию")
        self.edit_button.clicked.connect(self.open_edit_dog_window)
        layout.addWidget(self.edit_button)

        if hasattr(self, "edit_button") and QApplication.activeWindow().role != "Организатор":
            self.edit_button.setVisible(False)  # Скрываем кнопку редактирования

        self.setLayout(layout)

    def load_dogs(self):
        self.dog_list.clear()
        breed = self.breed_filter.currentText()

        if breed == "Все породы":
            cursor.execute("SELECT Dog.name, Breed.name FROM Dog JOIN Breed ON Dog.breed_id = Breed.id")
        else:
            cursor.execute("""
                SELECT Dog.name, Breed.name FROM Dog
                JOIN Breed ON Dog.breed_id = Breed.id
                WHERE Breed.name = ?
            """, (breed,))

        for row in cursor.fetchall():
            self.dog_list.addItem(f"{row[0]} ({row[1]})")

    def display_dog_info(self, item):
        """Отображает информацию о выбранной собаке и загружает фото."""
        dog_name = item.text().split(' (')[0]

        # Извлекаем всю информацию о собаке, включая её id
        cursor.execute("""
            SELECT Dog.id, Dog.name, Dog.age, Dog.gender, Breed.name, Dog.owner_id
            FROM Dog
            JOIN Breed ON Dog.breed_id = Breed.id
            WHERE Dog.name = ?
        """, (dog_name,))

        dog_info = cursor.fetchone()

        if dog_info:
            info_text = (
                f"Имя: {dog_info[1]}\n"
                f"Возраст: {dog_info[2]}\n"
                f"Пол: {dog_info[3]}\n"
                f"Порода: {dog_info[4]}\n"
                f"ID владельца: {dog_info[5]}"
            )
            self.dog_info.setText(info_text)

            # Загружаем изображение собаки на основе id
            dog_id = dog_info[0]  # Извлекаем id собаки
            photo_path = f"photo_dog{dog_id}.jpg"  # Путь к файлу фотографии
            if os.path.exists(photo_path):
                pixmap = QPixmap(photo_path)

                # Изменяем размер изображения до 150x150 пикселей
                scaled_pixmap = pixmap.scaled(300, 300, Qt.AspectRatioMode.KeepAspectRatio,
                                              Qt.TransformationMode.SmoothTransformation)
                self.dog_image_label.setPixmap(scaled_pixmap)
            else:
                self.dog_image_label.setText("Фото недоступно")

    def open_edit_dog_window(self):
        """Открыть окно для редактирования информации о выбранной собаке."""
        selected_item = self.dog_list.currentItem()

        if not selected_item:
            QMessageBox.warning(self, "Ошибка", "Выберите собаку для редактирования!")
            return

        # Получаем ID собаки из выделенного элемента
        dog_name = selected_item.text().split(" (")[0]
        cursor.execute("SELECT id FROM Dog WHERE name = ?", (dog_name,))
        dog_id = cursor.fetchone()

        if dog_id:
            self.edit_dog_window = EditDogWindow(dog_id[0], parent=self)  # Передаём текущий DogListWindow как parent
            self.edit_dog_window.exec()


class EditDogWindow(QDialog):
    def __init__(self, dog_id, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Редактировать собаку")
        self.dog_id = dog_id
        self.parent_window = parent
        self.setGeometry(400, 400, 300, 300)
        layout = QVBoxLayout()

        # Поля для редактирования имени, возраста, породы
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Имя")
        layout.addWidget(self.name_input)

        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("Возраст")
        layout.addWidget(self.age_input)

        # Выпадающий список для выбора пола
        self.gender_input = QComboBox()
        self.gender_input.addItems(["Мальчик", "Девочка"])  # Добавляем фиксированные значения
        layout.addWidget(self.gender_input)

        # Поле с выпадающим списком для выбора породы
        self.breed_input = QComboBox()
        cursor.execute("SELECT id, name FROM Breed")
        breeds = cursor.fetchall()
        for breed in breeds:
            self.breed_input.addItem(breed[1], breed[0])
        layout.addWidget(self.breed_input)

        # Кнопка сохранения изменений
        save_button = QPushButton("Сохранить изменения")
        save_button.clicked.connect(self.save_changes)
        layout.addWidget(save_button)

        self.setLayout(layout)
        self.load_dog_info()

    def load_dog_info(self):
        """Загрузить текущую информацию о собаке для отображения в форме."""
        cursor.execute("""
            SELECT name, age, gender, breed_id FROM Dog WHERE id = ?
        """, (self.dog_id,))
        data = cursor.fetchone()
        if data:
            self.name_input.setText(data[0])
            self.age_input.setText(str(data[1]))

            # Устанавливаем пол в выпадающем списке
            gender_index = self.gender_input.findText(data[2])  # Поиск индекса для значения data[2]
            if gender_index != -1:
                self.gender_input.setCurrentIndex(gender_index)

            self.breed_input.setCurrentIndex(
                self.breed_input.findData(data[3])
            )

    def save_changes(self):
        """Сохранить изменения в базу данных."""
        name = self.name_input.text().strip()
        age = self.age_input.text().strip()
        gender = self.gender_input.currentText()  # Получаем выбранный пол
        breed_id = self.breed_input.currentData()

        if not name or not age.isdigit():
            QMessageBox.warning(self, "Ошибка", "Заполните все поля корректно!")
            return

        try:
            # Сохраняем изменения в базе данных
            cursor.execute("""
                UPDATE Dog
                SET name = ?, age = ?, gender = ?, breed_id = ?
                WHERE id = ?
            """, (name, int(age), gender, breed_id, self.dog_id))
            conn.commit()

            QMessageBox.information(self, "Успех", "Информация о собаке успешно обновлена!")

            # Обновляем список собак в родительском окне
            if self.parent_window:  # Проверяем, есть ли родитель
                self.parent_window.load_dogs()

            self.close()
        except sqlite3.Error as e:
            QMessageBox.warning(self, "Ошибка", f"Не удалось обновить информацию о собаке: {e}")


class CreateShowWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Создать выставку")
        self.setGeometry(350, 350, 400, 400)
        self.layout = QVBoxLayout()

        # Поля для ввода данных
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Название выставки")
        self.layout.addWidget(self.name_input)

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.layout.addWidget(self.date_input)

        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Местоположение")
        self.layout.addWidget(self.location_input)

        self.organizer_input = QLineEdit()
        self.organizer_input.setPlaceholderText("ID Организатора")
        self.organizer_input.setValidator(QIntValidator(1, 9999, self))  # Разрешить только числа от 1 до 9999
        self.layout.addWidget(self.organizer_input)

        self.judge_input = QLineEdit()
        self.judge_input.setPlaceholderText("ID Судей")
        self.judge_input.setValidator(QIntValidator(1, 9999, self))  # Разрешить только числа от 1 до 9999
        self.layout.addWidget(self.judge_input)

        # Список для выбора собак, которые будут участвовать
        self.dog_list = QListWidget()
        self.dog_list.setSelectionMode(QListWidget.SelectionMode.MultiSelection)
        self.layout.addWidget(self.dog_list)

        # Загрузка списка собак
        cursor.execute("SELECT id, name FROM Dog")
        for row in cursor.fetchall():
            item = QListWidgetItem(f"{row[0]} - {row[1]}")
            self.dog_list.addItem(item)

        # Кнопка для сохранения данных
        btn_save = QPushButton("Сохранить")
        btn_save.clicked.connect(self.save_show)
        self.layout.addWidget(btn_save)

        self.setLayout(self.layout)

    def export_show_to_excel(self, show_id):
        # Создаем новую книгу и лист
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        sheet.title = "Выставка"

        # Устанавливаем заголовки без колонки "Оценка"
        headers = ["ID", "Имя собаки", "Порода", "Возраст", "Пол"]
        for col_num, header in enumerate(headers, 1):
            sheet.cell(row=1, column=col_num, value=header)

        # Получаем данные из базы данных, исключив колонку оценки и связь с Result
        cursor.execute("""
            SELECT Dog.id, Dog.name, Breed.name, Dog.age, Dog.gender
            FROM Dog 
            JOIN Breed ON Dog.breed_id = Breed.id
            WHERE Dog.id IN (
                SELECT dog_id FROM Result WHERE Result.show_id = ?
            )
        """, (show_id,))
        dogs = cursor.fetchall()

        # Заполняем лист данными
        for row_num, dog_data in enumerate(dogs, 2):
            for col_num, value in enumerate(dog_data, 1):
                sheet.cell(row=row_num, column=col_num, value=value)

        # Указываем путь для сохранения файла
        excel_path = "выставка.xlsx"
        workbook.save(excel_path)

        # Открываем Excel файл
        os.startfile(excel_path)

    def save_show(self):
        name = self.name_input.text().strip()
        date = self.date_input.text().strip()
        location = self.location_input.text().strip()
        organizer_id = self.organizer_input.text().strip()
        judge_id = self.judge_input.text().strip()

        # Проверка, что ID организатора — число
        if not organizer_id.isdigit():
            QMessageBox.warning(self, "Ошибка", "ID Организатора должен быть числом!")
            return

        # Проверка, что ID судей — число
        if not judge_id.isdigit():
            QMessageBox.warning(self, "Ошибка", "ID Судьи должен быть числом!")
            return


        # Проверка на ввод даты и ограничение года
        try:
            year = int(date.split(".")[2])  # Разделяем дату по разделителю "." и берём год
            current_year = QDateEdit().date().year()  # Получаем текущий год
            if year < 2000 or year > current_year + 30:
                QMessageBox.warning(
                    self, "Ошибка", f"Год должен быть в пределах от 2000 до {current_year + 30}."
                )
                return
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите корректную дату!")
            return

        try:
            # Вставка данных о новом шоу
            cursor.execute("INSERT INTO Show (name, date, location, organizer_id) VALUES (?, ?, ?, ?)",
                           (name, date, location, organizer_id))
            conn.commit()

            # Получаем id созданного мероприятия
            show_id = cursor.lastrowid

            # Добавление выбранных собак в шоу
            selected_dogs = self.dog_list.selectedItems()
            for dog_item in selected_dogs:
                dog_id = int(dog_item.text().split(' - ')[0])  # Извлекаем ID собаки
                try:
                    cursor.execute("INSERT INTO Result (show_id, dog_id, score) VALUES (?, ?, NULL)",
                                   (show_id, dog_id))
                except sqlite3.IntegrityError:
                    QMessageBox.warning(self, "Ошибка", f"Собака с ID {dog_id} уже связана с этой выставкой!")

            conn.commit()
            QMessageBox.information(self, "Успех", "Выставка успешно создана!")

            # Экспорт данных о выставке в Excel
            self.export_show_to_excel(show_id)

            self.close()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Ошибка", "Ошибка при создании выставки!")


class ShowListWindow(QWidget):
    def __init__(self, role):
        super().__init__()
        self.role = role
        self.setWindowTitle("Список выставок")
        self.setGeometry(300, 300, 400, 300)

        layout = QVBoxLayout()

        # Создаём элемент для отображения списка выставок
        self.show_list = QListWidget()
        self.load_shows()
        layout.addWidget(self.show_list)

        # Кнопка для удаления выбранной выставки
        if self.role == "Организатор":
            self.btn_delete_show = QPushButton("Удалить выбранную выставку")
            self.btn_delete_show.clicked.connect(self.delete_show)  # Связываем кнопку с функцией удаления
            layout.addWidget(self.btn_delete_show)

        self.setLayout(layout)

    def load_shows(self):
        """Загружает список выставок из базы данных."""
        self.show_list.clear()
        cursor.execute("SELECT id, name, date, location FROM Show")

        for row in cursor.fetchall():
            self.show_list.addItem(f"{row[0]} - {row[1]} - {row[2]} - {row[3]}")  # Формат: ID - Название - Дата - Место

    def delete_show(self):
        """Удаляет выбранную выставку из базы данных."""
        # Получаем текст выделенного элемента
        # Проверяем роль
        if self.role != "Организатор":
            QMessageBox.warning(self, "Ошибка", "Доступ запрещен! Удаление выставки доступно только организатору.")
            return
        selected_item = self.show_list.currentItem()
        if selected_item:
            # Извлекаем ID выставки из выбранного текста
            try:
                show_id = int(selected_item.text().split(' - ')[0])  # Извлекаем ID из строки
            except (IndexError, ValueError):
                QMessageBox.warning(self, "Ошибка", "Не удалось получить ID выбранной выставки!")
                return

            # Подтверждение удаления
            reply = QMessageBox.question(
                self, "Подтверждение",
                f"Вы уверены, что хотите удалить выставку с ID {show_id}?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

            if reply == QMessageBox.StandardButton.Yes:
                try:
                    # Удаление связей в таблице Result
                    cursor.execute("DELETE FROM Result WHERE show_id = ?", (show_id,))
                    # Удаление выставки из таблицы Show
                    cursor.execute("DELETE FROM Show WHERE id = ?", (show_id,))
                    conn.commit()

                    QMessageBox.information(self, "Успех", "Выставка успешно удалена!")
                    self.load_shows()  # Обновляем список выставок
                except sqlite3.Error as e:
                    QMessageBox.warning(self, "Ошибка", f"Ошибка при удалении выставки: {e}")
        else:
            QMessageBox.warning(self, "Ошибка", "Выберите выставку для удаления!")


class EnterResultsWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Выставить результаты")
        self.setGeometry(350, 350, 400, 400)
        self.layout = QVBoxLayout()

        # Поля для выбора выставки и собак
        self.show_combo = QComboBox()
        self.layout.addWidget(QLabel("Выберите выставку:"))
        self.populate_shows()
        self.show_combo.currentIndexChanged.connect(self.populate_dogs)
        self.layout.addWidget(self.show_combo)

        self.dog_combo = QComboBox()
        self.layout.addWidget(QLabel("Выберите собаку:"))
        self.layout.addWidget(self.dog_combo)

        # Поле для ввода оценки
        self.score_input = QLineEdit()
        self.score_input.setPlaceholderText("Введите оценку")

        # Создаём валидатор с диапазоном от 1 до 100
        validator = QIntValidator(1, 100, self)  # Диапазон: от 1 до 100
        self.score_input.setValidator(validator)

        # Ограничение длины ввода (целое число — максимум 3 символа)
        self.score_input.setMaxLength(3)

        self.layout.addWidget(self.score_input)

        # Кнопка "Сохранить результат"
        btn_save = QPushButton("Сохранить результат")
        btn_save.clicked.connect(self.save_result)
        self.layout.addWidget(btn_save)

        self.setLayout(self.layout)
        self.populate_dogs()

    def populate_shows(self):
        """Загружаем список выставок."""
        cursor.execute("SELECT id, name FROM Show")
        for row in cursor.fetchall():
            self.show_combo.addItem(row[1], row[0])

    def populate_dogs(self):
        """Загружаем список собак, участвующих в выбранной выставке."""
        show_id = self.show_combo.currentData()
        self.dog_combo.clear()

        cursor.execute("""
            SELECT DISTINCT Dog.id, Dog.name FROM Dog
            JOIN Result ON Dog.id = Result.dog_id
            WHERE Result.show_id = ?
        """, (show_id,))

        dogs = cursor.fetchall()

        for dog in dogs:
            self.dog_combo.addItem(dog[1], dog[0])

    def save_result(self):
        """Сохраняет результат в базу данных."""
        show_id = self.show_combo.currentData()
        dog_id = self.dog_combo.currentData()
        score = self.score_input.text()

        # Проверяем, введена ли корректная оценка
        if not score.isdigit() or int(score) < 1 or int(score) > 100:
            QMessageBox.warning(self, "Ошибка", "Введите корректное значение оценки от 1 до 100!")
            return

        try:
            # Сохраняем результат
            cursor.execute("""
                INSERT INTO Result (show_id, dog_id, score) VALUES (?, ?, ?)
            """, (show_id, dog_id, int(score)))
            conn.commit()
            QMessageBox.information(self, "Успех", "Результат успешно сохранен!")
            self.close()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Ошибка", "Произошла ошибка при сохранении результата.")


class ShowResultsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Результаты выставок")
        self.setGeometry(300, 300, 400, 300)

        layout = QVBoxLayout()

        # Добавляем выпадающее меню для выбора выставки
        self.show_filter = QComboBox()
        self.show_filter.addItem("Все выставки")
        layout.addWidget(QLabel("Фильтр по выставке:"))
        self.populate_shows()
        self.show_filter.currentIndexChanged.connect(self.load_results)  # Обработчик изменения выбора выставки
        layout.addWidget(self.show_filter)

        # Создаем элемент для отображения результатов выставок
        self.results_list = QListWidget()
        layout.addWidget(self.results_list)

        # Область "Итого"
        self.summary_label = QLabel("Итого:")
        layout.addWidget(self.summary_label)

        self.winner_label = QLabel("Победитель:")
        layout.addWidget(self.winner_label)

        self.setLayout(layout)

        # Изначально загружаем все результаты
        self.load_results()

    def populate_shows(self):
        """Загружаем список выставок для фильтрации."""
        cursor.execute("SELECT name FROM Show")
        for row in cursor.fetchall():
            self.show_filter.addItem(row[0])

    def load_results(self):
        """Загружаем результаты выставок из базы данных."""
        self.results_list.clear()
        selected_show = self.show_filter.currentText()

        if selected_show == "Все выставки":
            cursor.execute("""
                SELECT Show.name, Dog.name, Result.score FROM Result
                JOIN Show ON Result.show_id = Show.id
                JOIN Dog ON Result.dog_id = Dog.id
            """)
        else:
            cursor.execute("""
                SELECT Dog.name, AVG(Result.score) as avg_score FROM Result
                JOIN Show ON Result.show_id = Show.id
                JOIN Dog ON Result.dog_id = Dog.id
                WHERE Show.name = ?
                GROUP BY Dog.id
            """, (selected_show,))

            results = cursor.fetchall()
            scores = {}

            for row in results:
                dog_name, avg_score = row
                if avg_score is None:
                    avg_score = 0.0  # Или любое другое значение по умолчанию, если это необходимо
                self.results_list.addItem(f"Собака: {dog_name}, Средняя оценка: {avg_score:.2f}")
                scores[dog_name] = avg_score

            if scores:
                # Вычисляем победителя
                winner = max(scores, key=scores.get)
                self.winner_label.setText(f"Победитель: {winner} с оценкой {scores[winner]:.2f}")
            else:
                self.winner_label.setText("Победитель: не определен")

        if selected_show != "Все выставки":
            # Обновить метку "Итого"
            self.summary_label.setText(f"Итого: {len(results)} собак")
        else:
            self.summary_label.setText("Итого:")


# Запуск приложения
app = QApplication(sys.argv)
APP_STYLE = """
    QWidget {
        background-color: #ffffff;
        font-family: Courier New;
        font-size: 16px;
    }

    QLabel {
        color: #333;
    }

    QLineEdit {
        border: 1px solid #ccc;
        border-radius: 5px;
        padding: 8px;
        font-size: 16px;
    }

    QPushButton {
        background-color: #725f9b;
        color: white;
        padding: 10px;
        border: none;
        border-radius: 5px;
        font-size: 16px;
    }

    QPushButton:hover {
        background-color: #544672;
    }

    QPushButton:pressed {
        background-color: #451e99;
    }

    QListWidget {
        border: 1px solid #ccc;
        border-radius: 5px;
        padding: 8px;
    }

    QComboBox {
        border: 1px solid #ccc;
        border-radius: 5px;
        padding: 5px;
    }
"""

# Применяем стиль к приложению
setup_database()
app.setStyleSheet(APP_STYLE)
window = AuthWindow()
window.show()
sys.exit(app.exec())