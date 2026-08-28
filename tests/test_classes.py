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
        "Электроника", "Товары для компьютеров", [product1, product2]
    )

    assert category.name == "Электроника"
    assert category.description == "Товары для компьютеров"
    assert len(category.products) == 2
    assert category.products[0] == product1
    assert category.products[1] == product2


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
    """Тест, что в products хранятся объекты Product."""
    product1 = Product("Ноутбук", "Мощный игровой ноутбук", 150000.50, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 2500.00, 25)

    category = Category(
        "Электроника", "Товары для компьютеров", [product1, product2]
    )

    for product in category.products:
        assert isinstance(product, Product)
