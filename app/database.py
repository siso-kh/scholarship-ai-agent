import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from app.models import ScholarshipSchema
from app.config import settings


client = AsyncIOMotorClient(settings.MONGODB_URI)
db = client.scholarship_db
scholarships_collection = db.get_collection("scholarships")

async def add_scholarship(scholarship_data: ScholarshipSchema) -> dict:
    scholarship_dict = scholarship_data.model_dump()
    result = await scholarships_collection.insert_one(scholarship_dict)
    scholarship_dict["_id"] = str(result.inserted_id)
    return scholarship_dict

async def fetch_all_scholarships() -> list:
    scholarships = []
    async for scholarship in scholarships_collection.find():
        scholarship["_id"] = str(scholarship["_id"])
        scholarships.append(scholarship)
    return scholarships

async def search_scholarships_by_country(country: str) -> list:
    scholarships = []
    async for scholarship in scholarships_collection.find({"country": {"$regex": country, "$options": "i"}}):
        scholarship["_id"] = str(scholarship["_id"])
        scholarships.append(scholarship)
    return scholarships