from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)  # Добавлена длина
    email = Column(String(100), unique=True, index=True, nullable=False)    # Добавлена длина
    hashed_password = Column(String(200), nullable=False)                   # Увеличена длина
    created_at = Column(DateTime, default=datetime.utcnow)