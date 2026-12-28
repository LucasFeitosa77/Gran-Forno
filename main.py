from fastapi import FastAPI
from Routes.auth_routes import auth_router
from Routes.pedidos_routes import pedidos_router


app = FastAPI(title="StockFlow", version="1.0.0")

app.include_router(auth_router)
app.include_router(pedidos_router)





@app.get("/")
async def root():
    return {"mensagem":"Olá! Bem vindo ao Gran-Forno"}