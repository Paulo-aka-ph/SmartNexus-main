
from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.plano import PlanoEntrada, PlanoSaida


# Cria o grupo de rotas dos planos
router = APIRouter(
    prefix="/plano",
    tags=["Plano"]
)


# 1. CREATE - CADASTRAR UM PLANO

@router.post(
    "",
    response_model=PlanoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_plano(dados: PlanoEntrada):

    conteudo = dados.model_dump(mode="json")

    try:
        resposta = supabase.table("plano").insert(conteudo).execute()

        if not resposta.data:
            raise HTTPException(
                status_code=502,
                detail="O Supabase não retornou o plano cadastrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail="Erro ao cadastrar plano no Supabase."
        ) from erro


# 2. READ - LISTAR TODOS OS PLANOS

@router.get(
    "",
    response_model=list[PlanoSaida]
)
def listar_planos():

    try:
        resposta = (
            supabase.table("plano")
            .select("*")
            .order("id_plano")
            .execute()
        )

        return resposta.data or []

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar os planos no Supabase."
        ) from erro


# 3. READ - CONSULTAR UM PLANO PELO ID

@router.get(
    "/{plano_id}",
    response_model=PlanoSaida
)
def consultar_plano(plano_id: int):

    try:
        resposta = (
            supabase.table("plano")
            .select("*")
            .eq("id_plano", plano_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Plano não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar o plano no Supabase."
        ) from erro


# 4. UPDATE - ATUALIZAR UM PLANO

@router.put(
    "/{plano_id}",
    response_model=PlanoSaida
)
def atualizar_plano(plano_id: int, dados: PlanoEntrada):

    conteudo = dados.model_dump(mode="json")

    try:
        resposta = (
            supabase.table("plano")
            .update(conteudo)
            .eq("id_plano", plano_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Plano não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail="Erro ao atualizar o plano no Supabase."
        ) from erro


# 5. DELETE - EXCLUIR UM PLANO

@router.delete(
    "/{plano_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_plano(plano_id: int):

    try:
        resposta = (
            supabase.table("plano")
            .delete()
            .eq("id_plano", plano_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Plano não encontrado."
            )

        return Response(status_code=204)

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail="Erro ao excluir o plano no Supabase."
        ) from erro
