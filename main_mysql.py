import mysql.connector

import os
from dotenv import load_dotenv

load_dotenv()

configs = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_USER_PASSWORD")
}

with mysql.connector.connect(**configs) as conn:
    with conn.cursor() as cursor:
        # Создание таблицы если ее нет
        cursor.execute("CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255) NOT NULL, salary DECIMAL(10, 2) NOT NULL)")

        # Добавляем одного пользователя
        cursor.execute("INSERT INTO users (name, salary) VALUES (%s, %s)", ("Misha", 3300.00))

        # Добавляем несколько пользователе сразу
        users = [
            ("Ann", 2250.00),
            ("Lenny", 1830.00),
        ]
        cursor.executemany("INSERT INTO users (name, salary) VALUES (%s, %s)", users)

        # Созранить изменения в БД
        conn.commit()

        # Получить пользователей по фильтру
        cursor.execute(
            "SELECT * FROM users WHERE salary > 1400 AND salary <= 2500 LIMIT 50"
        )

        print(cursor.fetchall())

        # Чтение всех пользователей
        cursor.execute("SELECT * FROM users")
        print(cursor.fetchall())

        # Чтение одной строки из таблицы users

        cursor.execute(
            "SELECT * FROM users WHERE id = %s",
            (3,)
        )

        user = cursor.fetchone()

        print(user)

        # Запись новой строки в таблицу users

        cursor.execute(
            "INSERT INTO users (name, salary) VALUES (%s, %s)",
            ("Ainel", 2500.00),
        )

        conn.commit()

        print("Пользователь добавлен")

        # Удаление строки из таблицы users

        cursor.execute(
            "DELETE FROM users WHERE id = %s",
            (1,)
        )

        conn.commit()

        print("Пользователь удален")

# cursor = conn.cursor()
# cursor.execute("SELECT VERSION()")
# print("Database version : ", cursor.fetchone()[0])

# cursor.execute("select * from users")
# print(cursor.fetchall())
