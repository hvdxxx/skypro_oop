import pytest

from src.product import Product


@pytest.fixture
def product() -> Product:
    """Возвращает товар с заполненными характеристиками."""
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)


def test_product_init(product: Product) -> None:
    """Проверяет корректность инициализации всех атрибутов товара."""
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_product_attributes_are_independent() -> None:
    """Проверяет, что у разных товаров собственные значения атрибутов."""
    first = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    second = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    assert first.name != second.name
    assert first.price != second.price
    assert second.quantity == 14


def test_product_str(product: Product) -> None:
    """Проверяет строковое представление товара."""
    assert str(product) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."

    product.price = 170000.0

    assert str(product) == "Samsung Galaxy S23 Ultra, 170000.0 руб. Остаток: 5 шт."


def test_product_add() -> None:
    """Проверяет, что сложение товаров возвращает общую стоимость товаров на складе."""
    first = Product("Чехол", "Силиконовый чехол", 100.0, 10)
    second = Product("Пленка", "Защитная пленка", 200.0, 2)

    assert first + second == 1400.0
    assert second + first == 1400.0
    assert first + first == 2000.0


def test_price_is_private(product: Product) -> None:
    """Проверяет, что цена хранится в приватном атрибуте и доступна через геттер."""
    assert product.price == 180000.0
    assert getattr(product, "_Product__price") == 180000.0
    assert not hasattr(product, "__price")


def test_price_setter_updates_price(product: Product) -> None:
    """Проверяет, что сеттер устанавливает положительную цену."""
    product.price = 170000.0

    assert product.price == 170000.0


@pytest.mark.parametrize("new_price", [0, 0.0, -1, -100.5])
def test_price_setter_rejects_non_positive_price(
    product: Product, new_price: float, capsys: pytest.CaptureFixture[str]
) -> None:
    """Проверяет, что сеттер не принимает нулевую и отрицательную цену."""
    product.price = new_price

    assert product.price == 180000.0
    assert capsys.readouterr().out == "Цена не должна быть нулевая или отрицательная\n"


def test_new_product_creates_product_from_dict() -> None:
    """Проверяет создание товара класс-методом new_product из словаря."""
    product = Product.new_product(
        {
            "name": "Samsung Galaxy S23 Ultra",
            "description": "256GB, Серый цвет, 200MP камера",
            "price": 180000.0,
            "quantity": 5,
        }
    )

    assert isinstance(product, Product)
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_new_product_converts_dict_values() -> None:
    """Проверяет, что new_product приводит значения словаря к нужным типам."""
    product = Product.new_product(
        {
            "name": "Чехол",
            "description": "Силиконовый чехол",
            "price": "1500",
            "quantity": "10",
        }
    )

    assert product.price == 1500.0
    assert isinstance(product.price, float)
    assert product.quantity == 10
    assert isinstance(product.quantity, int)
