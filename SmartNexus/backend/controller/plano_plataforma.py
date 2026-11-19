
from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.plano_plataforma import (
    PlanoPlataformaEntrada,
    PlanoPlataformaSaida
)


router = APIRouter(
    prefix="/plano_plataforma",
    tags=["Plano-Plataforma"]
)


# CADASTRAR RELACIONAMENTO
@router.post(
    "",
    response_model=PlanoPlataformaSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_plano_plataforma(dados: PlanoPlataformaEntrada):

    conteudo = dados.model_dump()

    try:
        resposta = (
            supabase.table("plano_plataforma")
            .insert(conteudo)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=502,
                detail="Não foi possível cadastrar o relacionamento."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao cadastrar relacionamento: {erro}"
        ) from erro


# LISTAR RELACIONAMENTOS
@router.get(
    "",
    response_model=list[PlanoPlataformaSaida]
)
def listar_plano_plataforma():

    try:
        resposta = (
            supabase.table("plano_plataforma")
            .select("*")
            .order("plano_id")
            .execute()
        )

        return resposta.data or []

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar relacionamentos: {erro}"
        ) from erro


# CONSULTAR RELACIONAMENTO POR IDS
@router.get(
    "/{plano_id}/{plataforma_id}",
    response_model=PlanoPlataformaSaida
)
def consultar_plano_plataforma(
    plano_id: int,
    plataforma_id: int
):

    try:
        resposta = (
            supabase.table("plano_plataforma")
            .select("*")
            .eq("plano_id", plano_id)
            .eq("plataforma_id", plataforma_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Relacionamento não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar relacionamento: {erro}"
        ) from erro


# ATUALIZAR RELACIONAMENTO
@router.put(
    "/{plano_id}/{plataforma_id}",
    response_model=PlanoPlataformaSaida
)
def atualizar_plano_plataforma(
    plano_id: int,
    plataforma_id: int,
    dados: PlanoPlataformaEntrada
):

    conteudo = dados.model_dump()

    try:
        resposta = (
            supabase.table("plano_plataforma")
            .update(conteudo)
            .eq("plano_id", plano_id)
            .eq("plataforma_id", plataforma_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Relacionamento não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao atualizar relacionamento: {erro}"
        ) from erro


# EXCLUIR RELACIONAMENTO
@router.delete(
    "/{plano_id}/{plataforma_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_plano_plataforma(
    plano_id: int,
    plataforma_id: int
):

    try:
        # Verifica se o relacionamento existe
        consulta = (
            supabase.table("plano_plataforma")
            .select("*")
            .eq("plano_id", plano_id)
            .eq("plataforma_id", plataforma_id)
            .execute()
        )

        if not consulta.data:
            raise HTTPException(
                status_code=404,
                detail="Relacionamento não encontrado."
            )

        # Exclui o relacionamento
        (
            supabase.table("plano_plataforma")
            .delete()
            .eq("plano_id", plano_id)
            .eq("plataforma_id", plataforma_id)
            .execute()
        )

        return Response(status_code=204)

    except APIError as erro:
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao excluir relacionamento: {erro}"
        ) from erro
