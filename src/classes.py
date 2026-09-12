"""
Модуль с классами Product и Category.
"""

from typing import List, Optional


class Product:
    """
    Класс для представления продукта.

    Атрибуты:
        name (str): Название продукта.
        description (str): Описание продукта.
        __price (float): Цена продукта (приватный).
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
        self.__price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        """
        Класс-метод для создания продукта из словаря.

        Аргументы:
            product_data (dict): Словарь с данными продукта.

        Возвращает:
            Product: Экземпляр класса Product.
        """
        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )

    @property
    def price(self) -> float:
        """Геттер для цены."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """
        Сеттер для цены с проверкой на положительное значение.

        Аргументы:
            new_price (float): Новая цена.
        """
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    def __str__(self) -> str:
        """Возвращает строковое представление продукта."""
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """
        Магический метод сложения. Возвращает сумму произведений
        цены на количество у двух объектов.

        Аргументы:
            other (Product): Второй продукт.

        Возвращает:
            float: Сумма произведений цены на количество.
        """
        return self.__price * self.quantity + other.price * other.quantity


class Category:
    """
    Класс для представления категории товаров.

    Атрибуты класса:
        category_count (int): Общее количество категорий.
        product_count (int): Общее количество уникальных продуктов.

    Атрибуты экземпляра:
        name (str): Название категории.
        description (str): Описание категории.
        __products (List[Product]): Список товаров в категории (приватный).
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str,
                 products: Optional[List[Product]] = None) -> None:
        """
        Инициализирует объект Category.

        Аргументы:
            name (str): Название категории.
            description (str): Описание категории.
            products (Optional[List[Product]]): Список товаров в категории.
        """
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """
        Добавляет продукт в категорию.

        Аргументы:
            product (Product): Объект Product для добавления.
        """
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """
        Геттер для списка товаров. Возвращает строку с товарами.

        Возвращает:
            str: Строка с товарами.
        """
        return "\n".join(str(product) for product in self.__products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
