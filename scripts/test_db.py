import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

async def test_connection():
    if not settings.MONGODB_URI:
        print("❌ Error: MONGODB_URI is not set in your .env file.")
        return

    print("Connecting to MongoDB Atlas...")
    try:
        client = AsyncIOMotorClient(settings.MONGODB_URI)
        await client.admin.command('ping')
        print(" Successfully connected to MongoDB Atlas!")
        db_names = await client.list_database_names()
        print(f"Accessible Databases: {db_names}")
    except Exception as e:
        print("❌ Connection failed:")
        print(e)

if __name__ == "__main__":
    asyncio.run(test_connection())