
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.metrica import MetricaEntrada, MetricaSaida


router = APIRouter(
    prefix="/metrica",
    tags=["Métrica"]
)


# CADASTRAR MÉTRICA
@router.post(
    "",
    response_model=MetricaSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_metrica(dados: MetricaEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("metrica")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar a métrica."
        )

    return resposta.data[0]


# LISTAR TODAS AS MÉTRICAS
@router.get(
    "",
    response_model=list[MetricaSaida]
)
def listar_metricas():

    resposta = (
        supabase.table("metrica")
        .select("*")
        .order("metrica_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR MÉTRICA POR ID
@router.get(
    "/{metrica_id}",
    response_model=MetricaSaida
)
def consultar_metrica(metrica_id: int):

    resposta = (
        supabase.table("metrica")
        .select("*")
        .eq("metrica_id", metrica_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Métrica não encontrada."
        )

    return resposta.data[0]


# ATUALIZAR MÉTRICA
@router.put(
    "/{metrica_id}",
    response_model=MetricaSaida
)
def atualizar_metrica(
    metrica_id: int,
    dados: MetricaEntrada
):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("metrica")
        .update(conteudo)
        .eq("metrica_id", metrica_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Métrica não encontrada."
        )

    return resposta.data[0]


# EXCLUIR MÉTRICA
@router.delete(
    "/{metrica_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_metrica(metrica_id: int):

    verificacao = (
        supabase.table("metrica")
        .select("metrica_id")
        .eq("metrica_id", metrica_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Métrica não encontrada."
        )

    (
        supabase.table("metrica")
        .delete()
        .eq("metrica_id", metrica_id)
        .execute()
    )

    return Response(status_code=204)
