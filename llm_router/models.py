from enum import Enum
from pydantic import BaseModel, Field
from typing import List, Optional

class Provider(str, Enum):
    OPENAI_GPT_4O = "openai/gpt-4o"
    OPENAI_GPT_4O_MINI = "openai/gpt-4o-mini"
    ANTHROPIC_CLAUDE_3_5_SONNET = "anthropic/claude-3.5-sonnet"
    ANTHROPIC_CLAUDE_3_HAIKU = "anthropic/claude-3-haiku"
    GROQ_LLAMA_3_8B = "groq/llama3-8b-8192"

class ProviderPricing(BaseModel):
    input_cost_per_1k: float
    output_cost_per_1k: float

class EndpointInfo(BaseModel):
    name: Provider
    pricing: ProviderPricing
    max_context_window: int
    
    def calculate_cost(self, total_tokens: int) -> float:
        # Simplified: assumes 50/50 input/output split for estimation
        return (total_tokens / 1000.0) * ((self.pricing.input_cost_per_1k + self.pricing.output_cost_per_1k) / 2)

class RouterConfig(BaseModel):
    primary: Provider
    fallback: List[Provider] = Field(default_factory=list)
    strategy: str = Field(default="cost_optimized", description="cost_optimized, latency_priority, or reliability")
