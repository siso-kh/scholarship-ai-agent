import asyncio
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from app.config import settings

# List of all model IDs exactly matching your provider's dashboard
MODELS_TO_TEST = [
    "agnes-2.5-flash",
    "laguna-s-2.1",
    "ling-3.0-flash-fin-free",
    "ling-3.0-flash-sante-free",
    "ling-3.0-flash-vl-free",
    "nemotron-3-super-free",
    "nemotron-3-ultra-free",
    "nemotron-3.5-lightning-free",
    "nex-n2.5-pro"
]

async def test_single_model(model_name: str):
    """Initializes and runs a standard connection test for a specific model."""
    llm = ChatOpenAI(
        model=model_name,
        api_key=settings.NARA_API_KEY,
        base_url=settings.NARA_BASE_URL,
        temperature=0.7,
        max_retries=1
    )
    
    try:
        # A universal handshake text message that works for both Text and Vision models
        response = await llm.ainvoke([
            HumanMessage(content="Respond with just the single word 'ONLINE'.")
        ])
        result = response.content.strip()
        print(f"✅ {model_name:<30} -> Status: {result}")
    except Exception as e:
        # Catch errors such as 404 (model removed/renamed) or 401 (auth issue)
        print(f"❌ {model_name:<30} -> Failed: {str(e)[:60]}...")

async def main():
    print("🚀 Starting bulk model connectivity tests across all provider endpoints...\n")
    
    # Generate test tasks for all models in the list
    tasks = [test_single_model(model) for model in MODELS_TO_TEST]
    
    # Run all tests concurrently to save time
    await asyncio.gather(*tasks)
    
    print("\n🏁 Bulk tests completed.")

if __name__ == "__main__":
    asyncio.run(main())
