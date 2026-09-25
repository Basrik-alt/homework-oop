"""
Тесты для классов.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.classes import (  # noqa: E402
    BaseProduct,
    Category,
    LawnGrass,
    LoggingMixin,
    Product,
    Smartphone,
)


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
    assert len(category._Category__products) == 2


def test_product_count_increment() -> None:
    """Тест увеличения счетчика товаров."""
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Описание", 150000.50, 10)
    product2 = Product("Мышь", "Описание", 2500.00, 25)

    Category("Электроника", "Описание", [product1, product2])
    assert Category.product_count == 2


def test_category_count_increment() -> None:
    """Тест увеличения счетчика категорий."""
    Category.category_count = 0
    Category.product_count = 0

    product1 = Product("Ноутбук", "Описание", 150000.50, 10)

    Category("Электроника", "Описание", [product1])
    assert Category.category_count == 1

    Category("Аксессуары", "Описание", [product1])
    assert Category.category_count == 2


def test_product_str_method() -> None:
    """Тест метода __str__ класса Product."""
    product = Product("Ноутбук", "Описание", 150000.50, 10)
    expected = "Ноутбук, 150000.5 руб. Остаток: 10 шт."
    assert str(product) == expected


def test_category_str_method() -> None:
    """Тест метода __str__ класса Category."""
    product1 = Product("Ноутбук", "Описание", 100.0, 10)
    product2 = Product("Мышь", "Описание", 50.0, 25)

    category = Category("Электроника", "Описание", [product1, product2])
    expected = "Электроника, количество продуктов: 35 шт."
    assert str(category) == expected


def test_add_product() -> None:
    """Тест метода add_product."""
    category = Category("Электроника", "Описание")
    product = Product("Ноутбук", "Описание", 150000.50, 10)

    category.add_product(product)
    assert len(category._Category__products) == 1


def test_products_getter() -> None:
    """Тест геттера products."""
    product1 = Product("Ноутбук", "Описание", 150000.50, 10)
    product2 = Product("Мышь", "Описание", 2500.00, 25)

    category = Category("Электроника", "Описание", [product1, product2])
    expected = (
        "Ноутбук, 150000.5 руб. Остаток: 10 шт.\n"
        "Мышь, 2500.0 руб. Остаток: 25 шт."
    )
    assert category.products == expected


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
    assert product.price == 120000.00


def test_price_setter_positive() -> None:
    """Тест сеттера price с положительным значением."""
    product = Product("Ноутбук", "Описание", 150000.50, 10)
    product.price = 200000.00
    assert product.price == 200000.00


def test_price_setter_negative(capsys) -> None:
    """Тест сеттера price с отрицательным значением."""
    product = Product("Ноутбук", "Описание", 150000.50, 10)
    product.price = -5000.00

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 150000.50


def test_price_setter_zero(capsys) -> None:
    """Тест сеттера price с нулевым значением."""
    product = Product("Ноутбук", "Описание", 150000.50, 10)
    product.price = 0

    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_product_add_method() -> None:
    """Тест __add__ класса Product."""
    product1 = Product("Ноутбук", "Описание", 100.0, 10)
    product2 = Product("Мышь", "Описание", 200.0, 2)

    result = product1 + product2
    assert result == 1400.0


def test_product_add_different_types_raises() -> None:
    """Тест, что сложение разных классов вызывает TypeError."""
    product = Product("Ноутбук", "Описание", 100.0, 10)
    smartphone = Smartphone(
        "Samsung", "Описание", 100.0, 5, 95.5, "S23", 256, "Серый"
    )

    with pytest.raises(TypeError):
        product + smartphone


def test_base_product_is_abstract() -> None:
    """Тест, что BaseProduct — абстрактный класс."""
    with pytest.raises(TypeError):
        BaseProduct("Тест", "Описание", 100.0, 5)


def test_product_is_subclass_of_base_product() -> None:
    """Тест, что Product — наследник BaseProduct."""
    assert issubclass(Product, BaseProduct)


def test_smartphone_is_subclass_of_product() -> None:
    """Тест, что Smartphone — наследник Product."""
    assert issubclass(Smartphone, Product)


def test_lawn_grass_is_subclass_of_product() -> None:
    """Тест, что LawnGrass — наследник Product."""
    assert issubclass(LawnGrass, Product)


def test_smartphone_init() -> None:
    """Тест инициализации Smartphone."""
    smartphone = Smartphone(
        "Samsung Galaxy S23 Ultra", "Описание", 180000.0, 5,
        95.5, "S23 Ultra", 256, "Серый"
    )

    assert smartphone.name == "Samsung Galaxy S23 Ultra"
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_lawn_grass_init() -> None:
    """Тест инициализации LawnGrass."""
    grass = LawnGrass(
        "Газонная трава", "Описание", 500.0, 20,
        "Россия", "7 дней", "Зеленый"
    )

    assert grass.name == "Газонная трава"
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"


def test_add_smartphone_with_smartphone() -> None:
    """Тест сложения двух смартфонов."""
    s1 = Smartphone("Samsung", "Описание", 100.0, 5, 95.5, "S23", 256, "Серый")
    s2 = Smartphone("Iphone", "Описание", 200.0, 2, 98.2, "15", 512, "Серый")

    assert s1 + s2 == 900.0


def test_add_lawn_grass_with_lawn_grass() -> None:
    """Тест сложения двух газонных трав."""
    g1 = LawnGrass(
        "Трава1",
        "Описание",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый")
    g2 = LawnGrass("Трава2", "Описание", 450.0, 15, "США", "5 дней", "Темный")

    assert g1 + g2 == 16750.0


def test_add_product_with_invalid_type() -> None:
    """Тест, что добавление не-Product вызывает TypeError."""
    category = Category("Смартфоны", "Описание")

    with pytest.raises(TypeError):
        category.add_product("Not a product")


def test_add_product_with_subclass() -> None:
    """Тест, что можно добавлять наследников Product."""
    category = Category("Смартфоны", "Описание")
    smartphone = Smartphone(
        "Samsung", "Описание", 100.0, 5, 95.5, "S23", 256, "Серый"
    )

    category.add_product(smartphone)
    assert len(category._Category__products) == 1


def test_logging_mixin_prints(capsys) -> None:
    """Тест, что миксин печатает информацию при создании объекта."""
    Product("Тестовый продукт", "Описание", 100.0, 5)
    captured = capsys.readouterr()

    assert "Product" in captured.out
    assert "Тестовый продукт" in captured.out


def test_logging_mixin_is_in_product_mro() -> None:
    """Тест, что LoggingMixin есть в цепочке наследования Product."""
    assert LoggingMixin in Product.__mro__


def test_product_zero_quantity_raises() -> None:
    """Тест: создание продукта с нулевым количеством вызывает ValueError."""
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен"
    ):
        Product("Тест", "Описание", 100.0, 0)


def test_middle_price_with_products() -> None:
    """Тест подсчёта средней цены с товарами."""
    product1 = Product("Ноутбук", "Описание", 100.0, 5)
    product2 = Product("Мышь", "Описание", 200.0, 10)

    category = Category("Электроника", "Описание", [product1, product2])

    assert category.middle_price() == 150.0


def test_middle_price_empty_category() -> None:
    """Тест подсчёта средней цены для пустой категории."""
    category = Category("Пустая", "Описание", [])

    assert category.middle_price() == 0


def test_middle_price_single_product() -> None:
    """Тест подсчёта средней цены с одним товаром."""
    product = Product("Ноутбук", "Описание", 100.0, 5)

    category = Category("Электроника", "Описание", [product])

    assert category.middle_price() == 100.0
