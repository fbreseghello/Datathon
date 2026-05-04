"""Domain tools for the Datathon agent."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class SimpleTool:
    """Small tool abstraction compatible with tests and adaptable to LangChain."""

    name: str
    description: str
    func: Callable[[str], str]

    def run(self, query: str) -> str:
        return str(self.func(query))


def business_metric_tool(query: str) -> str:
    return "Metricas de negocio: tempo de revisao, qualidade da resposta e impacto operacional."


def governance_tool(query: str) -> str:
    return "Governanca: MLflow tags, Model Card, System Card, LGPD, OWASP e approval gate."


def monitoring_tool(query: str) -> str:
    return "Monitoramento: latencia, erros, throughput, drift PSI e alertas."


def build_tools() -> list[SimpleTool]:
    """Return the three required domain tools."""
    return [
        SimpleTool("business_metrics", "Mapeia metricas de negocio.", business_metric_tool),
        SimpleTool("governance_lookup", "Consulta requisitos de governanca.", governance_tool),
        SimpleTool("monitoring_lookup", "Consulta metricas de observabilidade.", monitoring_tool),
    ]
