from fastapi import APIRouter, HTTPException, status

from src.models.UsuarioModel import (
    UsuarioRequestModel,
    UsuarioResponseModel,
    UsuarioTableModel,
    UsuarioLoginModel
)

router = APIRouter()

@router.post('/get')
def get_usuario(userData: UsuarioRequestModel) -> UsuarioResponseModel:
    obj = UsuarioTableModel(userData)
    user = obj.fetch_user()
    return user

@router.post('/new')
def create_usuario(userData: UsuarioRequestModel):
    obj = UsuarioTableModel(userData)
    obj.build()
    return 200

@router.post(
    "/login",
    response_model=UsuarioResponseModel,
    status_code=status.HTTP_200_OK,
    summary="Autenticar usuário",
    tags=["Usuario"]
)
def login_usuario(dados: UsuarioLoginModel):

    usuario = UsuarioRequestModel(
        email=dados.email,
        senha=dados.senha
    )

    obj = UsuarioTableModel(usuario)

    try:
        return obj.fetch_user()

    except HTTPException as erro:
        if erro.status_code == 404:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="E-mail ou senha incorretos"
            ) from erro

        raise
