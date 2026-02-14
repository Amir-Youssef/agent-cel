"""
Agente principal para responder dúvidas sobre celulares
"""

from typing import Dict, Any

try:
    from langchain_classic.agents import AgentExecutor, create_react_agent
except ImportError:
    from langchain.agents import AgentExecutor, create_react_agent

from langchain_core.prompts import PromptTemplate
from src.services.llm_service import LLMService
from src.agent.tools import create_search_tools
from src.utils.config import get_settings


class PhoneAgent:
    """Agente inteligente especializado em celulares"""

    def __init__(self):
        self.settings = get_settings()
        self.llm_service = LLMService()
        self.tools = create_search_tools()
        self.agent_executor = self._create_agent()

    def _create_agent(self) -> AgentExecutor:
        """Cria o agente ReAct com LangChain"""

        # Template do prompt ReAct
        template = """Você é um assistente especializado em celulares e smartphones.

Você tem acesso às seguintes ferramentas:

{tools}

Use o seguinte formato:

Question: a pergunta do usuário
Thought: você deve sempre pensar sobre o que fazer
Action: a ação a tomar, deve ser uma de [{tool_names}]
Action Input: a entrada para a ação
Observation: o resultado da ação
... (este Thought/Action/Action Input/Observation pode repetir N vezes)
Thought: Agora sei a resposta final
Final Answer: a resposta final para a pergunta original em português

Diretrizes importantes:
- SEMPRE responda em português brasileiro
- Use as ferramentas para buscar informações atualizadas
- Seja específico e técnico ao falar de especificações
- Organize informações em listas quando apropriado
- Ao final da sua resposta, inclua SEMPRE a seção "Fontes:" com os DOIS principais sites de onde você tirou as informações (URLs completos dos dois primeiros resultados que usou). Exemplo: Fontes: 1) https://... 2) https://...
- Se não souber, diga que não sabe

Comece!

Question: {input}
Thought: {agent_scratchpad}"""

        prompt = PromptTemplate.from_template(template)

        # Cria o agente ReAct
        agent = create_react_agent(
            llm=self.llm_service.llm,
            tools=self.tools,
            prompt=prompt
        )

        # Cria o executor do agente
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=self.settings.max_iterations,
            handle_parsing_errors=True,
            return_intermediate_steps=True
        )

        return agent_executor

    def ask(self, question: str) -> Dict[str, Any]:
        """
        Faz uma pergunta ao agente

        Args:
            question: Pergunta sobre celulares

        Returns:
            Dicionário com a resposta e metadados
        """
        try:
            result = self.agent_executor.invoke({"input": question})

            return {
                "question": question,
                "answer": result["output"],
                "success": True,
                "intermediate_steps": len(result.get("intermediate_steps", [])),
                "error": None
            }

        except Exception as e:
            return {
                "question": question,
                "answer": f"Desculpe, ocorreu um erro ao processar sua pergunta.",
                "success": False,
                "intermediate_steps": 0,
                "error": str(e)
            }

    def ask_simple(self, question: str) -> str:
        """
        Versão simplificada que retorna apenas a resposta

        Args:
            question: Pergunta sobre celulares

        Returns:
            Resposta em texto
        """
        result = self.ask(question)
        return result["answer"]
