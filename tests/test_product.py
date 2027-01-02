import pytest

from src.product import LawnGrass, Product, Smartphone


@pytest.fixture
def product() -> Product:
    """Возвращает товар с заполненными характеристиками."""
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)


@pytest.fixture
def smartphone() -> Smartphone:
    """Возвращает смартфон с заполненными характеристиками."""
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
    """Возвращает газонную траву с заполненными характеристиками."""
    return LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")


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


def test_smartphone_init(smartphone: Smartphone) -> None:
    """Проверяет, что смартфон наследует Product и хранит свои характеристики."""
    assert isinstance(smartphone, Product)
    assert smartphone.name == "Samsung Galaxy S23 Ultra"
    assert smartphone.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone.price == 180000.0
    assert smartphone.quantity == 5
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_lawn_grass_init(lawn_grass: LawnGrass) -> None:
    """Проверяет, что газонная трава наследует Product и хранит свои характеристики."""
    assert isinstance(lawn_grass, Product)
    assert lawn_grass.name == "Газонная трава"
    assert lawn_grass.description == "Элитная трава для газона"
    assert lawn_grass.price == 500.0
    assert lawn_grass.quantity == 20
    assert lawn_grass.country == "Россия"
    assert lawn_grass.germination_period == "7 дней"
    assert lawn_grass.color == "Зеленый"


def test_subclasses_inherit_product_str(smartphone: Smartphone, lawn_grass: LawnGrass) -> None:
    """Проверяет, что наследники используют строковое представление Product."""
    assert str(smartphone) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    assert str(lawn_grass) == "Газонная трава, 500.0 руб. Остаток: 20 шт."


def test_subclasses_add_same_class(smartphone: Smartphone, lawn_grass: LawnGrass) -> None:
    """Проверяет сложение товаров одного класса-наследника."""
    second_smartphone = Smartphone(
        "Iphone 15", "512GB, Gray space", 210000.0, 8, 98.2, "15", 512, "Gray space"
    )
    second_lawn_grass = LawnGrass(
        "Газонная трава 2", "Выносливая трава", 450.0, 15, "США", "5 дней", "Темно-зеленый"
    )

    assert smartphone + second_smartphone == 2580000.0
    assert second_smartphone + smartphone == 2580000.0
    assert lawn_grass + second_lawn_grass == 16750.0
    assert second_lawn_grass + lawn_grass == 16750.0


def test_add_rejects_different_product_classes(
    product: Product, smartphone: Smartphone, lawn_grass: LawnGrass
) -> None:
    """Проверяет, что товары разных классов складывать нельзя."""
    with pytest.raises(TypeError, match="только товары одного класса"):
        smartphone + lawn_grass

    with pytest.raises(TypeError, match="только товары одного класса"):
        lawn_grass + smartphone

    with pytest.raises(TypeError, match="только товары одного класса"):
        product + smartphone

    with pytest.raises(TypeError, match="только товары одного класса"):
        smartphone + product
