import sqlite3
import random
import datetime


DB_NAME = "shop.db"
PRODUCT_COUNT = 120
ORDER_COUNT = 30


CATEGORIES = [
    "Фитнес",
    "Бег",
    "Йога",
    "Бокс",
    "Плавание",
    "Велоспорт",
    "Питание",
    "Аксессуары",
]


CATEGORY_PREFIXES = {
    "Фитнес": "FIT",
    "Бег": "RUN",
    "Йога": "YOG",
    "Бокс": "BOX",
    "Плавание": "SWM",
    "Велоспорт": "CYC",
    "Питание": "NTR",
    "Аксессуары": "ACC",
}


PRODUCT_NAMES = {
    "Фитнес": [
        "гантели неопреновые",
        "эспандер ленточный",
        "коврик тренировочный",
        "утяжелители для рук",
        "ролик для пресса",
    ],
    "Бег": [
        "кроссовки беговые",
        "пояс для бега",
        "носки компрессионные",
        "ветровка беговая",
        "бутылка спортивная",
    ],
    "Йога": [
        "блок для йоги",
        "ремень для растяжки",
        "коврик для йоги",
        "валик для медитации",
        "полотенце для йоги",
    ],
    "Бокс": [
        "перчатки боксерские",
        "бинты боксерские",
        "капа защитная",
        "мешок боксерский",
        "шлем тренировочный",
    ],
    "Плавание": [
        "очки для плавания",
        "шапочка плавательная",
        "доска для плавания",
        "ласты тренировочные",
        "зажим для носа",
    ],
    "Велоспорт": [
        "шлем велосипедный",
        "перчатки вело",
        "фонарь передний",
        "насос велосипедный",
        "сумка подседельная",
    ],
    "Питание": [
        "протеиновый батончик",
        "изотоник порошковый",
        "аминокислоты BCAA",
        "протеин сывороточный",
        "витаминный комплекс",
    ],
    "Аксессуары": [
        "сумка спортивная",
        "шейкер для коктейлей",
        "напульсники хлопковые",
        "полотенце спортивное",
        "браслет фитнес",
    ],
}


CUSTOMER_NAMES = [
    "Алексей Иванов",
    "Мария Петрова",
    "Дмитрий Соколов",
    "Анна Смирнова",
    "Ирина Волкова",
    "Сергей Кузнецов",
    "Ольга Морозова",
    "Павел Федоров",
    "Елена Новикова",
    "Никита Орлов",
]


def make_product_name(category, number):
    """Собирает осмысленное название товара на русском языке."""
    base_name = random.choice(PRODUCT_NAMES[category])
    variants = ["базовый", "профессиональный", "легкий", "усиленный", "универсальный"]
    return f"{base_name.capitalize()} {random.choice(variants)} #{number}"


def generate_products():
    """Генерирует список товаров для вставки в таблицу products."""
    products = []
    category_counters = {}

    for number in range(1, PRODUCT_COUNT + 1):
        category = CATEGORIES[(number - 1) % len(CATEGORIES)]
        category_counters[category] = category_counters.get(category, 0) + 1

        sku = f"{CATEGORY_PREFIXES[category]}-{category_counters[category]:03d}"
        name = make_product_name(category, number)
        price = round(random.uniform(100, 10000), 2)
        stock = random.randint(0, 100)
        is_active = 1

        products.append((sku, name, category, price, stock, is_active))

    return products


def generate_orders(product_ids):
    """Генерирует заказы, которые ссылаются на реальные id товаров."""
    orders = []
    today = datetime.date.today()

    for _ in range(ORDER_COUNT):
        product_id = random.choice(product_ids)
        customer_name = random.choice(CUSTOMER_NAMES)
        qty = random.randint(1, 5)
        days_ago = random.randint(0, 60)
        order_date = (today - datetime.timedelta(days=days_ago)).isoformat()

        orders.append((product_id, customer_name, qty, order_date))

    return orders


def main():
    """Очищает таблицы и заполняет базу тестовыми данными."""
    random.seed(42)

    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.cursor()

        # Сначала очищаем заказы, потому что они зависят от товаров.
        cursor.execute("DELETE FROM orders")
        cursor.execute("DELETE FROM products")
        cursor.execute("DELETE FROM sqlite_sequence WHERE name IN (?, ?)", ("orders", "products"))

        # Добавляем товары параметризованным запросом.
        products = generate_products()
        cursor.executemany(
            """
            INSERT INTO products (sku, name, category, price, stock, is_active)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            products,
        )

        # Получаем реальные product_id после вставки товаров.
        cursor.execute("SELECT id FROM products")
        product_ids = [row[0] for row in cursor.fetchall()]

        # Добавляем заказы только для существующих товаров.
        orders = generate_orders(product_ids)
        cursor.executemany(
            """
            INSERT INTO orders (product_id, customer_name, qty, order_date)
            VALUES (?, ?, ?, ?)
            """,
            orders,
        )

    print(f"Добавлено товаров: {len(products)}")
    print(f"Добавлено заказов: {len(orders)}")


if __name__ == "__main__":
    main()
