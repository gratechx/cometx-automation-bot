from database import Base, engine
import asyncio

async def init_db():
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database initialized successfully!")

if __name__ == "__main__":
    asyncio.run(init_db())
