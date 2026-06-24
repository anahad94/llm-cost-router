import logging
from typing import Dict
from .models import EndpointInfo, ProviderPricing, Provider, RouterConfig

logger = logging.getLogger(__name__)

# Mocked registry of pricing and constraints
PROVIDER_REGISTRY: Dict[Provider, EndpointInfo] = {
    Provider.OPENAI_GPT_4O_MINI: EndpointInfo(
        name=Provider.OPENAI_GPT_4O_MINI,
        pricing=ProviderPricing(input_cost_per_1k=0.00015, output_cost_per_1k=0.0006),
        max_context_window=128000
    ),
    Provider.ANTHROPIC_CLAUDE_3_HAIKU: EndpointInfo(
        name=Provider.ANTHROPIC_CLAUDE_3_HAIKU,
        pricing=ProviderPricing(input_cost_per_1k=0.00025, output_cost_per_1k=0.00125),
        max_context_window=200000
    ),
    Provider.GROQ_LLAMA_3_8B: EndpointInfo(
        name=Provider.GROQ_LLAMA_3_8B,
        pricing=ProviderPricing(input_cost_per_1k=0.00005, output_cost_per_1k=0.00008),
        max_context_window=8192
    )
}

class LLMRouter:
    def __init__(self, config: RouterConfig):
        self.config = config

    def route(self, prompt: str, estimated_tokens: int) -> EndpointInfo:
        candidates = [self.config.primary] + self.config.fallback
        valid_endpoints = []
        
        for cand in candidates:
            info = PROVIDER_REGISTRY.get(cand)
            if info and info.max_context_window >= estimated_tokens:
                valid_endpoints.append(info)
                
        if not valid_endpoints:
            raise ValueError("No providers can handle a context window of this size.")
            
        if self.config.strategy == "cost_optimized":
            # Sort by lowest estimated cost
            valid_endpoints.sort(key=lambda ep: ep.calculate_cost(estimated_tokens))
            
        selected = valid_endpoints[0]
        logger.info(f"Router selected {selected.name} for {estimated_tokens} tokens.")
        return selected
