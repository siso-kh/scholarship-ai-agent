from fastapi import FastAPI
from app.config import settings
from app.database import fetch_all_scholarships

app = FastAPI(title=settings.PROJECT_NAME)

@app.get("/")
async def root():
    return {"message": "Welcome to the Scholarship AI Agent API"}

@app.get("/scholarships")
async def get_scholarship():
    return await fetch_all_scholarships()