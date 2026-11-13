
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.contato import ContatoEntrada, ContatoSaida


router = APIRouter(
    prefix="/contato",
    tags=["Contato"]
)


# CADASTRAR CONTATO
@router.post(
    "",
    response_model=ContatoSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_contato(dados: ContatoEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("contato")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar o contato."
        )

    return resposta.data[0]


# LISTAR TODOS OS CONTATOS
@router.get(
    "",
    response_model=list[ContatoSaida]
)
def listar_contatos():

    resposta = (
        supabase.table("contato")
        .select("*")
        .order("contato_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR CONTATO POR ID
@router.get(
    "/{contato_id}",
    response_model=ContatoSaida
)
def consultar_contato(contato_id: int):

    resposta = (
        supabase.table("contato")
        .select("*")
        .eq("contato_id", contato_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Contato não encontrado."
        )

    return resposta.data[0]


# ATUALIZAR CONTATO
@router.put(
    "/{contato_id}",
    response_model=ContatoSaida
)
def atualizar_contato(
    contato_id: int,
    dados: ContatoEntrada
):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("contato")
        .update(conteudo)
        .eq("contato_id", contato_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Contato não encontrado."
        )

    return resposta.data[0]


# EXCLUIR CONTATO
@router.delete(
    "/{contato_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_contato(contato_id: int):

    verificacao = (
        supabase.table("contato")
        .select("contato_id")
        .eq("contato_id", contato_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Contato não encontrado."
        )

    (
        supabase.table("contato")
        .delete()
        .eq("contato_id", contato_id)
        .execute()
    )

    return Response(status_code=204)
