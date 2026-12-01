import asyncio
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from app.config import settings

# The exact active list returned by your API fetch
MODELS_TO_TEST = [
    "stealth/space-bunny-alpha",
    "nex-agi/nex-n2.5-mini:free",
    "nex-agi/nex-n2.5-pro:free",
    "inclusionai/ling-3.0-flash-sante:free",
    "inclusionai/ling-3.0-flash-fin:free",
    "qwen/qwen3.8-27b:free",
    "dots-studio/dots-3-note-preview:free",
    "liquid/lfm-2.5-2.6b:free",
    "nvidia/nemotron-3.5-lightning:free",
    "thinkingmachines/inkling-small:free",
    "poolside/laguna-s-2.1:free",
    "thinkingmachines/inkling:free",
    "poolside/laguna-xs-2.1:free",
    "cohere/north-mini-code:free",
    "z-ai/glm-5.2:free",
    "nvidia/nemotron-3.5-content-safety:free",
    "nvidia/nemotron-3-ultra-550b-a55b:free",
    "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
    "google/gemma-4-26b-a4b-it:free",
    "google/gemma-4-31b-it:free",
    "google/lyria-3-pro-preview",
    "google/lyria-3-clip-preview",
    "nvidia/nemotron-3-super-120b-a12b:free"
]

async def check_model_availability(model_name: str, delay: float):
    """Hits an individual active endpoint to verify routing status."""
    # Stagger execution starts to smooth out traffic spikes
    await asyncio.sleep(delay)
    
    llm = ChatOpenAI(
        model=model_name,
        api_key=settings.OPENROUTER_API_KEY,
        base_url=settings.OPENROUTER_BASE_URL,
        temperature=0.0,   # Set to 0 for rapid ping execution consistency
        max_retries=0,     # Stop LangChain from spinning inside infinite retry loops
        default_headers={
            "HTTP-Referer": "http://localhost:3000",
            "X-Title": settings.PROJECT_NAME
        }
    )
    
    try:
        response = await llm.ainvoke([
            HumanMessage(content="Ping")
        ])
        print(f"✅ {model_name:<55} -> ONLINE")
    except Exception as e:
        error_msg = str(e)
        if "403" in error_msg or "401" in error_msg:
            print(f"❌ {model_name:<55} -> Auth/Token Limit Error")
        elif "429" in error_msg:
            print(f"⚠️ {model_name:<55} -> Busy (Rate Limited / Try Later)")
        else:
            print(f"❌ {model_name:<55} -> Down ({error_msg[:40]}...)")

async def main():
    print(f"🚀 Pinging {len(MODELS_TO_TEST)} active free tier endpoints simultaneously...\n")
    
    tasks = [check_model_availability(model, idx * 0.6) for idx, model in enumerate(MODELS_TO_TEST)]
    
    await asyncio.gather(*tasks)
    print("\n🏁 Sweep verification complete.")

if __name__ == "__main__":
    asyncio.run(main())
