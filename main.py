"""
API FastAPI para o Agente de Celulares
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
import uvicorn

from src.agent.phone_agent import PhoneAgent
from src.utils.config import get_settings

# Inicialização
settings = get_settings()
app = FastAPI(
    title="API Agente de Celulares",
    description="API para tirar dúvidas sobre celulares usando IA",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Instância global do agente
agent: Optional[PhoneAgent] = None


class QuestionRequest(BaseModel):
    """Modelo de requisição para perguntas"""
    question: str = Field(..., description="Pergunta sobre celulares", min_length=3)


class QuestionResponse(BaseModel):
    """Modelo de resposta para perguntas"""
    question: str
    answer: str
    success: bool
    intermediate_steps: int
    error: Optional[str] = None


@app.on_event("startup")
async def startup_event():
    """Inicializa o agente na inicialização do app"""
    global agent
    try:
        agent = PhoneAgent()
        print("✅ Agente inicializado com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao inicializar agente: {e}")
        print("⚠️  Verifique se as variáveis de ambiente estão configuradas no .env")


@app.get("/")
async def root():
    """Endpoint raiz com informações da API"""
    return {
        "name": "API Agente de Celulares",
        "version": "1.0.0",
        "status": "online",
        "model_provider": settings.model_provider,
        "model_name": settings.model_name,
        "endpoints": {
            "POST /ask": "Fazer uma pergunta sobre celulares",
            "GET /health": "Verificar saúde da API",
            "GET /docs": "Documentação interativa (Swagger)"
        }
    }


@app.get("/health")
async def health_check():
    """Verifica a saúde da API"""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agente não inicializado")
    return {"status": "healthy", "agent": "ready"}


@app.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """
    Faz uma pergunta sobre celulares

    Args:
        request: Requisição com a pergunta

    Returns:
        Resposta do agente com a informação solicitada
    """
    if agent is None:
        raise HTTPException(
            status_code=503,
            detail="Agente não inicializado. Verifique as configurações."
        )

    try:
        result = agent.ask(request.question)
        return QuestionResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar pergunta: {str(e)}"
        )


@app.post("/ask/simple")
async def ask_question_simple(request: QuestionRequest):
    """
    Versão simplificada que retorna apenas a resposta em texto

    Args:
        request: Requisição com a pergunta

    Returns:
        Resposta em texto simples
    """
    if agent is None:
        raise HTTPException(
            status_code=503,
            detail="Agente não inicializado"
        )

    try:
        answer = agent.ask_simple(request.question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro: {str(e)}"
        )


if __name__ == "__main__":
    print("🚀 Iniciando API do Agente de Celulares...")
    print(f"📍 Acesse: http://{settings.api_host}:{settings.api_port}")
    print(f"📚 Documentação: http://{settings.api_host}:{settings.api_port}/docs")

    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level="info"
    )
