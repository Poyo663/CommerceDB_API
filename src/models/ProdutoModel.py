from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sqlalchemy import Connection, text
from .ComercioModel import ComercioTableModel

from ..utils.db import connection_established
from ..utils.hash import hashkey

class Produto(BaseModel):
    id: int
    nome: str = Field(
            ...,
            min_length=2,
            max_length=255,
            description='Nome do produto',
            examples=['Pastel de frango com catupiry', 'Parafuso pequeno']
        )
    preco: float = Field(
            ...,
            gt=0,
            description='Preço do produto',
            examples=[9.99, 5]
        )

class ProdutoRequestModel(BaseModel):
    api_key: str = Field(
            ...,
            min_length=10,
            max_length=255,
            description='Chave de API fornecida pela API',
            examples=['inv_admin_dLLvsZHFILBQ3IoD23_Y5R1nQZ41LEI9f-bvVBdJtf0']
        )
    produtos: list[Produto] = Field(
            ...,
            min_length=0,
            description='Lista de produtos a se adicionar',
            examples=[[{ 'nome': 'Pastel de frango com catupiry', 'preco': 9.99 }, { 'nome': 'Parafuso pequeno', 'preco': 5}]]
        )

class ProdutoDeleteRequestModel(BaseModel):
    api_key: str
    id: int

class ProdutoTableModel():
    def __init__(self, produto: ProdutoRequestModel) -> None:
        self.api_key = produto.api_key
        self.produtos = produto.produtos

    @staticmethod
    @connection_established
    def fetch_all(api_key: str, conn: Connection) -> list[Produto]:
        comercio_id = ComercioTableModel.get_id(api_key)

        produtos = conn.execute(
            text("""
                SELECT p.id, p.nome_item, p.preco
                FROM Produto AS p
                INNER JOIN Comercio AS c
                    ON c.id = p.id_comercio
                WHERE c.id = :id_comercio
                AND c.ativo = 1
            """),
            {"id_comercio": comercio_id}
        ).all()

        res = []

        for p in produtos:
            res.append(
                Produto(
                    id=p[0],
                    nome=p[1],
                    preco=p[2]
                )
            )

        return res

    @staticmethod
    @connection_established
    def delete_produto(id: int, conn: Connection) -> Produto:
        result = conn.execute(
                text(
                    """
                    DELETE FROM Produto
                    WHERE id = :id
                    RETURNING nome_item, preco
                    """
            ), { "id": id }
        ).first()
        conn.commit()
        return Produto(id=id, nome=result[0], preco=result[1])

    
    @connection_established
    def build(self, conn: Connection) -> list[Produto]:
        commerceId = ComercioTableModel.get_id(self.api_key)

        prodObjs = []

        for prod in self.produtos:
            prodObjs.append({
                "id_comercio": commerceId,
                "nome_item": prod.nome,
                "preco": prod.preco
            })

        if prodObjs:
            conn.execute(
                text("""
                    INSERT INTO Produto (
                        id_comercio,
                        nome_item,
                        preco
                    )
                    VALUES (
                        :id_comercio,
                        :nome_item,
                        :preco
                    )
                """),
                prodObjs
            )

            conn.commit()

        return self.produtos
