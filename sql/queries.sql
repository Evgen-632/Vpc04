-- 1. Ручной INSERT: тестовый товар
INSERT INTO products (sku, name, category, price, stock)
VALUES ('TEST-001', 'Тестовый товар для удаления', 'Тест', 100, 1);

-- 2. Ручной INSERT: новая услуга
INSERT INTO products (sku, name, category, price, stock)
VALUES ('NEW-001', 'Абонемент на пробную тренировку', 'Услуги', 500, 100);

-- 3. Ручной INSERT: подарочный сертификат
INSERT INTO products (sku, name, category, price, stock)
VALUES ('NEW-002', 'Подарочный сертификат', 'Услуги', 3000, 20);

-- Массовая вставка заказов
INSERT INTO orders (product_id, customer_name, qty, order_date)
VALUES
(1, 'Иван Петров', 2, '2026-06-30'),
(2, 'Мария Смирнова', 1, '2026-06-30'),
(3, 'Алексей Иванов', 3, '2026-07-01');

-- Скидка 10% на категорию Йога
UPDATE products
SET price = ROUND(price * 0.9, 2)
WHERE category = 'Йога';

-- Исправление цены по SKU
UPDATE products
SET price = 3490
WHERE sku = 'NEW-002';

-- Уменьшение остатка конкретного товара
UPDATE products
SET stock = stock - 1
WHERE sku = 'FIT-001' AND stock > 0;

-- Удаление тестовой записи
DELETE FROM products
WHERE sku = 'TEST-001';

-- Топ-N по цене
SELECT
    sku,
    name,
    category,
    price
FROM products
WHERE is_active = 1
ORDER BY price DESC
LIMIT 10;

-- Агрегация
SELECT
    category,
    COUNT(*) AS product_count,
    ROUND(AVG(price), 2) AS avg_price
FROM products
GROUP BY category
HAVING COUNT(*) > 5
ORDER BY product_count DESC;

-- LIKE через UPPER
SELECT
    sku,
    name,
    category,
    price
FROM products
WHERE UPPER(sku) LIKE 'BOX%'
ORDER BY sku;

-- JOIN: заказы с названием товара
SELECT
    orders.id AS order_id,
    orders.customer_name,
    orders.order_date,
    products.name AS product_name,
    products.category,
    orders.qty,
    products.price,
    ROUND(orders.qty * products.price, 2) AS order_sum
FROM orders
JOIN products ON orders.product_id = products.id
ORDER BY orders.order_date, orders.id;

-- JOIN: сумма по категориям
SELECT
    products.category,
    COUNT(orders.id) AS orders_count,
    SUM(orders.qty) AS total_qty,
    ROUND(SUM(orders.qty * products.price), 2) AS total_sum
FROM orders
JOIN products ON orders.product_id = products.id
GROUP BY products.category
ORDER BY total_sum DESC;

