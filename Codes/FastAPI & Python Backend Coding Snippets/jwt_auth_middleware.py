from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

app = FastAPI()
security = HTTPBearer()  # Extracts "Authorization: Bearer <token>" header automatically


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    # In production, decode & verify JWT using `PyJWT` or `python-jose` (e.g. jwt.decode(token, SECRET, algorithms=["HS256"])).
    token = credentials.credentials
    if token != "valid-secret-token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )
    return {"user_id": 101, "role": "admin"}


@app.get("/profile")
def read_profile(current_user: dict = Depends(get_current_user)):
    # `current_user` is injected automatically after token verification passes.
    return {"message": "Authenticated!", "user": current_user}
