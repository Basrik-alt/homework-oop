"""
Модуль с классами Product и Category.
"""

from typing import List


class Product:
    """
    Класс для представления продукта.

    Атрибуты:
        name (str): Название продукта.
        description (str): Описание продукта.
        price (float): Цена продукта.
        quantity (int): Количество в наличии.
    """

    def __init__(
            self,
            name: str,
            description: str,
            price: float,
            quantity: int) -> None:
        """
        Инициализирует объект Product.

        Аргументы:
            name (str): Название продукта.
            description (str): Описание продукта.
            price (float): Цена продукта.
            quantity (int): Количество в наличии.
        """
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """
    Класс для представления категории товаров.

    Атрибуты класса:
        category_count (int): Общее количество категорий.
        product_count (int): Общее количество уникальных продуктов.

    Атрибуты экземпляра:
        name (str): Название категории.
        description (str): Описание категории.
        products (List[Product]): Список товаров в категории.
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str,
                 products: List[Product]) -> None:
        """
        Инициализирует объект Category.

        Аргументы:
            name (str): Название категории.
            description (str): Описание категории.
            products (List[Product]): Список товаров в категории.
        """
        self.name = name
        self.description = description
        self.products = products

        # Увеличиваем счетчик категорий
        Category.category_count += 1

        # Увеличиваем счетчик товаров на количество продуктов в категории
        Category.product_count += len(products)
