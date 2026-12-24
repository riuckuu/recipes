# Recipes API

> Проект в разработке.

Бэкенд сервиса рецептов на FastAPI, который в будущем может стать основой сайта или приложения.

## Что умеет
- Показывает список рецептов;
- Ищет их по названию и ингредиенту; 
- Пересчитывает ингредиенты на нужное число порций.

## Как запустить

```
git clone https://github.com/riuckuu/recipes.git
cd recipes
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Документация: http://127.0.0.1:8000/docs

## Эндпоинты

| Метод | Путь | Что делает |
|---|---|---|
| GET | /recipes | Список рецептов, поиск через ?title= и ?ingredient= |
| GET | / | Главная страница |
| GET | /recipes/{recipe_id} | Один из рецептов по id |
| GET | /recipes/{recipe_id}/scale | Перерасчёт ингредиентов под порцию через ?portions= |

## Планы
- Добавление и сохранение своих рецептов (`POST /recipes`);
- Хранение данных в PostgreSQL через SQLAlchemy;
- Расчёт КБЖУ;
- Замены ингредиентов и расчёт стоимости.