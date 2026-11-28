from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import ComercioRouter, ProdutoRouter, UsuarioRouter, VendaRouter

app = FastAPI(
        title='CommerceDB API',
        version='0.8.0',
        summary='Registre vendas e produtos do seu comércio',
        description='REST API para gerenciar vendas e produtos do seu comércio',
        contact={}
)

app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"]
)

app.include_router(ComercioRouter.router, prefix="/comercio")
app.include_router(ProdutoRouter.router, prefix="/produto")
app.include_router(UsuarioRouter.router, prefix="/usuario")
app.include_router(VendaRouter.router, prefix="/venda")
