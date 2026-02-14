"""
Serviço de busca na internet usando DuckDuckGo
"""

from typing import List, Dict
try:
    from ddgs import DDGS
except ImportError:
    from duckduckgo_search import DDGS
from src.utils.config import get_settings


class SearchService:
    """Serviço para buscar informações sobre celulares na internet"""

    def __init__(self):
        self.settings = get_settings()
        self.ddgs = DDGS()

    def search(self, query: str) -> List[Dict[str, str]]:
        """
        Busca informações na internet

        Args:
            query: Termo de busca

        Returns:
            Lista de resultados com título, snippet e link
        """
        try:
            # Adiciona contexto de celulares à busca
            enhanced_query = f"{query} celular smartphone especificações"

            results = self.ddgs.text(
                enhanced_query,
                max_results=self.settings.max_search_results,
                timelimit=self.settings.search_timelimit
            )

            formatted_results = []
            for result in results:
                formatted_results.append({
                    "title": result.get("title", ""),
                    "snippet": result.get("body", ""),
                    "link": result.get("href", "")
                })

            return formatted_results

        except Exception as e:
            print(f"Erro na busca: {e}")
            return []

    def search_specific_phone(self, phone_model: str) -> List[Dict[str, str]]:
        """
        Busca informações específicas sobre um modelo de celular

        Args:
            phone_model: Modelo do celular (ex: "iPhone 15 Pro")

        Returns:
            Lista de resultados relevantes
        """
        query = f"{phone_model} especificações técnicas review preço"
        return self.search(query)

    def search_comparison(self, phone1: str, phone2: str) -> List[Dict[str, str]]:
        """
        Busca comparações entre dois celulares

        Args:
            phone1: Primeiro celular
            phone2: Segundo celular

        Returns:
            Lista de resultados com comparações
        """
        query = f"{phone1} vs {phone2} comparação diferenças"
        return self.search(query)

    def format_results_for_llm(self, results: List[Dict[str, str]]) -> str:
        """
        Formata os resultados de busca para o LLM processar

        Args:
            results: Lista de resultados da busca

        Returns:
            String formatada com os resultados
        """
        if not results:
            return "Nenhum resultado encontrado."

        formatted = "Informações encontradas na internet (use os dois primeiros resultados como principais fontes para citar na resposta):\n\n"
        for i, result in enumerate(results, 1):
            formatted += f"{i}. {result['title']}\n"
            formatted += f"   {result['snippet']}\n"
            formatted += f"   Fonte: {result['link']}\n\n"

        return formatted
