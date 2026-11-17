
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.pagamento import PagamentoEntrada, PagamentoSaida


router = APIRouter(
    prefix="/pagamento",
    tags=["Pagamento"]
)


# CADASTRAR PAGAMENTO
@router.post(
    "",
    response_model=PagamentoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_pagamento(dados: PagamentoEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("pagamento")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar o pagamento."
        )

    return resposta.data[0]


# LISTAR TODOS OS PAGAMENTOS
@router.get(
    "",
    response_model=list[PagamentoSaida]
)
def listar_pagamentos():

    resposta = (
        supabase.table("pagamento")
        .select("*")
        .order("pagamento_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR PAGAMENTO POR ID
@router.get(
    "/{pagamento_id}",
    response_model=PagamentoSaida
)
def consultar_pagamento(pagamento_id: int):

    resposta = (
        supabase.table("pagamento")
        .select("*")
        .eq("pagamento_id", pagamento_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Pagamento não encontrado."
        )

    return resposta.data[0]


# ATUALIZAR PAGAMENTO
@router.put(
    "/{pagamento_id}",
    response_model=PagamentoSaida
)
def atualizar_pagamento(
    pagamento_id: int,
    dados: PagamentoEntrada
):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("pagamento")
        .update(conteudo)
        .eq("pagamento_id", pagamento_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Pagamento não encontrado."
        )

    return resposta.data[0]


# EXCLUIR PAGAMENTO
@router.delete(
    "/{pagamento_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_pagamento(pagamento_id: int):

    verificacao = (
        supabase.table("pagamento")
        .select("pagamento_id")
        .eq("pagamento_id", pagamento_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Pagamento não encontrado."
        )

    (
        supabase.table("pagamento")
        .delete()
        .eq("pagamento_id", pagamento_id)
        .execute()
    )

    return Response(status_code=204)
