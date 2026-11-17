
from fastapi import APIRouter, HTTPException, status
from postgrest.exceptions import APIError

from database import supabase
from models.status_historico import (
    StatusHistoricoEntrada,
    StatusHistoricoSaida
)


router = APIRouter(
    prefix="/status_historico",
    tags=["Histórico de Status"]
)


# CADASTRAR HISTÓRICO DE STATUS
@router.post(
    "",
    response_model=StatusHistoricoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_status_historico(dados: StatusHistoricoEntrada):

    conteudo = dados.model_dump(
        mode="json",
        exclude_none=True
    )

    try:
        resposta = (
            supabase.table("status_historico")
            .insert(conteudo)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=502,
                detail="O Supabase não retornou o histórico cadastrado."
            )

        return resposta.data[0]

    except APIError as erro:
        print("ERRO AO CADASTRAR HISTÓRICO:", erro)

        raise HTTPException(
            status_code=502,
            detail=f"Erro ao cadastrar histórico no Supabase: {erro}"
        ) from erro


# LISTAR TODOS OS HISTÓRICOS
@router.get(
    "",
    response_model=list[StatusHistoricoSaida]
)
def listar_status_historicos():

    try:
        resposta = (
            supabase.table("status_historico")
            .select("*")
            .order("status_id", desc=True)
            .execute()
        )

        return resposta.data or []

    except APIError as erro:
        print("ERRO AO LISTAR HISTÓRICOS:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar históricos no Supabase."
        ) from erro


# CONSULTAR HISTÓRICO PELO ID
@router.get(
    "/{status_id}",
    response_model=StatusHistoricoSaida
)
def consultar_status_historico(status_id: int):

    try:
        resposta = (
            supabase.table("status_historico")
            .select("*")
            .eq("status_id", status_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Histórico de status não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        print("ERRO AO CONSULTAR HISTÓRICO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar histórico no Supabase."
        ) from erro


# LISTAR HISTÓRICO DE UM CONTRATO
@router.get(
    "/contrato/{contrato_id}",
    response_model=list[StatusHistoricoSaida]
)
def listar_historico_contrato(contrato_id: int):

    try:
        resposta = (
            supabase.table("status_historico")
            .select("*")
            .eq("contrato_id", contrato_id)
            .order("status_id", desc=True)
            .execute()
        )

        return resposta.data or []

    except APIError as erro:
        print("ERRO AO CONSULTAR HISTÓRICO DO CONTRATO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar histórico do contrato no Supabase."
        ) from erro
