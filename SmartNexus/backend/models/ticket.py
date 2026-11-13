from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class OrdEntrada(BaseModel):
    # O cadastro recebe apenas data e ID do cliente escolhido.
    model_config = ConfigDict(extra="forbid")

    data_ordem_compra: date
    id_cliente: int = Field(gt=0)


class TicketSaida(TicketEntrada):
    id_ordem_compra: int
    nome_cliente: str
