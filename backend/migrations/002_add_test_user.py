import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal
from models import User
from auth import hash_password

def run_migration():
    print("🚀 Добавление тестового пользователя...")
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже пользователи
        if db.query(User).count() > 0:
            print("ℹ️ Пользователи уже существуют, пропускаем...")
            db.close()
            return
        
        # Создаем тестового пользователя
        test_user = User(
            username="test",
            email="test@example.com",
            hashed_password=hash_password("test123")
        )
        
        db.add(test_user)
        db.commit()
        
        print("✅ Тестовый пользователь создан!")
        print("   Логин: test")
        print("   Пароль: test123")
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    run_migration()