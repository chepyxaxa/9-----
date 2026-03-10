import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import engine, Base
from models import User

def run_migration():
    print("🚀 Создание таблицы users...")
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Таблица users успешно создана!")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

if __name__ == "__main__":
    run_migration()