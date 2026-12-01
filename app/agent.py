import json
import os
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from app.database import scholarships_collection,add_scholarship
from models import ScholarshipSchema, RequirementChecklist
from app.config import settings



llm = ChatOpenAI(
                model="nemotron-3.5-lightning-free",
                api_key = settings.NARA_API_KEY,
                base_url= settings.NARA_BASE_URL,
                temperature=0
                )

vision_llm = ChatOpenAI(
    model="ling-3.0-flash-vl-free",
    api_key = settings.NARA_API_KEY,
    base_url= settings.NARA_BASE_URL,                
    temperature=0
)


