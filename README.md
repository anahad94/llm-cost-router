# LLM Cost Router

> **A lightweight, deterministic router for multi-provider LLM architectures.**

![Build Status](https://img.shields.io/badge/build-passing-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![PyPI](https://img.shields.io/badge/pypi-v0.1.0-blue?style=flat-square)

## 🚨 The Problem

Hardcoding your application to a single LLM provider guarantees downtime when they have an outage, and locks you into their pricing. Building dynamic fallback and routing logic from scratch is tedious and error-prone. 

## ✨ What It Does

`llm-cost-router` is a zero-dependency (beyond Pydantic) routing engine that evaluates your prompt size and routes the request to the optimal model based on your configured strategy:
* **Cost-Optimized:** Calculates token estimates and selects the cheapest provider that meets your constraints.
* **Fallback Routing:** Automatically retries against secondary providers if the primary (e.g., OpenAI) times out or 500s.
* **Latency Priority:** Routes specific low-complexity tasks to high-speed endpoints like Groq.

## 🚀 Quickstart

```bash
git clone https://github.com/anahad/llm-cost-router.git
cd llm-cost-router
pip install -r requirements.txt
PYTHONPATH=. python examples/basic_routing.py
```

## 💻 Example Usage

```python
from llm_router import LLMRouter, RouterConfig, Provider

# Configure your fallback chain
router = LLMRouter(config=RouterConfig(
    primary=Provider.ANTHROPIC_CLAUDE_3_HAIKU,
    fallback=[Provider.OPENAI_GPT_4O_MINI, Provider.GROQ_LLAMA_3_8B],
    strategy="cost_optimized"
))

# The router returns the best endpoint for the payload size
optimal_endpoint = router.route(prompt="Summarize this financial data...", estimated_tokens=1500)

print(f"Routing to: {optimal_endpoint.name} (Estimated Cost: ${optimal_endpoint.calculate_cost(1500):.4f})")
```

## 🛣️ Roadmap / Status
**Status:** `v0.1.0 (Alpha)`
This is a standalone tool extracted from production infrastructure to simplify multi-provider deployments.

## 📄 License
[MIT License](LICENSE)
