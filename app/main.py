from fastapi import FastAPI
from app.routers import items, categories,groups,users

app = FastAPI()

app.include_router(items.router,prefix="/items", tags=["Items"])
app.include_router(categories.router,prefix="/categories", tags=["Categories"])
app.include_router(groups.router,prefix="/groups", tags=["Groups"])
app.include_router(users.router,prefix="/users", tags=["Users"])

@app.get("/")
def home():
    return {"message": "Welcome to Inventory Management API"}
