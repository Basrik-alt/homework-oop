"""
Модуль с классами Product, Smartphone, LawnGrass и Category.
"""

from typing import List, Optional


class Product:
    """
    Базовый класс для представления продукта.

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
        Магический метод сложения. Складывает только товары одного класса.

        Аргументы:
            other (Product): Второй продукт.

        Возвращает:
            float: Сумма произведений цены на количество.

        Исключения:
            TypeError: Если классы товаров не совпадают.
        """
        if type(self) is not type(other):
            raise TypeError(
                f"Нельзя складывать товары разных классов: "
                f"{type(self).__name__} и {type(other).__name__}"
            )
        return self.__price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """
    Класс для представления смартфона.

    Дополнительные атрибуты:
        efficiency (float): Производительность.
        model (str): Модель.
        memory (int): Объём встроенной памяти.
        color (str): Цвет.
    """

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        """
        Инициализирует объект Smartphone.
        """
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """
    Класс для представления газонной травы.

    Дополнительные атрибуты:
        country (str): Страна-производитель.
        germination_period (str): Срок прорастания.
        color (str): Цвет.
    """

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        """
        Инициализирует объект LawnGrass.
        """
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


class Category:
    """
    Класс для представления категории товаров.

    Атрибуты класса:
        category_count (int): Общее количество категорий.
        product_count (int): Общее количество уникальных продуктов.
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(
        self,
        name: str,
        description: str,
        products: Optional[List[Product]] = None,
    ) -> None:
        """
        Инициализирует объект Category.
        """
        self.name = name
        self.description = description
        self.__products = []

        if products:
            for product in products:
                self.add_product(product)

        Category.category_count += 1

    def add_product(self, product: Product) -> None:
        """
        Добавляет продукт в категорию. Принимает только объекты Product
        и его наследников.
        """
        if not isinstance(product, Product):
            raise TypeError(
                f"Можно добавлять только объекты класса Product "
                f"или его наследников, а не {type(product).__name__}"
            )
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """
        Геттер для списка товаров. Возвращает строку с товарами.
        """
        return "\n".join(str(product) for product in self.__products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
