
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.plano_servico import PlanoServicoEntrada


router = APIRouter(
    prefix="/plano-servico",
    tags=["Plano Serviço"]
)


# CADASTRAR RELACIONAMENTO ENTRE PLANO E SERVIÇO
@router.post("", status_code=status.HTTP_201_CREATED)
def cadastrar_plano_servico(dados: PlanoServicoEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase
        .table("plano_servico")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar o relacionamento."
        )

    return resposta.data[0]


# LISTAR TODOS OS RELACIONAMENTOS
@router.get("")
def listar_plano_servico():

    resposta = (
        supabase
        .table("plano_servico")
        .select("*")
        .order("plano_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR SERVIÇOS DE UM PLANO
@router.get("/{plano_id}")
def consultar_servicos_plano(plano_id: int):

    resposta = (
        supabase
        .table("plano_servico")
        .select("*")
        .eq("plano_id", plano_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Nenhum serviço encontrado para este plano."
        )

    return resposta.data


# EXCLUIR RELACIONAMENTO ENTRE PLANO E SERVIÇO
@router.delete(
    "/{plano_id}/{servico_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_plano_servico(plano_id: int, servico_id: int):

    verificacao = (
        supabase
        .table("plano_servico")
        .select("*")
        .eq("plano_id", plano_id)
        .eq("servico_id", servico_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Relacionamento entre plano e serviço não encontrado."
        )

    (
        supabase
        .table("plano_servico")
        .delete()
        .eq("plano_id", plano_id)
        .eq("servico_id", servico_id)
        .execute()
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
