from fastapi import FastAPI
import uvicorn

api = FastAPI()

recipes = [
    {
        "id": 0,
        "title": "Оладьи",
        "portions": 1,
        "ingredients":
            [
                {"name": "Мука", "amount": 200, "uint": "г"},
                {"name": "Кефир", "amount": 250, "uint": "мл"},
                {"name": "Яйцо", "amount": 1, "uint": "шт"}
            ]
    },
    {
        "id": 1,
        "title": "Жареная курица",
        "portions": 1,
        "ingredients":
            [
                {"name": "Куриное филе", "amount": 200, "uint": "г"},
                {"name": "Растительное масло", "amount": 10, "uint": "мл"}
            ]
    },
    {
        "id": 2,
        "title": "Омлет",
        "portions": 1,
        "ingredients":
            [
                {"name": "Молоко", "amount": 100, "uint": "мл"},
                {"name": "Яйцо", "amount": 3, "uint": "шт"}
            ]
    }
]


@api.get("/")
def root():
    return "Hello brooooo"


@api.get("/api/recipes")
def get_recipes():
    return recipes


if __name__ == "__main__":
    uvicorn.run("main:api", reload=True)
