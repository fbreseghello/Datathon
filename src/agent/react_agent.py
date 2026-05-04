"""ReAct-style agent factory with optional LangChain integration."""

from __future__ import annotations

import logging
from typing import Any

from src.agent.rag_pipeline import SimpleRAGPipeline
from src.agent.tools import SimpleTool, build_tools

logger = logging.getLogger(__name__)


class LocalReActAgent:
    """Deterministic local agent for demos and tests without external LLM calls."""

    def __init__(
        self,
        tools: list[SimpleTool] | None = None,
        rag: SimpleRAGPipeline | None = None,
    ) -> None:
        self.tools = tools or build_tools()
        self.rag = rag or SimpleRAGPipeline()
        if len(self.tools) < 3:
            logger.warning("Datathon requires at least 3 tools. Got %d.", len(self.tools))

    def invoke(self, payload: dict[str, str]) -> dict[str, str | list[str]]:
        question = payload.get("input", "")
        answer, contexts = self.rag.answer(question)
        tool_notes = [tool.run(question) for tool in self.tools]
        return {
            "output": answer,
            "contexts": contexts,
            "tool_notes": tool_notes,
        }


def create_datathon_agent(
    tools: list[Any] | None = None,
    model_name: str = "gpt-4o-mini",
    temperature: float = 0.0,
    use_langchain: bool = False,
) -> Any:
    """Create a Datathon ReAct agent.

    Local mode is deterministic. LangChain mode is available when dependencies
    and provider credentials are configured.
    """
    if not use_langchain:
        return LocalReActAgent(tools=tools or build_tools())

    try:
        from langchain.agents import AgentExecutor, create_react_agent
        from langchain.prompts import PromptTemplate
        from langchain_openai import ChatOpenAI
    except ImportError as exc:  # pragma: no cover
        raise RuntimeError("Install the llm extra to enable LangChain mode") from exc

    prompt = PromptTemplate.from_template(
        """Voce e um assistente especializado. Use as ferramentas disponiveis.

Ferramentas: {tools}

Use o formato:
Thought: raciocinio
Action: ferramenta
Action Input: entrada
Observation: resultado
Thought: conclusao
Final Answer: resposta final

Pergunta: {input}
{agent_scratchpad}"""
    )
    llm = ChatOpenAI(model=model_name, temperature=temperature)
    agent = create_react_agent(llm=llm, tools=tools or [], prompt=prompt)
    return AgentExecutor(agent=agent, tools=tools or [], verbose=True, handle_parsing_errors=True)
