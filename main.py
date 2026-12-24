from fastapi import FastAPI
import uvicorn

api = FastAPI()

recipes = [
    {"id": 0, "title": "Оладьи", "portions": 1},
    {"id": 1, "title": "Жареная курица", "portions": 1},
    {"id": 2, "title": "Омлет", "portions": 1}
]


@api.get("/api/recipes")
def get_recipes():
    return recipes


if __name__ == "__main__":
    uvicorn.run("main:api", reload=True)
