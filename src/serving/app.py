"""FastAPI app exposing health, prediction and agent endpoints."""

from __future__ import annotations

import time
from typing import Any, cast

from fastapi import FastAPI, HTTPException, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from pydantic import BaseModel, Field

from src.agent.react_agent import create_datathon_agent
from src.monitoring.metrics import LLM_REQUEST_COUNT, REQUEST_COUNT, REQUEST_LATENCY
from src.security.guardrails import InputGuardrail, OutputGuardrail

app = FastAPI(title="Datathon Fase 5 API", version="0.1.0")
input_guardrail = InputGuardrail()
output_guardrail = OutputGuardrail()
agent = create_datathon_agent()


class PredictRequest(BaseModel):
    features: dict[str, float] = Field(default_factory=dict)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4096)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.post("/predict")
def predict(payload: PredictRequest) -> dict[str, Any]:
    start = time.perf_counter()
    with REQUEST_LATENCY.labels("/predict").time():
        score = sum(payload.features.values()) / max(len(payload.features), 1)
        label = int(score >= 0.5)
        REQUEST_COUNT.labels("/predict", "success").inc()
        return {
            "label": label,
            "score": score,
            "latency_ms": round((time.perf_counter() - start) * 1000, 2),
        }


@app.post("/chat")
def chat(payload: ChatRequest) -> dict[str, Any]:
    valid, reason = input_guardrail.validate(payload.question)
    if not valid:
        REQUEST_COUNT.labels("/chat", "blocked").inc()
        LLM_REQUEST_COUNT.labels("blocked").inc()
        raise HTTPException(status_code=400, detail=reason)

    with REQUEST_LATENCY.labels("/chat").time():
        result = agent.invoke({"input": payload.question})
        result["output"] = output_guardrail.sanitize(str(result["output"]))
        REQUEST_COUNT.labels("/chat", "success").inc()
        LLM_REQUEST_COUNT.labels("success").inc()
        return cast(dict[str, Any], result)
