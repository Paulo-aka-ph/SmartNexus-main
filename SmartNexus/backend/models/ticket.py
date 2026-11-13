
from pydantic import BaseModel, ConfigDict, Field


# Dados recebidos ao cadastrar ou atualizar um ticket
class TicketEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    usuario_id: int = Field(gt=0)
    contrato_id: int | None = Field(default=None, gt=0)
    assunto: str = Field(min_length=1, max_length=150)
    descricao: str = Field(min_length=1)
    status: str = Field(min_length=1, max_length=50)


# Dados devolvidos pela API
class TicketSaida(TicketEntrada):
    ticket_id: int

