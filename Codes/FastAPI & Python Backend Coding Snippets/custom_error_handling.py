from fastapi import FastAPI, HTTPException

app = FastAPI()

# Simulated in-memory database keyed by item_id
ITEMS_DB = {1: "Laptop", 2: "Keyboard"}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    # Raise 404 HTTPException if key does not exist in dictionary
    if item_id not in ITEMS_DB:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return {"item_id": item_id, "name": ITEMS_DB[item_id]}
    # Time Complexity: O(1) -> Hash map key lookup in ITEMS_DB takes O(1) average time.
    # Space Complexity: O(1) -> No extra memory allocated per request.