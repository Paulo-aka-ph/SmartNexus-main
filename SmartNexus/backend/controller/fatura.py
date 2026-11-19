
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.fatura import FaturaEntrada, FaturaAtualizacao


router = APIRouter(
    prefix="/fatura",
    tags=["Fatura"]
)


# CADASTRAR FATURA
@router.post(
    "",
    status_code=status.HTTP_201_CREATED
)
def cadastrar_fatura(dados: FaturaEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("fatura")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar a fatura."
        )

    return resposta.data[0]


# LISTAR TODAS AS FATURAS
@router.get("")
def listar_faturas():

    resposta = (
        supabase.table("fatura")
        .select("*")
        .order("fatura_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR FATURA POR ID
@router.get("/{fatura_id}")
def consultar_fatura(fatura_id: int):

    resposta = (
        supabase.table("fatura")
        .select("*")
        .eq("fatura_id", fatura_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Fatura não encontrada."
        )

    return resposta.data[0]


# ATUALIZAR FATURA
@router.put("/{fatura_id}")
def atualizar_fatura(
    fatura_id: int,
    dados: FaturaAtualizacao
):

    conteudo = dados.model_dump(
        mode="json",
        exclude_unset=True
    )

    if not conteudo:
        raise HTTPException(
            status_code=400,
            detail="Informe pelo menos um campo para atualizar."
        )

    resposta = (
        supabase.table("fatura")
        .update(conteudo)
        .eq("fatura_id", fatura_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Fatura não encontrada."
        )

    return resposta.data[0]


# EXCLUIR FATURA
@router.delete(
    "/{fatura_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_fatura(fatura_id: int):

    verificacao = (
        supabase.table("fatura")
        .select("fatura_id")
        .eq("fatura_id", fatura_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Fatura não encontrada."
        )

    (
        supabase.table("fatura")
        .delete()
        .eq("fatura_id", fatura_id)
        .execute()
    )

    return Response(status_code=204)
