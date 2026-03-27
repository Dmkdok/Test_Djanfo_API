## Food API (Django + DRF)

REST API для получения категорий меню и опубликованных блюд ресторана.

## Описание проекта

Основные сущности:
- `FoodCategory` (категория блюд)
- `Food` (блюдо)

Правила выдачи API:
- в выборку попадают только блюда, где `is_publish=True`;
- категории без опубликованных блюд не попадают в ответ;
- endpoint: `127.0.0.1:8000/api/v1/foods/`;
- формат JSON: список категорий с вложенным списком блюд.

## Что реализовано

- API endpoint `GET /api/v1/foods/`
- Сериализация категорий с вложенными блюдами
- Фильтрация блюд по `is_publish=True`
- Исключение пустых категорий (без опубликованных блюд)
- Оптимизация выборки через Django ORM (`Prefetch`)

Основная логика находится в:
- `foods/views.py`
- `foods/serializers.py`
- `foods/models.py`

## Технологии

- Python 3.11+
- Django 5.2
- Django REST Framework
- SQLite (по умолчанию)

## Быстрый старт

### 1) Клонирование и переход в проект

```bash
git clone <repo_url>
cd Test_Djanfo_API
```

### 2) Виртуальное окружение

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4) Применение миграций

```bash
python manage.py migrate
```

### 5) Загрузка тестовых данных (опционально)

```bash
python manage.py loaddata fixtures/foods.json
```

### 6) Запуск сервера

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: `http://127.0.0.1:8000/`

## Проверка API

Запрос:

```bash
curl http://127.0.0.1:8000/api/v1/foods/
```

Ожидаемый формат ответа:

```json
[
  {
    "id": 1,
    "name_ru": "Напитки",
    "name_en": null,
    "name_ch": null,
    "order_id": 10,
    "foods": [
      {
        "internal_code": 100,
        "code": 1,
        "name_ru": "Чай",
        "description_ru": "Чай 100 гр",
        "description_en": null,
        "description_ch": null,
        "is_vegan": false,
        "is_special": false,
        "cost": "123.00",
        "additional": [200]
      }
    ]
  }
]
```

## Структура маршрутов

- `config/urls.py` -> подключение `api/v1/`
- `foods/urls.py` -> маршрут `foods/`

Итоговый URL: `http://127.0.0.1:8000/api/v1/foods/`
