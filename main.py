import uuid, time
from datetime import datetime
from fastapi import FastAPI, HTTPException, Response, Cookie, Depends
from models import UserCreate, CommonHeaders
from database import sample_products, find_products
from utils import create_token, verify_token

app = FastAPI(title="Zhak KR2")

@app.post("/create_user")
async def create_user(user: UserCreate):
    return user

@app.get("/products/search")
async def search(keyword: str, category: str = None, limit: int = 10):
    return find_products(keyword, category, limit)

@app.get("/product/{product_id}")
async def get_prod(product_id: int):
    p = next((x for x in sample_products if x["product_id"] == product_id), None)
    if not p: raise HTTPException(status_code=404)
    return p

@app.post("/login")
async def login(response: Response):
    token = create_token(str(uuid.uuid4()))
    response.set_cookie("session_token", token, httponly=True, max_age=300)
    return {"message": "Logged in"}

@app.get("/profile")
async def profile(response: Response, session_token: str = Cookie(None)):
    if not session_token: raise HTTPException(401, "Unauthorized")
    try:
        uid, ts = verify_token(session_token)
        now = int(time.time())
        if 180 <= (now - ts) <= 300: # Продление от 3 до 5 минут [cite: 166]
            response.set_cookie("session_token", create_token(uid), httponly=True, max_age=300)
        return {"user_id": uid}
    except: raise HTTPException(401, "Session expired")

@app.get("/info")
async def info(response: Response, h: CommonHeaders = Depends()):
    response.headers["X-Server-Time"] = datetime.now().isoformat()
    return {"message": "Добро пожаловать!", "headers": h}