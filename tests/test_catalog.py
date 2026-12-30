import json
from pathlib import Path

from src.catalog import load_categories_from_json
from src.category import Category
from src.product import Product

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "products.json"


def test_load_categories_from_json() -> None:
    """Загружает категории и товары из файла data/products.json."""
    categories = load_categories_from_json(DATA_FILE)

    assert len(categories) == 2
    assert all(isinstance(category, Category) for category in categories)

    smartphones, tvs = categories
    assert smartphones.name == "Смартфоны"
    assert smartphones.description.startswith("Смартфоны, как средство")
    smartphone_products = smartphones.products.splitlines()
    assert len(smartphone_products) == 3
    assert smartphone_products == [
        "Samsung Galaxy C23 Ultra, 180000.0 руб. Остаток: 5 шт.",
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.",
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.",
    ]

    assert tvs.name == "Телевизоры"
    assert tvs.products == "55\" QLED 4K, 123000.0 руб. Остаток: 7 шт.\n"


def test_load_categories_returns_empty_list_for_missing_file(tmp_path: Path) -> None:
    """Возвращает пустой список, если файл не найден."""
    assert load_categories_from_json(tmp_path / "missing.json") == []


def test_load_categories_returns_empty_list_for_invalid_json(tmp_path: Path) -> None:
    """Возвращает пустой список, если в файле некорректный JSON."""
    file_path = tmp_path / "broken.json"
    file_path.write_text("{", encoding="utf-8")

    assert load_categories_from_json(file_path) == []


def test_load_categories_returns_empty_list_for_non_list_json(tmp_path: Path) -> None:
    """Возвращает пустой список, если корневой элемент JSON не является списком."""
    file_path = tmp_path / "object.json"
    file_path.write_text('{"name": "Смартфоны"}', encoding="utf-8")

    assert load_categories_from_json(file_path) == []


def test_load_categories_skips_invalid_items(tmp_path: Path) -> None:
    """Пропускает некорректные категории и товары, загружая остальные данные."""
    file_path = tmp_path / "mixed.json"
    data = [
        "not a category",
        {"name": "Без товаров", "description": "Товары не список", "products": "bad"},
        {
            "name": "Аксессуары",
            "description": "Полезные мелочи",
            "products": [
                "not a product",
                {
                    "name": "Чехол",
                    "description": "Силиконовый чехол",
                    "price": 1500,
                    "quantity": 10,
                },
            ],
        },
        {"name": "Пустая категория", "description": "Без списка товаров"},
    ]
    file_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    categories = load_categories_from_json(file_path)

    assert [category.name for category in categories] == ["Аксессуары", "Пустая категория"]
    assert categories[0].products == "Чехол, 1500.0 руб. Остаток: 10 шт.\n"
    assert categories[1].products == ""
    assert isinstance(getattr(categories[0], "_Category__products")[0], Product)
