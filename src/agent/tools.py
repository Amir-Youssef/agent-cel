"""
Ferramentas (Tools) para o agente LangChain
"""

from langchain_core.tools import Tool
from langchain_community.tools import DuckDuckGoSearchRun
from src.services.search_service import SearchService


def create_search_tools() -> list[Tool]:
    """
    Cria as ferramentas de busca para o agente

    Returns:
        Lista de ferramentas LangChain
    """
    search_service = SearchService()

    # Ferramenta 1: Busca geral sobre celulares
    def search_phone_info(query: str) -> str:
        """Busca informações gerais sobre celulares na internet"""
        results = search_service.search(query)
        return search_service.format_results_for_llm(results)

    # Ferramenta 2: Busca modelo específico
    def search_specific_phone(phone_model: str) -> str:
        """Busca informações detalhadas sobre um modelo específico de celular"""
        results = search_service.search_specific_phone(phone_model)
        return search_service.format_results_for_llm(results)

    # Ferramenta 3: Comparação entre celulares
    def compare_phones(query: str) -> str:
        """
        Compara dois celulares. Use o formato: 'modelo1 vs modelo2'
        Exemplo: 'iPhone 15 vs Samsung S24'
        """
        try:
            # Tenta extrair os dois modelos
            parts = query.lower().split(' vs ')
            if len(parts) == 2:
                phone1, phone2 = parts[0].strip(), parts[1].strip()
                results = search_service.search_comparison(phone1, phone2)
            else:
                # Se não estiver no formato esperado, faz busca geral
                results = search_service.search(f"{query} comparação")

            return search_service.format_results_for_llm(results)
        except Exception as e:
            return f"Erro ao comparar celulares: {str(e)}"

    # Ferramenta 4: DuckDuckGo direto (backup)
    ddg_search = DuckDuckGoSearchRun()

    tools = [
        Tool(
            name="search_phone_info",
            func=search_phone_info,
            description="""Útil para buscar informações gerais sobre celulares, smartphones,
            especificações, preços, reviews, lançamentos. Use esta ferramenta quando o usuário
            fizer perguntas gerais sobre celulares ou mercado de smartphones."""
        ),
        Tool(
            name="search_specific_phone",
            func=search_specific_phone,
            description="""Útil para buscar informações detalhadas sobre um modelo ESPECÍFICO
            de celular. Use quando o usuário mencionar um modelo específico (ex: iPhone 15,
            Galaxy S24, Xiaomi 13). Entrada deve ser o nome do modelo."""
        ),
        Tool(
            name="compare_phones",
            func=compare_phones,
            description="""Útil para comparar dois celulares diferentes. Use quando o usuário
            quiser saber as diferenças entre dois modelos específicos.
            Formato de entrada: 'modelo1 vs modelo2' ou pergunta sobre comparação."""
        ),
        Tool(
            name="web_search",
            func=ddg_search.run,
            description="""Busca geral na web. Use como última opção se as outras ferramentas
            não forem adequadas para a pergunta."""
        )
    ]

    return tools
