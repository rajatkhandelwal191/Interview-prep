from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()


# Reusable dependency function that validates an incoming X-API-Key header
def verify_api_key(x_api_key: str = Header(...)) -> str:
    if x_api_key != "secret-token":
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key


# Depends() executes verify_api_key before running the route handler
@app.get("/protected")
def protected_route(api_key: str = Depends(verify_api_key)):
    return {"status": "authorized", "key_used": api_key}
    # Time Complexity: O(1) -> Fixed string comparison on header value.
    # Space Complexity: O(1) -> Constant memory per request.