from fastapi import FastAPI, HTTPException, Depends, Form
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import uvicorn

from database import get_db, engine
from models import User
from auth import hash_password, verify_password
from pydantic import BaseModel

# Упрощенные Pydantic модели (без EmailStr)
class UserCreate(BaseModel):
    username: str
    email: str  # Просто строка, не EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    message: Optional[str] = None
    
    class Config:
        from_attributes = True

app = FastAPI(title="Auth App", version="1.0.0")

# CORS настройки
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Auth API",
        "endpoints": {
            "register": "POST /api/register",
            "login": "POST /api/login"
        },
        "docs": "/docs"
    }

@app.post("/api/register", response_model=UserResponse)
async def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    # Проверка уникальности username
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    # Проверка уникальности email
    existing_email = db.query(User).filter(User.email == email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Хэширование пароля
    hashed = hash_password(password)
    
    # Создание пользователя
    new_user = User(
        username=username,
        email=email,
        hashed_password=hashed
    )
    
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        return UserResponse(
            id=new_user.id,
            username=new_user.username,
            email=new_user.email,
            message="Registration successful"
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.post("/api/login", response_model=UserResponse)
async def login(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    # Поиск пользователя
    user = db.query(User).filter(User.username == username).first()
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    # Проверка пароля
    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    return UserResponse(
        id=user.id,
        username=user.username,
        email=user.email,
        message="Login successful"
    )

@app.get("/api/user/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at
    }

if __name__ == "__main__":
    print("🚀 Запуск сервера авторизации...")
    print("📡 Адрес: http://127.0.0.1:8000")
    print("📚 Документация: http://127.0.0.1:8000/docs")
    print("-" * 50)
    
    uvicorn.run(
        "app:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )