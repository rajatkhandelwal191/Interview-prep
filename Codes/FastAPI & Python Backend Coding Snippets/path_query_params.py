from fastapi import FastAPI

app = FastAPI()


# item_id is parsed as an int from the URL path; q is an optional query string (?q=...)
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    response = {"item_id": item_id}
    if q:
        response["query"] = q
    return response
    # Time Complexity: O(1) -> Direct dictionary construction from parsed parameters.
    # Space Complexity: O(1) -> Constant memory for response dictionary.