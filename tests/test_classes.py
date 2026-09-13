"""
Тесты для классов Product и Category.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.classes import Category, Product  # noqa: E402


def test_product_init() -> None:
    """Тест инициализации объекта Product."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)

    assert product.name == "Ноутбук"
    assert product.description == "Мощный игровой ноутбук"
    assert product.price == 150000.50
    assert product.quantity == 10


def test_category_init() -> None:
    """Тест инициализации объекта Category."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    category = Category(
        "Электроника", "Товары для компьютеров", [
            product1, product2])

    assert category.name == "Электроника"
    assert category.description == "Товары для компьютеров"
    assert len(category._Category__products) == 2
    assert category._Category__products[0] == product1
    assert category._Category__products[1] == product2


def test_product_count_increment() -> None:
    """Тест увеличения счетчика товаров при создании категории."""
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)
    product3 = Product("Клавиатура", "Механическая клавиатура", 8000.00, 15)

    Category("Электроника", "Товары для компьютеров", [product1, product2])
    assert Category.product_count == 2

    Category("Аксессуары", "Дополнительные товары", [product3])
    assert Category.product_count == 3


def test_category_count_increment() -> None:
    """Тест увеличения счетчика категорий при создании категории."""
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    Category("Электроника", "Товары для компьютеров", [product1, product2])
    assert Category.category_count == 1

    Category("Аксессуары", "Дополнительные товары", [product2])
    assert Category.category_count == 2


def test_category_products_type() -> None:
    """Тест, что в __products хранятся объекты Product."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    category = Category(
        "Электроника", "Товары для компьютеров", [
            product1, product2])

    for product in category._Category__products:
        assert isinstance(product, Product)


def test_product_str_method() -> None:
    """Тест метода __str__ класса Product."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    expected = "Ноутбук, 150000.5 руб. Остаток: 10 шт."
    assert str(product) == expected


def test_category_str_method() -> None:
    """Тест метода __str__ класса Category."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    category = Category(
        "Электроника", "Товары для компьютеров", [
            product1, product2])
    expected = "Электроника, количество продуктов: 35 шт."
    assert str(category) == expected


def test_category_str_empty() -> None:
    """Тест метода __str__ для пустой категории."""
    category = Category("Пустая", "Пустая категория")
    expected = "Пустая, количество продуктов: 0 шт."
    assert str(category) == expected


def test_add_product() -> None:
    """Тест метода add_product."""
    category = Category("Электроника", "Товары для компьютеров")
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)

    assert len(category._Category__products) == 0

    category.add_product(product)

    assert len(category._Category__products) == 1
    assert category._Category__products[0] == product


def test_products_getter() -> None:
    """Тест геттера products."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    category = Category(
        "Электроника", "Товары для компьютеров", [
            product1, product2])
    expected = (
        "Ноутбук, 150000.5 руб. Остаток: 10 шт.\n"
        "Мышь, 2500.0 руб. Остаток: 25 шт."
    )
    assert category.products == expected


def test_products_getter_empty() -> None:
    """Тест геттера products для пустой категории."""
    category = Category("Пустая", "Пустая категория")
    assert category.products == ""


def test_new_product_classmethod() -> None:
    """Тест класс-метода new_product."""
    product_data = {
        "name": "Смартфон",
        "description": "Современный смартфон",
        "price": 120000.00,
        "quantity": 5,
    }

    product = Product.new_product(product_data)

    assert product.name == "Смартфон"
    assert product.description == "Современный смартфон"
    assert product.price == 120000.00
    assert product.quantity == 5


def test_price_getter() -> None:
    """Тест геттера price."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    assert product.price == 150000.50


def test_price_setter_positive() -> None:
    """Тест сеттера price с положительным значением."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product.price = 200000.00
    assert product.price == 200000.00


def test_price_setter_negative(capsys) -> None:
    """Тест сеттера price с отрицательным значением."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product.price = -5000.00

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 150000.50


def test_price_setter_zero(capsys) -> None:
    """Тест сеттера price с нулевым значением."""
    product = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product.price = 0

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 150000.50


def test_product_add_method() -> None:
    """Тест магического метода __add__ класса Product."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 100.0, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 200.0, 2)

    result = product1 + product2

    # 100 * 10 + 200 * 2 = 1000 + 400 = 1400
    assert result == 1400.0


def test_product_add_method_zero_quantity() -> None:
    """Тест __add__ с нулевым количеством."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 100.0, 0)
    product2 = Product("Мышь", "Беспроводная мышь", 200.0, 0)

    result = product1 + product2
    assert result == 0.0


def test_product_add_method_same_products() -> None:
    """Тест __add__ с одинаковыми продуктами."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150.0, 5)
    product2 = Product("Ноутбук", "Мощный игровой ноутбук", 150.0, 5)

    result = product1 + product2

    # 150 * 5 + 150 * 5 = 750 + 750 = 1500
    assert result == 1500.0
