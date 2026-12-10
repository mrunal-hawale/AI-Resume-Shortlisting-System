from sqlalchemy import text
from app.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("Connected to PostgreSQL successfully!")
        print(result.fetchone()[0])

except Exception as e:
    print("Database connection failed!")
    print(e)