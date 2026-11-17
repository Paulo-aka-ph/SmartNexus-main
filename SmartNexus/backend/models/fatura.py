
from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Dados recebidos ao cadastrar uma nova fatura
class FaturaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    contrato_id: int = Field(gt=0)
    valor: Decimal = Field(gt=0)
    data_vencimento: date
    status: Literal[
        "paga",
        "pendente",
        "cancelada"
    ] = "pendente"
    competencia: str = Field(
        min_length=7,
        max_length=7,
        pattern=r"^(0[1-9]|1[0-2])/\d{4}$"
    )


# Dados recebidos ao atualizar uma fatura
class FaturaAtualizacao(BaseModel):
    model_config = ConfigDict(extra="forbid")

    valor: Decimal | None = Field(default=None, gt=0)
    data_vencimento: date | None = None
    status: Literal[
        "paga",
        "pendente",
        "cancelada"
    ] | None = None
    competencia: str | None = Field(
        default=None,
        min_length=7,
        max_length=7,
        pattern=r"^(0[1-9]|1[0-2])/\d{4}$"
    )
