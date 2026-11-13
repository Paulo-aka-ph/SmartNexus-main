
from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# Dados recebidos ao cadastrar ou atualizar um pagamento
class PagamentoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    fatura_id: int = Field(gt=0)

    tipo_pagamento: str = Field(
        min_length=1,
        max_length=30
    )

    valor_pago: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2
    )

    data_pagamento: date | None = None

    status: Literal[
        "confirmado",
        "pendente",
        "estornado"
    ] = "pendente"

    comprovante_url: str | None = Field(
        default=None,
        max_length=255
    )


# Dados devolvidos pela API
class PagamentoSaida(PagamentoEntrada):
    pagamento_id: int
