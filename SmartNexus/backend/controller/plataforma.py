
from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.plataforma import plataformaEntrada, plataformaSaida


# Cria o grupo de rotas das plataformas.
# Todas as rotas começarão com /plataforma.
router = APIRouter(
    prefix="/plataforma",
    tags=["Plataforma"]
)


# ==================================================
# 1. CREATE - CADASTRAR UMA PLATAFORMA


@router.post(
    "",
    response_model=plataformaSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_plataforma(dados: plataformaEntrada):

    # Transforma os dados recebidos em um dicionário.
    conteudo = dados.model_dump()

    try:
        # Envia os dados para a tabela plataforma no Supabase.
        resposta = (
            supabase.table("plataforma")
            .insert(conteudo)
            .execute()
        )

        # Verifica se o banco retornou a plataforma cadastrada.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="O Supabase não retornou a plataforma cadastrada."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao cadastrar plataforma no Supabase."
        ) from erro


# ==================================================
# 2. READ - LISTAR TODAS AS PLATAFORMAS


@router.get(
    "",
    response_model=list[plataformaSaida]
)
def listar_plataformas():

    try:
        resposta = (
            supabase.table("plataforma")
            .select("*")
            .order("id_plataforma")
            .execute()
        )

        # Retorna todas as plataformas encontradas.
        return resposta.data or []

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar as plataformas no Supabase."
        ) from erro


# ==================================================
# 3. READ - CONSULTAR UMA PLATAFORMA PELO ID


@router.get(
    "/{id_plataforma}",
    response_model=plataformaSaida
)
def consultar_plataforma(id_plataforma: int):

    try:
        resposta = (
            supabase.table("plataforma")
            .select("*")
            .eq("id_plataforma", id_plataforma)
            .execute()
        )

        # Se não encontrar a plataforma, retorna erro 404.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plataforma não encontrada."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar a plataforma no Supabase."
        ) from erro


# ==================================================
# 4. UPDATE - ATUALIZAR UMA PLATAFORMA


@router.put(
    "/{id_plataforma}",
    response_model=plataformaSaida
)
def atualizar_plataforma(
    id_plataforma: int,
    dados: plataformaEntrada
):

    # Obtém os dados enviados pelo usuário.
    conteudo = dados.model_dump()

    try:
        resposta = (
            supabase.table("plataforma")
            .update(conteudo)
            .eq("id_plataforma", id_plataforma)
            .execute()
        )

        # Verifica se alguma plataforma foi atualizada.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plataforma não encontrada."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao atualizar a plataforma no Supabase."
        ) from erro


# ==================================================
# 5. DELETE - EXCLUIR UMA PLATAFORMA


@router.delete(
    "/{id_plataforma}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_plataforma(id_plataforma: int):

    try:
        resposta = (
            supabase.table("plataforma")
            .delete()
            .eq("id_plataforma", id_plataforma)
            .execute()
        )

        # Verifica se a plataforma realmente existia.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plataforma não encontrada."
            )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT
        )

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao excluir a plataforma no Supabase."
        ) from erro
