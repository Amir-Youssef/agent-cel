"""
Testes básicos do agente
"""

import sys
import io
from pathlib import Path

# Configura encoding UTF-8 para Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_imports():
    """Testa se os imports funcionam"""
    try:
        from src.agent.phone_agent import PhoneAgent
        from src.services.search_service import SearchService
        from src.services.llm_service import LLMService
        print("✅ Imports OK")
        return True
    except Exception as e:
        print(f"❌ Erro nos imports: {e}")
        return False


def test_search_service():
    """Testa o serviço de busca"""
    try:
        from src.services.search_service import SearchService

        search = SearchService()
        results = search.search("iPhone 15")

        assert len(results) > 0, "Nenhum resultado retornado"
        assert "title" in results[0], "Formato de resultado inválido"

        print(f"✅ SearchService OK - {len(results)} resultados encontrados")
        return True
    except Exception as e:
        print(f"❌ Erro no SearchService: {e}")
        return False


def test_agent_initialization():
    """Testa inicialização do agente"""
    try:
        import os
        if not os.path.exists(".env"):
            print("⚠️  Arquivo .env não encontrado - pulando teste")
            return True

        from src.agent.phone_agent import PhoneAgent

        agent = PhoneAgent()
        assert agent is not None, "Agente não inicializado"

        print("✅ Agente inicializado com sucesso")
        return True
    except ValueError as e:
        if "API_KEY" in str(e):
            print("⚠️  API key não configurada - pulando teste")
            return True
        print(f"❌ Erro ao inicializar agente: {e}")
        return False
    except Exception as e:
        print(f"❌ Erro ao inicializar agente: {e}")
        print("💡 Verifique se o arquivo .env está configurado")
        return False


def test_simple_question():
    """Testa uma pergunta simples (requer API key válida)"""
    try:
        import os
        if not os.path.exists(".env"):
            print("⚠️  Arquivo .env não encontrado - pulando teste")
            return True

        from src.agent.phone_agent import PhoneAgent

        agent = PhoneAgent()
        result = agent.ask("O que é um smartphone?")

        # Se falhou por erro de autenticação, é porque a API key não está configurada
        if not result["success"] and result.get("error") and "authentication" in result["error"].lower():
            print("⚠️  API key não configurada ou inválida - pulando teste")
            print("💡 Configure ANTHROPIC_API_KEY ou OPENAI_API_KEY no .env para testar")
            return True

        assert result["success"], f"Pergunta falhou: {result.get('error')}"
        assert len(result["answer"]) > 10, "Resposta muito curta"

        print("✅ Pergunta processada com sucesso")
        print(f"📝 Resposta: {result['answer'][:100]}...")
        return True
    except ValueError as e:
        if "API_KEY" in str(e):
            print("⚠️  API key não configurada - pulando teste")
            return True
        print(f"❌ Erro ao processar pergunta: {e}")
        return False
    except Exception as e:
        error_msg = str(e)
        if "authentication" in error_msg.lower() or "401" in error_msg:
            print("⚠️  API key não configurada ou inválida - pulando teste")
            print("💡 Configure ANTHROPIC_API_KEY ou OPENAI_API_KEY no .env")
            return True
        print(f"❌ Erro ao processar pergunta: {e}")
        return False


def run_all_tests():
    """Executa todos os testes"""
    print("=" * 60)
    print("🧪 Executando Testes")
    print("=" * 60 + "\n")

    tests = [
        ("Imports", test_imports),
        ("Search Service", test_search_service),
        ("Agent Initialization", test_agent_initialization),
        ("Simple Question", test_simple_question),
    ]

    results = []
    for name, test_func in tests:
        print(f"\n🔍 Testando: {name}")
        print("-" * 40)
        success = test_func()
        results.append((name, success))
        print()

    # Resumo
    print("=" * 60)
    print("📊 Resumo dos Testes")
    print("=" * 60)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    for name, success in results:
        status = "✅ PASSOU" if success else "❌ FALHOU"
        print(f"{status} - {name}")

    print(f"\n🎯 Total: {passed}/{total} testes passaram")

    if passed == total:
        print("🎉 Todos os testes passaram!")
    else:
        print("⚠️  Alguns testes falharam")

    return passed == total


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
