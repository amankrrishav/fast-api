from enum import StrEnum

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
def query(name: str, skip: int = 0, limit: int = 10, short: bool = False):
    return {"name": name, "skip": skip, "limit": limit, "short": short}

#Enum 
class StatusName(StrEnum):
    watching = "watching"
    researching = "researching"
    bought = "bought"
    avoided = "avoided"

@app.get("/status/{status_name}")
def get_status(status_name: StatusName):
    if status_name is StatusName.watching:
        return {"status_name": status_name, "message": "He is watching."}
        
    if status_name is StatusName.researching:
        return {"status_name": status_name, "message": "Ongoing Research."}

    if status_name.value == "bought":
        return {"status_name": status_name, "message": "Bought Already ."}
    
    if status_name is StatusName.avoided:    
        return {"status_name": status_name, "message": "avoided."}    

#path converter 
#    
@app.get("/file/{file_path:path}")
def get_path(file_path : str):
    return {"file_name": file_path} 


# mix path and query

@app.get("/practice/{category_id}/entries")
def list_category_entries(category_id: int, status: StatusName | None = None, skip: int = 0, limit: int = 10, q: str | None = None):
    return {"category_id": category_id, "status": status, "skip": skip, "limit": limit, "q": q}