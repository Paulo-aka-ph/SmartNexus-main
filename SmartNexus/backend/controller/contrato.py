
from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.contrato import ContratoEntrada, ContratoSaida


router = APIRouter(
    prefix="/contrato",
    tags=["Contrato"]
)


# CADASTRAR CONTRATO
@router.post(
    "",
    response_model=ContratoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_contrato(dados: ContratoEntrada):

    conteudo = dados.model_dump(mode="json")

    try:
        resposta = (
            supabase.table("contrato")
            .insert(conteudo)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=502,
                detail="O Supabase não retornou o contrato cadastrado."
            )

        return resposta.data[0]

    except APIError as erro:
        print("ERRO AO CADASTRAR CONTRATO:", erro)

        raise HTTPException(
            status_code=502,
            detail=f"Erro ao cadastrar contrato no Supabase: {erro}"
        ) from erro


# LISTAR TODOS OS CONTRATOS
@router.get(
    "",
    response_model=list[ContratoSaida]
)
def listar_contratos():

    try:
        resposta = (
            supabase.table("contrato")
            .select("*")
            .order("contrato_id")
            .execute()
        )

        return resposta.data or []

    except APIError as erro:
        print("ERRO AO LISTAR CONTRATOS:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar contratos no Supabase."
        ) from erro


# CONSULTAR CONTRATO POR ID
@router.get(
    "/{contrato_id}",
    response_model=ContratoSaida
)
def consultar_contrato(contrato_id: int):

    try:
        resposta = (
            supabase.table("contrato")
            .select("*")
            .eq("contrato_id", contrato_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Contrato não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        print("ERRO AO CONSULTAR CONTRATO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao consultar contrato no Supabase."
        ) from erro


# ATUALIZAR CONTRATO
@router.put(
    "/{contrato_id}",
    response_model=ContratoSaida
)
def atualizar_contrato(
    contrato_id: int,
    dados: ContratoEntrada
):

    conteudo = dados.model_dump(mode="json")

    try:
        resposta = (
            supabase.table("contrato")
            .update(conteudo)
            .eq("contrato_id", contrato_id)
            .execute()
        )

        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Contrato não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        print("ERRO AO ATUALIZAR CONTRATO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao atualizar contrato no Supabase."
        ) from erro


# EXCLUIR CONTRATO
@router.delete(
    "/{contrato_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_contrato(contrato_id: int):

    try:
        # Verifica se o contrato existe
        consulta = (
            supabase.table("contrato")
            .select("contrato_id")
            .eq("contrato_id", contrato_id)
            .execute()
        )

        if not consulta.data:
            raise HTTPException(
                status_code=404,
                detail="Contrato não encontrado."
            )

        # Exclui o contrato
        supabase.table("contrato") \
            .delete() \
            .eq("contrato_id", contrato_id) \
            .execute()

        return Response(status_code=204)

    except APIError as erro:
        print("ERRO AO EXCLUIR CONTRATO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao excluir contrato no Supabase."
        ) from erro
