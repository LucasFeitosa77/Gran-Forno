from fastapi import APIRouter, Depends, HTTPException

pedidos_router = APIRouter(prefix="/pedidos", tags=["Pedidos"])

@pedidos_router.get("/")
async def root():
    return {"mensagem":"Rota de pedidos"}