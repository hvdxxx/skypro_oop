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

Модуль `src/product.py` содержит класс `Product` с атрибутами `name`, `description`, `price` и `quantity`.

```python
from src.product import Product

product = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)

print(product.name)
print(product.description)
print(product.price)
print(product.quantity)
```

## Модуль category

Модуль `src/category.py` содержит класс `Category` с атрибутами `name`, `description` и `products`. Класс ведет общие счетчики `category_count` и `product_count`: при создании категории первый увеличивается на 1, а второй на количество товаров в ее списке.

```python
from src.category import Category
from src.product import Product

phone = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
smartphones = Category("Смартфоны", "Мобильные телефоны", [phone])

print(Category.category_count)  # 1
print(Category.product_count)  # 1
```

## Модуль catalog

Модуль `src/catalog.py` содержит функцию `load_categories_from_json(file_path)`, которая читает JSON с категориями и товарами из `data/products.json` и создает объекты `Category` и `Product`. Если файл не найден, содержит некорректный JSON или данные не являются списком, функция возвращает пустой список.

```python
from src.catalog import load_categories_from_json

categories = load_categories_from_json("data/products.json")
```

## Демонстрационный сценарий

Сценарий из задания находится в файле `14.1_main.py`. Запуск:

```
poetry run python 14.1_main.py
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
poetry run flake8 src tests 14.1_main.py
poetry run isort --check-only src tests 14.1_main.py
poetry run mypy src tests
```
