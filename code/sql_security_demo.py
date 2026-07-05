import sqlite3


DB_NAME = "shop.db"


def main():
    """Показывает плохой и хороший способ подставлять пользовательский ввод в SQL."""
    # Пример значения, которое мог ввести пользователь.
    user_input = "%FIT%"

    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()

        # Плохой пример: пользовательский ввод склеивается с SQL-строкой.
        # Это риск SQL-инъекции, потому что user_input может изменить смысл запроса.
        sql = "SELECT * FROM products WHERE sku LIKE '" + user_input + "'"
        print("Небезопасный SQL только для демонстрации:")
        print(sql)

        # Хороший пример: значение передается отдельно через placeholder ?.
        # SQLite безопасно обработает user_input как данные, а не как часть SQL-кода.
        cursor.execute("SELECT * FROM products WHERE UPPER(sku) LIKE UPPER(?)", (user_input,))
        products = cursor.fetchall()

    print(f"Найдено товаров безопасным запросом: {len(products)}")


if __name__ == "__main__":
    main()
