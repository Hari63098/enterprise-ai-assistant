# test_connection.py
from database_connection import SessionLocal
from sqlalchemy import text

def test_db_connection():
    try:
        # Create a new session
        db = SessionLocal()
        text_query = text("SELECT 1")
        # Run a simple query (PostgreSQL example)
        result = db.execute(text_query).scalar()
        
        if result == 1:
            print("✅ Database connection successful!")
        else:
            print("⚠️ Database connection test failed.")
    except Exception as e:
        print("❌ Database connection error:", e)
    finally:
        db.close()

# if __name__ == "__main__":
test_db_connection()