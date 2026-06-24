import logging
from llm_router import LLMRouter, RouterConfig, Provider

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def main():
    config = RouterConfig(
        primary=Provider.ANTHROPIC_CLAUDE_3_HAIKU,
        fallback=[Provider.OPENAI_GPT_4O_MINI, Provider.GROQ_LLAMA_3_8B],
        strategy="cost_optimized"
    )
    
    router = LLMRouter(config=config)
    
    print("--- Small Task (500 tokens) ---")
    ep1 = router.route("Hello world", estimated_tokens=500)
    print(f"Routed to: {ep1.name.value} | Est. Cost: ${ep1.calculate_cost(500):.6f}")
    
    print("\n--- Massive Task (100,000 tokens) ---")
    # Groq drops out due to context window limits
    ep2 = router.route("Analyze this entire codebase...", estimated_tokens=100000)
    print(f"Routed to: {ep2.name.value} | Est. Cost: ${ep2.calculate_cost(100000):.6f}")

if __name__ == "__main__":
    main()
