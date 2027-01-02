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

        Складывать можно только товары одного класса.

        Args:
            other: Второй товар для сложения.

        Returns:
            Сумма произведений цены на количество для обоих товаров.

        Raises:
            TypeError: Если товары относятся к разным классам.
        """
        if type(self) is not type(other):
            raise TypeError("Складывать можно только товары одного класса")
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


class Smartphone(Product):
    """Описывает смартфон с дополнительными характеристиками."""

    efficiency: float
    model: str
    memory: int
    color: str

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
        """Инициализирует смартфон характеристиками товара и своими полями.

        Args:
            name: Название смартфона.
            description: Описание смартфона.
            price: Цена смартфона.
            quantity: Количество смартфонов в наличии.
            efficiency: Производительность смартфона.
            model: Модель смартфона.
            memory: Объем встроенной памяти.
            color: Цвет смартфона.
        """
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Описывает газонную траву с дополнительными характеристиками."""

    country: str
    germination_period: str
    color: str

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
        """Инициализирует газонную траву характеристиками товара и своими полями.

        Args:
            name: Название газонной травы.
            description: Описание газонной травы.
            price: Цена газонной травы.
            quantity: Количество газонной травы в наличии.
            country: Страна-производитель.
            germination_period: Срок прорастания.
            color: Цвет газонной травы.
        """
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
