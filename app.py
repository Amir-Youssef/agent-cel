"""
Interface Web Streamlit para o Agente de Celulares
"""

import streamlit as st
from datetime import datetime
import sys
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).parent))

from src.agent.phone_agent import PhoneAgent
from src.utils.config import get_settings


# Configuração da página
st.set_page_config(
    page_title="Agente de Celulares IA",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado moderno
st.markdown("""
<style>
    /* Importar Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Estilos globais */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }

    /* Container principal com fundo branco */
    .main > div {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 20px 60px rgba(0,0,0,0.15);
    }

    /* Hero section */
    .hero-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        animation: fadeIn 0.6s ease-in;
    }

    .hero-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }

    .hero-subtitle {
        color: rgba(255,255,255,0.9);
        font-size: 1.1rem;
        font-weight: 400;
    }

    /* Cards de status */
    .status-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.25);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    .status-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.35);
    }

    .status-card-label {
        font-size: 0.9rem;
        opacity: 0.9;
        margin-bottom: 0.5rem;
    }

    .status-card-value {
        font-size: 1.5rem;
        font-weight: 700;
    }

    /* Alert customizado */
    .success-alert {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 1.2rem 1.5rem;
        border-radius: 12px;
        margin: 1.5rem 0;
        box-shadow: 0 6px 20px rgba(17, 153, 142, 0.25);
        font-weight: 500;
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }

    /* Quick prompts */
    .quick-prompt {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 0.8rem 1.2rem;
        border-radius: 25px;
        margin: 0.5rem;
        display: inline-block;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 0.9rem;
        font-weight: 500;
        box-shadow: 0 4px 15px rgba(245, 87, 108, 0.25);
    }

    .quick-prompt:hover {
        transform: translateY(-3px) scale(1.05);
        box-shadow: 0 8px 25px rgba(245, 87, 108, 0.4);
    }

    /* Sidebar customizada */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 1rem;
    }

    [data-testid="stSidebar"] h2 {
        color: white;
        font-weight: 600;
        margin-top: 1rem;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] li {
        color: rgba(255,255,255,0.95);
    }

    [data-testid="stSidebar"] .stButton button {
        background: white;
        color: #667eea;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }

    [data-testid="stSidebar"] .stButton button:hover {
        background: #764ba2;
        color: white;
        transform: scale(1.05);
    }

    /* Chat messages */
    .stChatMessage {
        background: white;
        border-radius: 15px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        transition: transform 0.2s ease;
    }

    .stChatMessage:hover {
        transform: translateX(5px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.12);
    }

    /* Mensagem do usuário */
    [data-testid="stChatMessageContent"][class*="user"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        padding: 1rem;
    }

    /* Mensagem do assistente */
    [data-testid="stChatMessageContent"][class*="assistant"] {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 15px;
        padding: 1rem;
    }

    /* Avatar do chat */
    .stChatMessage [data-testid="chatAvatarIcon-user"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    .stChatMessage [data-testid="chatAvatarIcon-assistant"] {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
    }

    /* Input de chat */
    .stChatInputContainer {
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.2);
    }

    /* Métricas */
    [data-testid="stMetricValue"] {
        color: #667eea;
        font-weight: 700;
    }

    /* Dividers */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 2rem 0;
    }

    /* Animações */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-30px); }
        to { opacity: 1; transform: translateX(0); }
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #667eea;
        font-size: 0.9rem;
        margin-top: 3rem;
        border-top: 2px solid rgba(102, 126, 234, 0.1);
    }

    /* Expander customizado */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
        border-radius: 10px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_agent():
    """Inicializa o agente (cached)"""
    try:
        return PhoneAgent()
    except Exception as e:
        st.error(f"Erro ao inicializar agente: {e}")
        st.info("Verifique se o arquivo .env está configurado corretamente")
        return None


def main():
    """Função principal da aplicação"""

    # Hero Section com design moderno
    st.markdown("""
    <div class="hero-section">
        <h1 class="hero-title">📱 Agente Inteligente de Celulares</h1>
        <p class="hero-subtitle">Tire suas dúvidas sobre smartphones com IA avançada + busca na internet em tempo real</p>
    </div>
    """, unsafe_allow_html=True)

    # Status cards modernos
    settings = get_settings()
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="status-card">
            <div class="status-card-label">🤖 Modelo IA</div>
            <div class="status-card-value">{settings.model_provider.upper()}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="status-card">
            <div class="status-card-label">🔍 Busca Web</div>
            <div class="status-card-value">DuckDuckGo</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="status-card">
            <div class="status-card-label">🧠 Framework</div>
            <div class="status-card-value">LangChain</div>
        </div>
        """, unsafe_allow_html=True)

    # Sidebar modernizada
    with st.sidebar:
        st.header("ℹ️ Sobre o Agente")
        st.markdown("""
        **Tecnologias utilizadas:**

        🤖 **IA Avançada**
        - Modelos Claude/GPT de última geração

        🔍 **Busca Inteligente**
        - DuckDuckGo em tempo real
        - Resultados atualizados

        🧠 **LangChain ReAct**
        - Raciocínio passo a passo
        - Escolha inteligente de ferramentas
        """)

        st.divider()

        # Configurações
        st.header("⚙️ Configurações")
        show_steps = st.checkbox("🔬 Mostrar etapas de raciocínio", value=False)

        st.divider()

        # Estatísticas da sessão
        st.header("📊 Estatísticas")
        if "chat_history" in st.session_state:
            num_questions = len([msg for msg in st.session_state.chat_history if msg["role"] == "user"])
            st.metric("💬 Perguntas feitas", num_questions)
        else:
            st.metric("💬 Perguntas feitas", 0)

        if st.button("🗑️ Limpar histórico"):
            st.session_state.chat_history = []
            st.rerun()

    # Inicializa o histórico do chat
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Inicializa o agente
    agent = initialize_agent()

    if agent is None:
        st.error("⚠️ Agente não inicializado. Configure o arquivo .env")
        st.code("""
# Crie um arquivo .env na raiz do projeto:
ANTHROPIC_API_KEY=sua_chave_aqui
MODEL_PROVIDER=anthropic
MODEL_NAME=claude-3-5-sonnet-20241022
        """)
        return

    # Alert de sucesso moderno
    st.markdown("""
    <div class="success-alert">
        <span style="font-size: 1.5rem;">✅</span>
        <span>Agente pronto para responder! Faça sua pergunta abaixo.</span>
    </div>
    """, unsafe_allow_html=True)

    # Quick Prompts - Perguntas rápidas
    st.markdown("### 💡 Perguntas Sugeridas")
    st.markdown("*Clique em uma pergunta para começar:*")

    quick_prompts = [
        "Qual o melhor celular custo-benefício em 2026?",
        "Compare iPhone 15 vs Samsung Galaxy S24",
        "Quais as especificações do Xiaomi 14 Ultra?",
        "Vale a pena comprar um iPhone usado?",
        "Melhores celulares para jogos em 2026",
        "Celulares com melhor câmera atualmente"
    ]

    cols = st.columns(3)
    for idx, prompt in enumerate(quick_prompts):
        with cols[idx % 3]:
            if st.button(f"💬 {prompt}", key=f"quick_{idx}", use_container_width=True):
                # Define o prompt selecionado e marca para processar
                st.session_state.selected_prompt = prompt
                st.session_state.process_prompt = True
                st.rerun()

    # Área de chat
    st.divider()

    # Título da área de chat
    if st.session_state.chat_history:
        st.markdown("### 💬 Histórico de Conversas")

    # Container de chat com scroll
    chat_container = st.container()

    with chat_container:
        # Exibe histórico
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                if "metadata" in message and show_steps:
                    with st.expander("🔍 Ver etapas de raciocínio"):
                        st.json(message["metadata"])

    # Input do usuário (com suporte a quick prompts)
    prompt = None

    # Verifica se há um quick prompt selecionado para processar
    if "process_prompt" in st.session_state and st.session_state.process_prompt:
        if "selected_prompt" in st.session_state and st.session_state.selected_prompt:
            prompt = st.session_state.selected_prompt
            st.session_state.selected_prompt = None
            st.session_state.process_prompt = False
    else:
        prompt = st.chat_input("💬 Digite sua pergunta sobre celulares...")

    if prompt:
        # Adiciona mensagem do usuário
        st.session_state.chat_history.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().isoformat()
        })

        # Exibe mensagem do usuário
        with st.chat_message("user"):
            st.markdown(prompt)

        # Processa com o agente
        with st.chat_message("assistant"):
            with st.spinner("🤔 Pensando e buscando informações..."):
                try:
                    result = agent.ask(prompt)

                    if result["success"]:
                        st.markdown(result["answer"])

                        # Adiciona resposta ao histórico
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": result["answer"],
                            "timestamp": datetime.now().isoformat(),
                            "metadata": {
                                "steps": result["intermediate_steps"],
                                "success": result["success"]
                            }
                        })

                        if show_steps:
                            st.info(f"✅ Resposta gerada usando {result['intermediate_steps']} etapas de raciocínio")
                    else:
                        error_msg = f"Desculpe, ocorreu um erro: {result.get('error', 'Erro desconhecido')}"
                        st.error(error_msg)
                        st.session_state.chat_history.append({
                            "role": "assistant",
                            "content": error_msg,
                            "timestamp": datetime.now().isoformat()
                        })

                except Exception as e:
                    error_msg = f"Erro ao processar: {str(e)}"
                    st.error(error_msg)
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": error_msg,
                        "timestamp": datetime.now().isoformat()
                    })

        # Força atualização da interface após resposta
        st.rerun()

    # Footer moderno
    st.markdown("""
    <div class="footer">
        <p style="font-size: 1.1rem; font-weight: 600; margin-bottom: 0.5rem;">
            Desenvolvido com ❤️ usando
        </p>
        <p style="color: #667eea;">
            🦜 LangChain • ⚡ FastAPI • 🎈 Streamlit • 🤖 Claude AI
        </p>
        <p style="font-size: 0.8rem; color: #999; margin-top: 1rem;">
            Agente Inteligente © 2026 • Busca em tempo real
        </p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
