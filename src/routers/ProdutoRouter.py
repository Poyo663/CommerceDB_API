from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    Header,
    Path,
    status
)

from ..utils.bulkhead import produtosGuard

from ..models.ProdutoModel import (
    Produto,
    ProdutoConsultaModel,
    ProdutoRequestModel,
    ProdutoTableModel
)

router = APIRouter(dependencies=[Depends(produtosGuard)])

@router.get(
    '/{api_key}',
    status_code=status.HTTP_200_OK,
    response_model=list[ProdutoConsultaModel],
    summary='Lista todos os produtos registrados a um comércio',
    tags=['Produto'],
    responses={
        200: {
            'description': 'A lista de produtos do comércio',
            'content': {
                'application/json': {
                    'example': [{ 'nome': 'Pastel de frango com catupiry', 'preco': 9.99 }, { 'nome': 'Parafuso pequeno', 'preco': 5}]
                    }
                }
        }
    }
)
def get_produtos(
        api_key: Annotated[ 
                str,
                Path(
                    description='A sua chave de API',
                    examples=['inv_admin_dLLvsZHFILBQ3IoD23_Y5R1nQZ41LEI9f-bvVBdJtf0']
            )
    ]
) -> list[ProdutoConsultaModel]:
    return ProdutoTableModel.fetch_all(api_key)

@router.post(
    '/new', 
    status_code=status.HTTP_201_CREATED,
    response_model=list[Produto],
    summary='Registre novos produtos para o comércio',
    tags=['Produto'],
    responses={
        201: {
            'description': 'A lista de produtos adicionados',
            'content': {
                'application/json': {
                    'example': [{ 'nome': 'Pastel de frango com catupiry', 'preco': 9.99 }, { 'nome': 'Parafuso pequeno', 'preco': 5}]
                    }
                }
        }
    }
)
def create_produto(prod_data: ProdutoRequestModel) -> list[Produto]:
    obj = ProdutoTableModel(prod_data)
    return obj.build()

@router.delete(
    "/{produto_id}",
    status_code=status.HTTP_200_OK,
    summary="Excluir produto de um comércio",
    tags=["Produto"]
)
def deletar_produto(
    produto_id: Annotated[
        int,
        Path(
            gt=0,
            description="ID do produto a ser excluído"
        )
    ],
    api_key: Annotated[
        str,
        Header(
            alias="X-API-Key",
            min_length=10,
            max_length=255,
            description="Chave de API do comércio"
        )
    ]
):
    return ProdutoTableModel.deletar_produto(
        api_key,
        produto_id=produto_id
    )
