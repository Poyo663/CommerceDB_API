from fastapi import APIRouter, HTTPException, status

from src.models.ComercioModel import ComercioTableModel
from src.models.VendaModel import VendaEditRequestModel, VendaRequestModel, VendaResponseModel, VendaTableModel

router = APIRouter()

@router.post(
    '/',
    status_code=status.HTTP_200_OK,
    response_model=VendaRequestModel,
    summary='Registra nova venda em comércio com comercio_apikey',
    tags=['Venda'],
    responses={
        200: {
            'description': 'A venda que foi registrada',
            'content': {
                'application/json': {
                    'example': { "id_item": 14, "id_cliente": 12345, "status": "Pendente" }
                    }
                }
            }
        }
)
def create_venda(vendaData: VendaRequestModel) -> VendaRequestModel:
    vendaTableInfo = VendaTableModel(vendaData)
    return vendaTableInfo.build()

@router.get('/{apikey}')
def get_vendas(apikey: str) -> list[VendaResponseModel]:
    return VendaTableModel.fetch_all(apikey)

@router.put('/')
def change_venda_status(vendaData: VendaEditRequestModel):
    if ComercioTableModel.check_api_key(vendaData.api_key):
        VendaTableModel.change_status(vendaData.id, vendaData.new_status)
        return 'Ok'
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API Key inválida ou comércio desativado"
        )
