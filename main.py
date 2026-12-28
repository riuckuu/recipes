import copy
from fastapi import FastAPI, HTTPException
import uvicorn
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import engine
from models import Recipe, RecipeIngredient

from database import engine

api = FastAPI()

recipes = [
    {
        "id": 0,
        "title": "Оладьи",
        "portions": 1,
        "ingredients":
            [
                {"name": "Мука", "amount": 200, "unit": "г"},
                {"name": "Кефир", "amount": 250, "unit": "мл"},
                {"name": "Яйцо", "amount": 1, "unit": "шт"}
            ]
    },
    {
        "id": 1,
        "title": "Жареная курица",
        "portions": 1,
        "ingredients":
            [
                {"name": "Куриное филе", "amount": 200, "unit": "г"},
                {"name": "Растительное масло", "amount": 10, "unit": "мл"}
            ]
    },
    {
        "id": 2,
        "title": "Омлет",
        "portions": 1,
        "ingredients":
            [
                {"name": "Молоко", "amount": 100, "unit": "мл"},
                {"name": "Яйцо", "amount": 3, "unit": "шт"}
            ]
    }
]


def find_recipe(recipe_id: int) -> dict:
    with Session(engine) as session:
        recipe = session.get(Recipe, recipe_id)
        if recipe is None:
            raise HTTPException(status_code=404, detail="Рецепт не найден")
        query = select(RecipeIngredient).where(RecipeIngredient.recipe_id == recipe_id)
        ingredients = session.scalars(query).all()
        return {
            "id": recipe.id,
            "title": recipe.title,
            "portions": recipe.portions,
            "ingredients":
                [
                    {"name": ing.name, "amount": ing.amount, "unit": ing.unit}
                    for ing in ingredients
                ]
        }


class Ingredient(BaseModel):
    name: str = Field(min_length=1)
    amount: float = Field(gt=0)
    unit: str = Field(min_length=1)


class NewRecipe(BaseModel):
    title: str = Field(min_length=1)
    portions: int = Field(gt=0)
    ingredients: list[Ingredient] = Field(min_length=1)


@api.get("/")
def root():
    return "Скоро будет ещё больше фишек"


@api.get("/recipes")
def get_recipes(title: str | None = None, ingredient: str | None = None):
    with Session(engine) as session:
        all_recipes = session.scalars(select(Recipe)).all()
        result = [find_recipe(r.id) for r in all_recipes]
    if title is not None:
        found = []
        for recipe in result:
            if title.lower() in recipe["title"].lower():
                found.append(recipe)
        result = found
    if ingredient is not None:
        found = []
        for recipe in result:
            for product in recipe["ingredients"]:
                if ingredient.lower() in product["name"].lower():
                    found.append(recipe)
                    break
        result = found
    return result


@api.get("/recipes/{recipe_id}")
def get_recipe_id(recipe_id: int):
    return find_recipe(recipe_id)


@api.get("/recipes/{recipe_id}/scale")
def scale_recipe(recipe_id: int, portions: int):
    if portions <= 0:
        raise HTTPException(status_code=400, detail="Порций должно быть больше нуля")
    found_recipe = find_recipe(recipe_id)
    # полностью независимая копия, чтобы не переписать изначальный рецепт
    result = copy.deepcopy(found_recipe)
    coefficient = portions / found_recipe["portions"]
    for ingredient in result["ingredients"]:
        ingredient["amount"] = coefficient * ingredient["amount"]
    result["portions"] = portions
    return result


@api.post("/recipes")
def add_recipe(new_recipe: NewRecipe):
    with Session(engine) as session:
        recipe = Recipe(title=new_recipe.title, portions=new_recipe.portions)
        session.add(recipe)
        session.flush()

        for ing in new_recipe.ingredients:
            session.add(RecipeIngredient(
                recipe_id=recipe.id,
                name=ing.name,
                amount=ing.amount,
                unit=ing.unit,
            ))

        session.commit()
        new_id = recipe.id

    return find_recipe(new_id)


if __name__ == "__main__":
    uvicorn.run("main:api", reload=True)
