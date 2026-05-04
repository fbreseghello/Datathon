"""Prometheus metrics for API serving."""

from __future__ import annotations

from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter("datathon_api_requests_total", "Total API requests", ["endpoint", "status"])
REQUEST_LATENCY = Histogram("datathon_api_latency_seconds", "API latency", ["endpoint"])
LLM_REQUEST_COUNT = Counter("datathon_llm_requests_total", "Total LLM/agent requests", ["status"])
