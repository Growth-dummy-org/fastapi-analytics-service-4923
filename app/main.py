from fastapi import FastAPI

from . import store
from .models import Analytics

# build variant 5
app = FastAPI(title="Analytics service", version="0.1.5")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/analyticss")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/analyticss")
def create(item: Analytics):
    store.add(item.name)
    return item
