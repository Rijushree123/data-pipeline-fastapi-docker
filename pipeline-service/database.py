import time
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL")

engine = None

# Retry connection
for i in range(15):
    try:
        print("Trying to connect to DB...")
        engine = create_engine(DATABASE_URL)
        connection = engine.connect()
        print("✅ Connected to DB")
        connection.close()
        break
    except Exception as e:
        print("❌ DB not ready, retrying in 2 sec...")
        time.sleep(2)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()