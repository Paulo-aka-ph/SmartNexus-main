from fastapi import APIRouter, HTTPException, Response, status
from postgrest.exceptions import APIError

from database import supabase
from models.campanha import CampanhaEntrada, CampanhaSaida

router = APIRouter(
    prefix="/campanha",
    tags=["Campanha"]
)


@router.post(
    "",
    response_model=CampanhaSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_campanha(dados: CampanhaEntrada):
    # Converte datetime e Decimal para formatos aceitos pelo JSON
    conteudo = dados.model_dump(mode="json")
    try:
        resposta = supabase.table("campanha").insert(conteudo).execute()
        if not resposta.data:
            raise HTTPException(
                status_code=502,
                detail="O Supabase não retornou a campanha cadastrada."
            )
        return resposta.data[0]
    except APIError as erro:
        print("ERRO DO SUPABASE (POST /campanha):", erro)
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao cadastrar campanha no Supabase: {erro}"
        ) from erro


@router.get("", response_model=list[CampanhaSaida])
def listar_campanhas():
    try:
        resposta = (
            supabase.table("campanha")
            .select("*")
            .order("campanha_id")
            .execute()
        )
        return resposta.data or []
    except APIError as erro:
        print("ERRO DO SUPABASE (GET /campanha):", erro)
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar campanhas no Supabase: {erro}"
        ) from erro


@router.get("/{campanha_id}", response_model=CampanhaSaida)
def consultar_campanha(campanha_id: int):
    try:
        resposta = (
            supabase.table("campanha")
            .select("*")
            .eq("campanha_id", campanha_id)
            .execute()
        )
        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Campanha não encontrada."
            )
        return resposta.data[0]
    except APIError as erro:
        print("ERRO DO SUPABASE (GET /campanha/{id}):", erro)
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao consultar a campanha no Supabase: {erro}"
        ) from erro


@router.put("/{campanha_id}", response_model=CampanhaSaida)
def atualizar_campanha(campanha_id: int, dados: CampanhaEntrada):
    conteudo = dados.model_dump(mode="json")
    try:
        resposta = (
            supabase.table("campanha")
            .update(conteudo)
            .eq("campanha_id", campanha_id)
            .execute()
        )
        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Campanha não encontrada."
            )
        return resposta.data[0]
    except APIError as erro:
        print("ERRO DO SUPABASE (PUT /campanha/{id}):", erro)
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao atualizar a campanha no Supabase: {erro}"
        ) from erro


@router.delete(
    "/{campanha_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_campanha(campanha_id: int):
    try:
        resposta = (
            supabase.table("campanha")
            .delete()
            .eq("campanha_id", campanha_id)
            .execute()
        )
        if not resposta.data:
            raise HTTPException(
                status_code=404,
                detail="Campanha não encontrada."
            )
        return Response(status_code=204)
    except APIError as erro:
        print("ERRO DO SUPABASE (DELETE /campanha/{id}):", erro)
        raise HTTPException(
            status_code=502,
            detail=f"Erro ao excluir campanha no Supabase: {erro}"
        ) from erro