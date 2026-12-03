import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from postgrest.exceptions import APIError
from fastapi.middleware.cors import CORSMiddleware
from controller.usuario import router as usuario_router
from controller.auth import router as auth_router
from controller.servico import router as servico_router
from controller. plataforma import router as plataforma_router
from controller. ativo_criativo import router as  ativo_criativo_router
from controller.colaborador import router as colaborador_router
from controller.ticket import router as ticket_router
from controller.contato import router as contato_router
from controller.metrica import router as metrica_router
from controller.pagamento import router as pagamento_router
from controller.plano_plataforma import router as plano_plataforma_router
from controller.fatura import router as fatura_router
from controller.plano_servico import router as plano_servico_router
logger = logging.getLogger("uvicorn.error")

app = FastAPI(
    title="SmartNexus - API de usuário",
    description="CRUD com Supabase por HTTPS"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["*"],
    allow_headers=["*"],
)
# Registra as rotas de usuário
#Rotas do serviço
app.include_router(servico_router)

app.include_router(pagamento_router)

app.include_router(plano_servico_router)

app.include_router(fatura_router)

app.include_router(ativo_criativo_router)

app.include_router(metrica_router)

app.include_router(contato_router)

app.include_router(plano_plataforma_router)

app.include_router(ticket_router)

app.include_router(usuario_router)
app.include_router(auth_router)

app.include_router(colaborador_router)

app.include_router(plataforma_router)

@app.exception_handler(APIError)
async def tratar_erro_supabase(request: Request, erro: APIError):
    logger.error("Erro na operação do Supabase: %s", erro)

    return JSONResponse(
        status_code=502,
        content={
            "detail": (
                "O Supabase recusou a operação. "
                "Confira a mensagem no terminal."
            )
        }
    )