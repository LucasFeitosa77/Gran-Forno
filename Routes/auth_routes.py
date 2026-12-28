from fastapi import APIRouter, Depends, HTTPException

auth_router = APIRouter(prefix="/auth", tags=["Autenticação"])

@auth_router.get("/")
async def root():
    return {"mensagem": "Rota de autenticação"}