
from fastapi import FastAPI
from api.rotas import router

app = FastAPI(
    title="API CEASA Tianguá",
    description="API de consulta aos preços de hortaliças do boletim CEASA Tianguá.",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api/v1",
    tags=["Boletim"]
)
