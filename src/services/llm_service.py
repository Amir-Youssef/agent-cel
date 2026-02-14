"""
Serviço de LLM (Large Language Model)
Suporta Anthropic Claude e OpenAI
"""

from typing import Optional
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from src.utils.config import get_settings


class LLMService:
    """Serviço para interagir com modelos de linguagem"""

    def __init__(self):
        self.settings = get_settings()
        self.llm = self._initialize_llm()

    def _initialize_llm(self):
        """Inicializa o modelo de linguagem baseado nas configurações"""
        if self.settings.model_provider == "anthropic":
            return ChatAnthropic(
                api_key=self.settings.anthropic_api_key,
                model=self.settings.model_name,
                temperature=self.settings.temperature
            )
        elif self.settings.model_provider == "openai":
            return ChatOpenAI(
                api_key=self.settings.openai_api_key,
                model=self.settings.model_name,
                temperature=self.settings.temperature
            )
        else:
            raise ValueError(f"Provedor não suportado: {self.settings.model_provider}")

    def get_system_prompt(self) -> str:
        """Retorna o prompt de sistema para o agente de celulares"""
        return """Você é um assistente especializado em celulares e smartphones.

Suas responsabilidades:
1. Responder dúvidas sobre especificações técnicas de celulares
2. Fazer comparações entre modelos
3. Sugerir celulares baseado em necessidades e orçamento
4. Explicar recursos e tecnologias de smartphones
5. Sempre fornecer informações atualizadas e precisas

Diretrizes:
- Use as informações de busca fornecidas para dar respostas atualizadas
- Seja claro, objetivo e técnico quando necessário
- Cite as fontes quando relevante
- Se não tiver certeza, diga que não sabe
- Sempre responda em português brasileiro
- Organize informações técnicas de forma clara (listas, tabelas quando possível)

Formato de resposta:
- Responda diretamente a pergunta
- Use bullet points para listas
- Inclua especificações técnicas quando relevante
- Mencione prós e contras quando comparar
- Ao final, inclua a seção "Fontes:" com os dois principais sites (URLs completos) de onde as informações foram tiradas
"""

    def generate_response(
        self,
        user_question: str,
        context: Optional[str] = None
    ) -> str:
        """
        Gera uma resposta usando o LLM

        Args:
            user_question: Pergunta do usuário
            context: Contexto adicional (ex: resultados de busca)

        Returns:
            Resposta gerada pelo modelo
        """
        try:
            messages = [
                SystemMessage(content=self.get_system_prompt())
            ]

            # Adiciona contexto se disponível
            if context:
                user_content = f"Contexto da busca:\n{context}\n\nPergunta do usuário: {user_question}"
            else:
                user_content = user_question

            messages.append(HumanMessage(content=user_content))

            response = self.llm.invoke(messages)
            return response.content

        except Exception as e:
            return f"Erro ao gerar resposta: {str(e)}"

    def extract_phone_models(self, text: str) -> list[str]:
        """
        Extrai nomes de modelos de celulares do texto

        Args:
            text: Texto para análise

        Returns:
            Lista de modelos identificados
        """
        prompt = f"""Extraia os nomes de modelos de celulares mencionados no texto abaixo.
Retorne apenas os nomes dos modelos, um por linha, sem numeração.

Texto: {text}

Modelos:"""

        try:
            response = self.llm.invoke([HumanMessage(content=prompt)])
            models = [line.strip() for line in response.content.split('\n') if line.strip()]
            return models
        except:
            return []
