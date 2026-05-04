"""Tests for agent and RAG behavior."""

from __future__ import annotations

from src.agent.react_agent import create_datathon_agent
from src.agent.tools import build_tools


def test_agent_has_three_tools():
    assert len(build_tools()) >= 3


def test_agent_answers_with_context():
    agent = create_datathon_agent()
    result = agent.invoke({"input": "Quais metricas operacionais monitorar?"})
    assert result["output"]
    assert result["contexts"]
