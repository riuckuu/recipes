from sqlalchemy.orm import Session
from database import engine
from models import Recipe, RecipeIngredient
from main import recipes

with Session(engine) as session:
    for item in recipes:
        recipe = Recipe(title=item["title"], portions=item["portions"])
        session.add(recipe)
        session.flush()

        for ing in item["ingredients"]:
            session.add(RecipeIngredient(
                recipe_id=recipe.id,
                name=ing["name"],
                amount=ing["amount"],
                unit=ing["unit"],
            ))

    session.commit()
