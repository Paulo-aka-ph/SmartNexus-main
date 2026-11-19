
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.ativo_criativo import (
    AtivoCriativoEntrada,
    AtivoCriativoSaida
)

router = APIRouter(
    prefix="/ativocriativo",
    tags=["Ativo Criativo"]
)


# CADASTRAR ATIVO CRIATIVO
@router.post(
    "",
    response_model=AtivoCriativoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_ativo_criativo(dados: AtivoCriativoEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("ativo_criativo")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar o ativo criativo."
        )

    return resposta.data[0]


# LISTAR TODOS OS ATIVOS CRIATIVOS
@router.get(
    "",
    response_model=list[AtivoCriativoSaida]
)
def listar_ativos_criativos():

    resposta = (
        supabase.table("ativo_criativo")
        .select("*")
        .order("ativo_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR ATIVO CRIATIVO POR ID
@router.get(
    "/{ativo_id}",
    response_model=AtivoCriativoSaida
)
def consultar_ativo_criativo(ativo_id: int):

    resposta = (
        supabase.table("ativo_criativo")
        .select("*")
        .eq("ativo_id", ativo_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Ativo criativo não encontrado."
        )

    return resposta.data[0]


# ATUALIZAR ATIVO CRIATIVO
@router.put(
    "/{ativo_id}",
    response_model=AtivoCriativoSaida
)
def atualizar_ativo_criativo(
    ativo_id: int,
    dados: AtivoCriativoEntrada
):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("ativo_criativo")
        .update(conteudo)
        .eq("ativo_id", ativo_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Ativo criativo não encontrado."
        )

    return resposta.data[0]


# EXCLUIR ATIVO CRIATIVO
@router.delete(
    "/{ativo_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_ativo_criativo(ativo_id: int):

    # Verifica se o ativo existe
    verificacao = (
        supabase.table("ativo_criativo")
        .select("ativo_id")
        .eq("ativo_id", ativo_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Ativo criativo não encontrado."
        )

    # Exclui o ativo
    supabase.table("ativo_criativo") \
        .delete() \
        .eq("ativo_id", ativo_id) \
        .execute()

    return Response(status_code=204)
