from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime

class RequirementChecklist(BaseModel):
    english_test: bool = False       
    paper_translation: bool = False  
    recommendation_letters: int = 0  
    motivation_letter: bool = False 
    gre_gmat: bool = False           

class ScholarshipSchema(BaseModel):
    name: str = Field(..., description="Name of the scholarship")
    provider_university: str = Field(..., description="Offering university or organization")
    country: str = Field(..., description="Country where study takes place")
    start_date: str = Field(..., description="Application open date (YYYY-MM-DD)")
    deadline: str = Field(..., description="Application deadline (YYYY-MM-DD)")
    stipend: Optional[str] = Field(None, description="Monthly stipend or coverage details")
    requirements: RequirementChecklist = Field(default_factory=RequirementChecklist)
    source_url: Optional[str] = Field(None, description="Official scholarship website link")
    is_verified: bool = Field(default=True, description="Verified by system or user")
    added_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        json_schema_extra = {
            "example": {
                "name": "DAAD EPOS Scholarship",
                "provider_university": "DAAD / German Universities",
                "country": "Germany",
                "start_date": "2026-08-01",
                "deadline": "2026-11-30",
                "stipend": "930 EUR/month + insurance + travel allowance",
                "requirements": {
                    "english_test": True,
                    "paper_translation": True,
                    "recommendation_letters": 2,
                    "motivation_letter": True,
                    "gre_gmat": False
                },
                "source_url": "https://www me.daad.de",
                "is_verified": True
            }
        }