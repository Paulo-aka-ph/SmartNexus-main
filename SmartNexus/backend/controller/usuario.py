from fastapi import APIRouter, Depends, HTTPException, Response, status
from postgrest.exceptions import APIError
from database import supabase
from models.usuario import usuarioEntrada, usuarioSaida
from controller.auth import obter_usuario_autenticado


router = APIRouter(
    prefix="/usuario",
    tags=["Usuario"]
)


# CADASTRAR USUÁRIO
import traceback   # no topo do arquivo, junto com os outros imports


@router.post("", response_model=usuarioSaida,
             status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(
    dados: usuarioEntrada,
    auth_user_id: str = Depends(obter_usuario_autenticado)
):
    conteudo = dados.model_dump(mode="json")
    conteudo["auth_user_id"] = auth_user_id
    print("ENVIANDO PARA O SUPABASE:", conteudo)

    try:
        resposta = (
            supabase.table("usuario")
            .insert(conteudo)
            .select("*")
            .execute()
        )
    except Exception as erro:
        traceback.print_exc()
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao cadastrar usuário no Supabase: {erro}",
        )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="O Supabase não retornou o usuário cadastrado.",
        )
    return resposta.data[0]

# LISTAR USUÁRIO DA SESSÃO (não expõe os registros de outras empresas)
@router.get(
    "",
    response_model=list[usuarioSaida]
)
def listar_usuario(auth_user_id: str = Depends(obter_usuario_autenticado)):
    try:
        resposta = (
            supabase.table("usuario")
            .select("*")
            .eq("auth_user_id", auth_user_id)
            .execute()
        )
        return resposta.data or []
    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar o usuário autenticado no Supabase."
        ) from erro


# CONSULTAR UM USUÁRIO PELO ID
@router.get(
    "/{usuario_id}",
    response_model=usuarioSaida
)
def consultar_usuario(usuario_id: int, auth_user_id: str = Depends(obter_usuario_autenticado)):
    try:
        resposta = (
            supabase.table("usuario")
            .select("*")
            .eq("usuario_id", usuario_id)
            .eq("auth_user_id", auth_user_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar usuário no Supabase."
        ) from erro


# ATUALIZAR USUÁRIO
@router.put(
    "/{usuario_id}",
    response_model=usuarioSaida
)
def atualizar_usuario(
    usuario_id: int,
    dados: usuarioEntrada,
    auth_user_id: str = Depends(obter_usuario_autenticado)
):
    try:
        conteudo = dados.model_dump(mode="json")

        resposta = (
            supabase.table("usuario")
            .update(conteudo)
            .eq("usuario_id", usuario_id)
            .eq("auth_user_id", auth_user_id)
            .select("*")
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao atualizar usuário no Supabase."
        ) from erro


# EXCLUIR USUÁRIO
@router.delete(
    "/{usuario_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_usuario(usuario_id: int, auth_user_id: str = Depends(obter_usuario_autenticado)):
    try:
        resposta = (
            supabase.table("usuario")
            .delete()
            .eq("usuario_id", usuario_id)
            .eq("auth_user_id", auth_user_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuário não encontrado."
            )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT
        )

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao excluir usuário no Supabase."
        ) from erro