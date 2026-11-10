
from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.colaborador import colaboradorEntrada, colaboradorSaida


# Cria o grupo de rotas dos colaboradores.
# Todas as rotas começarão com /colaborador.
router = APIRouter(
    prefix="/colaborador",
    tags=["Colaborador"]
)


# ==================================================
# 1. CREATE - CADASTRAR UM COLABORADOR


@router.post(
    "",
    response_model=colaboradorSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_colaborador(dados: colaboradorEntrada):

    # Transforma os dados recebidos em um dicionário.
    conteudo = dados.model_dump()

    try:
        # Envia os dados para a tabela colaborador no Supabase.
        resposta = (
            supabase.table("colaborador")
            .insert(conteudo)
            .execute()
        )

        # Verifica se o banco retornou o colaborador cadastrado.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="O Supabase não retornou o colaborador cadastrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao cadastrar colaborador no Supabase."
        ) from erro


# ==================================================
# 2. READ - LISTAR TODOS OS COLABORADORES


@router.get(
    "",
    response_model=list[colaboradorSaida]
)
def listar_colaboradores():

    try:
        resposta = (
            supabase.table("colaborador")
            .select("*")
            .order("id_colaborador")
            .execute()
        )

        # Retorna todos os colaboradores encontrados.
        return resposta.data or []

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar os colaboradores no Supabase."
        ) from erro


# ==================================================
# 3. READ - CONSULTAR UM COLABORADOR PELO ID


@router.get(
    "/{id_colaborador}",
    response_model=colaboradorSaida
)
def consultar_colaborador(id_colaborador: int):

    try:
        resposta = (
            supabase.table("colaborador")
            .select("*")
            .eq("id_colaborador", id_colaborador)
            .execute()
        )

        # Se não encontrar o colaborador, retorna erro 404.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Colaborador não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao consultar o colaborador no Supabase."
        ) from erro


# ==================================================
# 4. UPDATE - ATUALIZAR UM COLABORADOR


@router.put(
    "/{id_colaborador}",
    response_model=colaboradorSaida
)
def atualizar_colaborador(
    id_colaborador: int,
    dados: colaboradorEntrada
):

    # Obtém os dados enviados pelo usuário.
    conteudo = dados.model_dump()

    try:
        resposta = (
            supabase.table("colaborador")
            .update(conteudo)
            .eq("id_colaborador", id_colaborador)
            .execute()
        )

        # Verifica se algum colaborador foi atualizado.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Colaborador não encontrado."
            )

        return resposta.data[0]

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao atualizar o colaborador no Supabase."
        ) from erro


# ==================================================
# 5. DELETE - EXCLUIR UM COLABORADOR


@router.delete(
    "/{id_colaborador}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_colaborador(id_colaborador: int):

    try:
        resposta = (
            supabase.table("colaborador")
            .delete()
            .eq("id_colaborador", id_colaborador)
            .execute()
        )

        # Verifica se o colaborador realmente existia.
        if not resposta.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Colaborador não encontrado."
            )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT
        )

    except APIError as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Erro ao excluir o colaborador no Supabase."
        ) from erro
