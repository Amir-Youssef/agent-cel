# 📱 Agente Inteligente de Celulares

Assistente IA que responde dúvidas sobre celulares pesquisando na internet em tempo real.

## 💡 Idealização

O agente foi pensado para ser um **auxiliar na compra de celulares**, focando apenas nesse nicho. Ele foi planejado para:

- **Tirar dúvidas** do usuário sobre modelos, especificações e comparações.
- **Testar comandos do Claude**, como o MCP de navegação, em um contexto controlado.
- **Receber a pergunta do usuário**, pesquisar na internet e devolver uma resposta com os pontos solicitados.

Ou seja: pergunta → busca na web → resposta contextualizada com o que foi pedido.

## 🚀 Início Rápido

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar API Key
```bash
cp .env.example .env
# Edite .env e adicione sua chave:
ANTHROPIC_API_KEY=sk-ant-api03-sua_chave_aqui
```

### 3. Executar

```bash
# Interface Web (Recomendado)
streamlit run app.py
# Acesse: http://localhost:8501

# API REST
python main.py
# Acesse: http://localhost:8000/docs

```

## 📚 Arquitetura

### Fluxo do agente

```
Pergunta do usuário → PhoneAgent → Loop ReAct (Thought → Action → Observation)
                                        ↓
                              [Ferramentas: busca geral, modelo específico, comparação]
                                        ↓
                              LLM processa e decide próxima ação ou resposta final
                                        ↓
                              Resposta com os pontos pedidos
```

### Funções do agente

O agente dispõe de **quatro ferramentas** que escolhe automaticamente conforme a pergunta:

| Função | Uso |
|--------|-----|
| **search_phone_info** | Busca informações gerais sobre celulares: especificações, preços, reviews, lançamentos e mercado de smartphones. |
| **search_specific_phone** | Busca detalhes de um **modelo específico** (ex.: iPhone 15, Galaxy S24, Xiaomi 13). |
| **compare_phones** | Compara dois modelos. Espera formato *"modelo1 vs modelo2"* (ex.: iPhone 15 vs Samsung S24). |
| **web_search** | Busca geral na web; usada como fallback quando as outras ferramentas não se encaixam. |

O LLM decide qual ferramenta chamar em cada passo do loop ReAct e pode usar mais de uma na mesma conversa.

### Stack Tecnológica
- **LangChain** - Framework de agentes IA (padrão ReAct)
- **Anthropic Claude / OpenAI** - Modelos de linguagem
- **DuckDuckGo (ddgs)** - Busca na internet
- **FastAPI** - API REST moderna
- **Streamlit** - Interface web interativa

### Estrutura
```
├── src/
│   ├── agent/          # Agente ReAct com ferramentas
│   ├── services/       # LLM e busca web
│   └── utils/          # Configurações
├── main.py             # API FastAPI
├── app.py              # Interface Streamlit
└── tests/              # Testes automatizados
```

## ⚙️ Configuração

Arquivo `.env`:
```bash
# Provedor (anthropic ou openai)
MODEL_PROVIDER=anthropic
ANTHROPIC_API_KEY=sua_chave

# Modelo
MODEL_NAME=claude-3-5-sonnet-20241022

# Comportamento
MAX_ITERATIONS=5        # Profundidade do agente (3-10)
TEMPERATURE=0.7         # Criatividade (0.0-1.0)
MAX_SEARCH_RESULTS=5    # Resultados por busca
```

## 🔮 Melhorias futuras

- **Memória**: manter histórico ou preferências do usuário entre conversas para respostas mais personalizadas.
- **Verificação de links**: priorizar apenas fontes confiáveis ou validar links antes de usar nas respostas.
- **Base de links oficiais**: manter uma base só com sites de fabricantes oficiais (Samsung, Apple, Xiaomi, etc.) para consultas mais seguras e precisas.

**Desenvolvido com LangChain, FastAPI e Streamlit** 🚀
