from fastapi import FastAPI

app = FastAPI(
    title = "AI Office API",
    description="API de gerenciamento de agentes de inteligencia artificial",
    version="0.1.0"
)

@app.get("/")
def home():
    return{
        "projetct": "AI Office",
        "message": "Bem-vindo ao nosso escritório de Inteligencia Artificial",
        "status": "online"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy",
        "service": "AI office API"
    }

@app.get("/agents")
def list_agents():
    agents = [{
        "id": 1,
        "name": "Agente pesquisador",
        "role": "Pesquisa e coleta de informações",
        "status": "available"
    },

    {
        "id": 2,
        "name": "Agente Financeiro",
        "role": "Análise de dados financeiros",
        "status": "available"
    },

    {
        "id": 3,
        "name": "Agente programador",
        "role": "Desenvolvedor de software",
        "status": "available"
    }
]

@app.get("/office")
def office_check():
    return{
        "name": "AI office",
        "total_departaments": 3,
        "status": "operational",
        "message": "Olá bem-vindo ao AI office!"
    }