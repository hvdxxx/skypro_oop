"""Класс категории товаров для учебного интернет-магазина."""

from src.product import Product


class Category:
    """Описывает категорию товаров и ведет общие счетчики категорий и товаров."""

    name: str
    description: str
    __products: list[Product]
    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """Инициализирует категорию и обновляет общие счетчики.

        Args:
            name: Название категории.
            description: Описание категории.
            products: Список товаров категории.
        """
        self.name = name
        self.description = description
        self.__products = products
        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product: Product) -> None:
        """Добавляет товар в категорию и увеличивает счетчик продуктов.

        Args:
            product: Товар или его наследник для добавления в категорию.

        Raises:
            TypeError: Если передан объект, не являющийся товаром или его наследником.
        """
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавлять только товары и их наследников")
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает строку со всеми товарами категории."""
        return "".join(f"{product}\n" for product in self.__products)

    def __str__(self) -> str:
        """Возвращает название категории и общее количество товаров на складе."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."
