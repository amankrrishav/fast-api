from fastapi import FastAPI

app = FastAPI(title="Thesis Vault API")


@app.get("/")
def read_root():
    return {"message": "Thesis Vault API"}