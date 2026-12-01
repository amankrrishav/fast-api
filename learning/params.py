from fastapi import FastAPI

app = FastAPI()  # app is an instance of the FastAPI class


@app.get("/")
def read_root():
    return {"Message": "Hello World !"}


# fixed path goes above the placeholder path, so "me" isn't caught by {user_id}
@app.get("/users/me")
def user_me():
    return {"user_id": 1}


@app.get("/users/{user_id}")
def get_user_id(user_id: int):
    return {"user_id": user_id}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


# name has no default, so it's a required query param; skip and limit are optional
@app.get("/pr/query")
def query(name: str, skip: int = 0, limit: int = 10):
    return {"name": name, "skip": skip, "limit": limit}
