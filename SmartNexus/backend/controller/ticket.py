
from fastapi import APIRouter, HTTPException, Response, status

from database import supabase
from models.ticket import TicketEntrada, TicketSaida


router = APIRouter(
    prefix="/ticket",
    tags=["Ticket"]
)


# CADASTRAR TICKET
@router.post(
    "",
    response_model=TicketSaida,
    status_code=status.HTTP_201_CREATED
)
def cadastrar_ticket(dados: TicketEntrada):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("ticket")
        .insert(conteudo)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=502,
            detail="Não foi possível cadastrar o ticket."
        )

    return resposta.data[0]


# LISTAR TODOS OS TICKETS
@router.get(
    "",
    response_model=list[TicketSaida]
)
def listar_tickets():

    resposta = (
        supabase.table("ticket")
        .select("*")
        .order("ticket_id")
        .execute()
    )

    return resposta.data or []


# CONSULTAR TICKET POR ID
@router.get(
    "/{ticket_id}",
    response_model=TicketSaida
)
def consultar_ticket(ticket_id: int):

    resposta = (
        supabase.table("ticket")
        .select("*")
        .eq("ticket_id", ticket_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Ticket não encontrado."
        )

    return resposta.data[0]


# ATUALIZAR TICKET
@router.put(
    "/{ticket_id}",
    response_model=TicketSaida
)
def atualizar_ticket(
    ticket_id: int,
    dados: TicketEntrada
):

    conteudo = dados.model_dump(mode="json")

    resposta = (
        supabase.table("ticket")
        .update(conteudo)
        .eq("ticket_id", ticket_id)
        .execute()
    )

    if not resposta.data:
        raise HTTPException(
            status_code=404,
            detail="Ticket não encontrado."
        )

    return resposta.data[0]


# EXCLUIR TICKET
@router.delete(
    "/{ticket_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_ticket(ticket_id: int):

    verificacao = (
        supabase.table("ticket")
        .select("ticket_id")
        .eq("ticket_id", ticket_id)
        .execute()
    )

    if not verificacao.data:
        raise HTTPException(
            status_code=404,
            detail="Ticket não encontrado."
        )

    (
        supabase.table("ticket")
        .delete()
        .eq("ticket_id", ticket_id)
        .execute()
    )

    return Response(status_code=204)
