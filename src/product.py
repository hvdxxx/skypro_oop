"""Класс товара для учебного интернет-магазина."""

from typing import Any


class Product:
    """Описывает товар: название, описание, цену и количество на складе."""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        """Инициализирует товар переданными значениями.

        Args:
            name: Название товара.
            description: Описание товара.
            price: Цена товара.
            quantity: Количество товара в наличии.
        """
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    def __str__(self) -> str:
        """Возвращает строковое представление товара."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """Возвращает полную стоимость товаров на складе.

        Args:
            other: Второй товар для сложения.

        Returns:
            Сумма произведений цены на количество для обоих товаров.
        """
        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(cls, product_data: dict[str, Any]) -> "Product":
        """Создает товар из словаря с его характеристиками.

        Args:
            product_data: Словарь с ключами name, description, price и quantity.

        Returns:
            Новый экземпляр класса Product.
        """
        return cls(
            name=str(product_data["name"]),
            description=str(product_data["description"]),
            price=float(product_data["price"]),
            quantity=int(product_data["quantity"]),
        )

    @property
    def price(self) -> float:
        """Возвращает текущую цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Устанавливает положительную цену товара.

        Если новая цена равна нулю или отрицательная, выводит сообщение
        и оставляет прежнее значение цены.

        Args:
            new_price: Новое значение цены товара.
        """
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")
