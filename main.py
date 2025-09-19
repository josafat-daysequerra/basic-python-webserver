# main.py
from fastapi import FastAPI

# Create the FastAPI application instance
app = FastAPI()

# Define a simple GET endpoint at the root URL "/"
@app.get("/")
def read_root():
    return {"Hello": "World from UV!"}

# Define a GET endpoint with a path parameter
# http://localhost:8000/items/3?query_param=rata
@app.get("/items/{item_id}")
def read_item(item_id: int, query_param: str = None):
    return {"item_id": item_id, "query_param": query_param}

# You can easily add more endpoints here
@app.get("/health")
def health_check():
    return {"status": "OK"}
