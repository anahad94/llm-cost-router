# LLM Cost Router

> **A lightweight, deterministic routing engine for multi-provider LLM architectures.**

![Build Status](https://img.shields.io/badge/build-passing-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![PyPI](https://img.shields.io/badge/pypi-v0.1.0-blue?style=flat-square)

---

## 🚨 The Problem: Hardcoded Vendor Lock-In
Hardcoding your application to a single LLM provider guarantees two things: downtime when they experience an outage, and massive bills when you use a frontier model for a trivial classification task. Building dynamic fallback, cost-calculation, and routing logic from scratch across every microservice is tedious and fragile.

## ✨ The Solution: Intelligent Endpoint Routing
`llm-cost-router` is a zero-dependency (beyond Pydantic) routing layer that evaluates your prompt size and task complexity, instantly routing the request to the optimal model based on an explicit configuration strategy.

### Core Capabilities
* **Cost-Optimized Routing:** Calculates precise token estimates before the request fires, routing large-context payloads to cheaper models (e.g., Claude 3 Haiku) and complex reasoning payloads to frontier models (e.g., GPT-4o).
* **Zero-Downtime Fallbacks:** Automatically implements exponential backoff and transparently shifts traffic to secondary providers (e.g., Anthropic -> Groq -> OpenAI) upon 500s or rate limits.
* **Latency Priority:** Routes strictly latency-sensitive tasks to high-speed inference endpoints like Groq.

---

## 🏛️ Architecture Decision Record (ADR)

```mermaid
graph TD
    A[Application Payload] --> B[Token Estimator]
    B --> C{Routing Engine}
    
    C -->|Strategy: Lowest Cost| D[Model Registry Map]
    C -->|Strategy: Lowest Latency| D
    C -->|Strategy: High Reasoning| D
    
    D --> E[Primary Provider API]
    E -->|Timeout / 5xx| F[Fallback Provider API]
    
    classDef core fill:#1e1e1e,stroke:#333,stroke-width:2px,color:#fff;
    class C,D core;
```

### 1. Pre-Flight Token Estimation
Instead of relying on the provider to tell us how many tokens we used *after* we are billed, the router uses a fast heuristic tokenizer (like `tiktoken`) to estimate the prompt size locally. If the payload is 100k tokens, it guarantees it won't route to an endpoint that costs $15/1M tokens if a $0.25/1M token endpoint is available in the fallback chain.

### 2. Pydantic-Driven Configuration
The entire routing strategy is defined in a strongly-typed Pydantic schema, allowing you to load fallback chains dynamically from a database or environment variables without code changes.

---

## 🚀 Quickstart

```bash
# 1. Clone the repository
git clone https://github.com/anahad/llm-cost-router.git
cd llm-cost-router

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the examples
PYTHONPATH=. python examples/basic_routing.py
```

## 💻 Example Usage

```python
from llm_router import LLMRouter, RouterConfig, Provider

# Configure your fallback chain and strategy
router = LLMRouter(config=RouterConfig(
    primary=Provider.ANTHROPIC_CLAUDE_3_HAIKU,
    fallback=[Provider.OPENAI_GPT_4O_MINI, Provider.GROQ_LLAMA_3_8B],
    strategy="cost_optimized"
))

# The router intercepts the payload and selects the best endpoint
optimal_endpoint = router.route(prompt="Summarize this 50-page financial report...", estimated_tokens=45000)

print(f"Routing to: {optimal_endpoint.name}")
# Output: Routing to: ANTHROPIC_CLAUDE_3_HAIKU
```

## 🛣️ Status
**Status:** `v0.1.0 (Alpha)`

This is a standalone tool extracted from production infrastructure at **Persona X** to simplify multi-provider deployments.

## 📄 License
[MIT License](LICENSE)
