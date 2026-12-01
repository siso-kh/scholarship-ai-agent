import asyncio
from app.database import add_scholarship
from app.models import ScholarshipSchema, RequirementChecklist

async def seed():
    sample_scholarship = ScholarshipSchema(
        name="Erassqssqsqssqsq",
        provider_university="European Commission",
        country="Multiple (EU)",
        start_date="2026-10-01",
        deadline="2027-01-15",
        stipend="1400 EUR/month + full tuition waiver",
        requirements=RequirementChecklist(
            english_test=True,
            paper_translation=True,
            recommendation_letters=2,
            motivation_letter=True
        ),
        source_url="https://erasmus-plus.ec.europa.eu"
    )

    created = await add_scholarship(sample_scholarship)
    print(" Successfully inserted seed record into MongoDB!")
    print(f"Record ID: {created['_id']}")

if __name__ == "__main__":
    asyncio.run(seed())