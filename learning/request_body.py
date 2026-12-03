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
    buy_below: float | None = None
    risks: str | None = None
    category_id: int | None = None
    status: Status


app = FastAPI()


@app.post("/entries/", status_code=201)
def create_entry(entry: Entry):
    return entry