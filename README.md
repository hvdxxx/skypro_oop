# Учебный интернет-магазин

Учебный проект по объектно-ориентированному программированию на Python. В проекте описаны основные сущности интернет-магазина: товары, категории и загрузка каталога из JSON.

## Установка

1. Клонируйте репозиторий:

```
git clone https://github.com/hvdxxx/skypro_oop
```

2. Установите зависимости:

```
poetry install --with test,lint
```

## Модуль product

Модуль `src/product.py` содержит класс `Product` с атрибутами `name`, `description`, `price` и `quantity`, а также его наследников `Smartphone` и `LawnGrass`.

Цена хранится в приватном атрибуте `__price`. Геттер `price` возвращает текущую цену, а сеттер принимает только положительные значения. При попытке установить нулевую или отрицательную цену выводится сообщение `Цена не должна быть нулевая или отрицательная`, а прежняя цена сохраняется.

Класс-метод `Product.new_product(product_data)` создает товар из словаря с ключами `name`, `description`, `price` и `quantity`.

Метод `__str__` возвращает строку вида `Название продукта, X руб. Остаток: X шт.` Метод `__add__` складывает товары только одного класса и возвращает полную стоимость всех единиц на складе: сумма произведений цены на количество для каждого товара. При попытке сложить товары разных классов, например `Smartphone` и `LawnGrass`, выбрасывается `TypeError`.

Класс `Smartphone` наследует `Product` и добавляет атрибуты `efficiency`, `model`, `memory` и `color`. Класс `LawnGrass` наследует `Product` и добавляет атрибуты `country`, `germination_period` и `color`. Оба наследника вызывают инициализатор базового класса через `super()` и используют его строковое представление и сложение.

```python
from src.product import Product

product = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)

print(product.name)
print(product.description)
print(product.price)
print(product.quantity)

product.price = 200000.0
print(product.price)

new_product = Product.new_product(
    {
        "name": "Samsung Galaxy S23 Ultra",
        "description": "256GB, Серый цвет, 200MP камера",
        "price": 180000.0,
        "quantity": 5,
    }
)
print(new_product.name)
```

## Модуль category

Модуль `src/category.py` содержит класс `Category` с атрибутами `name`, `description` и приватным списком товаров `__products`.

Метод `add_product(product)` проверяет через `isinstance`, что передан объект класса `Product` или его наследника, иначе выбрасывает `TypeError`. Подходящий товар добавляется в приватный список, а счетчик продуктов увеличивается на 1. Геттер `products` возвращает строку со всеми товарами категории: каждый товар преобразуется через `Product.__str__` и занимает отдельную строку.

Метод `__str__` категории возвращает строку вида `Название категории, количество продуктов: X шт.` Количество продуктов считается как сумма `quantity` всех товаров в приватном списке категории.

Класс ведет общие счетчики `category_count` и `product_count`: при создании категории первый увеличивается на 1, а второй на количество товаров в ее списке. Каждый вызов `add_product` также увеличивает `product_count` на 1.

```python
from src.category import Category
from src.product import Product

phone = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
smartphones = Category("Смартфоны", "Мобильные телефоны", [phone])

print(smartphones.products)
print(Category.category_count)  # 1
print(Category.product_count)  # 1

tv = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
smartphones.add_product(tv)
print(smartphones.products)
print(Category.product_count)  # 2
```

## Модуль catalog

Модуль `src/catalog.py` содержит функцию `load_categories_from_json(file_path)`, которая читает JSON с категориями и товарами из `data/products.json` и создает объекты `Category` и `Product`. Если файл не найден, содержит некорректный JSON или данные не являются списком, функция возвращает пустой список.

```python
from src.catalog import load_categories_from_json

categories = load_categories_from_json("data/products.json")
```

## Демонстрационные сценарии

Сценарий из задания 14.1 находится в файле `14.1_main.py`:

```
poetry run python 14.1_main.py
```

Сценарий из задания 14.2 находится в файле `14.2_main.py`:

```
poetry run python 14.2_main.py
```

Сценарий из задания 15.1 находится в файле `15.1_main.py`:

```
poetry run python 15.1_main.py
```

Сценарий из задания 16.1 находится в файле `16.1_main.py`:

```
poetry run python 16.1_main.py
```

## Данные

Категории и товары учебного интернет-магазина находятся в `data/products.json`.

## Тестирование

Тесты написаны с использованием `pytest` и находятся в каталоге `tests/`.

Запуск тестов:

```
poetry run pytest
```

Запуск тестов с отчетом о покрытии:

```
poetry run pytest --cov=src --cov-report=html:coverage_report --cov-report=term-missing
```

HTML-отчет о покрытии сохраняется в каталоге `coverage_report/`. Откройте файл `coverage_report/index.html`.

Проверка кода линтерами и типами:

```
poetry run flake8 src tests 14.1_main.py 14.2_main.py 15.1_main.py 16.1_main.py
poetry run isort --check-only src tests 14.1_main.py 14.2_main.py 15.1_main.py 16.1_main.py
poetry run mypy src tests
```
