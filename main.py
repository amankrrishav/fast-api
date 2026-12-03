from enum import StrEnum

from fastapi import FastAPI
from pydantic import BaseModel


class Status(StrEnum):
    watching = "watching"
    researching = "researching"
    bought = "bought"
    avoided = "avoided"


class Entry(BaseModel):
    symbol: str
    thesis: str
    risks: str | None = None
    category_id: int | None = None
    buy_below: float | None = None
    status: Status


class StoredEntry(Entry):
    id: int


next_id = 1
entries_list = []
app = FastAPI(title="Thesis Vault API")


@app.get("/")
def read_root():
    return {"message": "Thesis Vault API"}


# post creates something, that's why it needs a status_code
@app.post("/entries", status_code=201)
def create_entry(entry: Entry):
    global next_id
    data = entry.model_dump()
    stored_entry = StoredEntry(id=next_id, **data)
    entries_list.append(stored_entry)
    next_id += 1
    return stored_entry


# get returns 200 by default
@app.get("/entries")
def get_entries():
    return entries_list