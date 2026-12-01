from fastapi import FastAPI

app = FastAPI() # variable will be instance of class FastAPI

@app.get("/")
def read_root():
    return {"Message": "Hello World !"}


@app.get("/users/{user_id}")  # path for user_id with a place holder
def get_user_id(user_id: int):
    return {"user_id": user_id}


@app.get("/users/me")
def user_me():
    return {"user_id": 1}

    
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q} 


