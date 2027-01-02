from collections.abc import Generator
from typing import Any

import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


@pytest.fixture(autouse=True)
def reset_category_counters() -> Generator[None, None, None]:
    """Сбрасывает общие счетчики категорий перед каждым тестом и возвращает исходные значения."""
    category_count = Category.category_count
    product_count = Category.product_count
    Category.category_count = 0
    Category.product_count = 0
    yield
    Category.category_count = category_count
    Category.product_count = product_count


@pytest.fixture
def product1() -> Product:
    """Возвращает первый товар для тестовой категории."""
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)


@pytest.fixture
def product2() -> Product:
    """Возвращает второй товар для тестовой категории."""
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture
def smartphone() -> Smartphone:
    """Возвращает смартфон для тестов категории."""
    return Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )


@pytest.fixture
def lawn_grass() -> LawnGrass:
    """Возвращает газонную траву для тестов категории."""
    return LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")


@pytest.fixture
def category(product1: Product, product2: Product) -> Category:
    """Возвращает категорию с двумя товарами."""
    return Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
        [product1, product2],
    )


def test_category_init(category: Category, product1: Product, product2: Product) -> None:
    """Проверяет корректность инициализации атрибутов категории."""
    assert category.name == "Смартфоны"
    assert category.description == (
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни"
    )
    assert category.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
    )
    assert isinstance(category.products, str)
    assert getattr(category, "_Category__products") == [product1, product2]
    assert not hasattr(category, "__products")


def test_category_str(category: Category) -> None:
    """Проверяет строковое представление категории с общим количеством товаров."""
    assert str(category) == "Смартфоны, количество продуктов: 13 шт."


def test_category_str_empty() -> None:
    """Проверяет строковое представление пустой категории."""
    category = Category("Аксессуары", "Пока пустая категория", [])

    assert str(category) == "Аксессуары, количество продуктов: 0 шт."


def test_counters_start_at_zero() -> None:
    """Проверяет начальные значения счетчиков категорий и товаров."""
    assert Category.category_count == 0
    assert Category.product_count == 0


def test_category_count_product_count_after_init(category: Category) -> None:
    """Проверяет, что создание категории увеличивает оба счетчика."""
    assert category.category_count == 1
    assert category.product_count == 2
    assert Category.category_count == 1
    assert Category.product_count == 2


def test_counts_for_several_categories(product1: Product, product2: Product) -> None:
    """Проверяет подсчет категорий и товаров при создании нескольких категорий."""
    first = Category("Смартфоны", "Мобильные телефоны", [product1, product2])
    tv = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
    second = Category("Телевизоры", "Телевизоры и приставки", [tv])

    assert first.category_count == 2
    assert second.category_count == 2
    assert Category.category_count == 2
    assert first.product_count == 3
    assert Category.product_count == 3


def test_category_with_empty_products() -> None:
    """Проверяет категорию без товаров: категория считается, товары нет."""
    category = Category("Аксессуары", "Пока пустая категория", [])

    assert category.products == ""
    assert Category.category_count == 1
    assert Category.product_count == 0


def test_add_product_adds_product_and_updates_counter(category: Category) -> None:
    """Проверяет добавление товара и увеличение счетчика продуктов на 1."""
    product = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)

    category.add_product(product)

    assert getattr(category, "_Category__products")[-1] is product
    assert category.products.endswith("55\" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n")
    assert str(category) == "Смартфоны, количество продуктов: 20 шт."
    assert category.product_count == 3
    assert Category.product_count == 3


def test_add_product_to_empty_category() -> None:
    """Проверяет добавление товара в категорию без товаров."""
    category = Category("Аксессуары", "Полезные мелочи", [])
    product = Product("Чехол", "Силиконовый чехол", 1500.0, 10)

    category.add_product(product)

    assert category.products == "Чехол, 1500.0 руб. Остаток: 10 шт.\n"
    assert category.product_count == 1
    assert Category.product_count == 1


def test_category_accepts_product_subclasses(smartphone: Smartphone, lawn_grass: LawnGrass) -> None:
    """Проверяет, что категория принимает наследников Product в начальном списке."""
    category = Category("Товары", "Смартфоны и газонная трава", [smartphone, lawn_grass])

    assert category.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Газонная трава, 500.0 руб. Остаток: 20 шт.\n"
    )
    assert str(category) == "Товары, количество продуктов: 25 шт."
    assert Category.category_count == 1
    assert Category.product_count == 2


def test_add_product_accepts_product_subclass(category: Category, smartphone: Smartphone) -> None:
    """Проверяет добавление наследника Product в категорию."""
    category.add_product(smartphone)

    assert getattr(category, "_Category__products")[-1] is smartphone
    assert category.products.endswith("Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n")
    assert str(category) == "Смартфоны, количество продуктов: 18 шт."
    assert Category.product_count == 3


@pytest.mark.parametrize("bad_product", ["Not a product", 123, None, object()])
def test_add_product_rejects_non_product(category: Category, bad_product: Any) -> None:
    """Проверяет, что в категорию нельзя добавить объект, не являющийся товаром."""
    with pytest.raises(TypeError, match="только товары и их наследников"):
        category.add_product(bad_product)

    assert len(getattr(category, "_Category__products")) == 2
    assert category.product_count == 2
    assert Category.product_count == 2
