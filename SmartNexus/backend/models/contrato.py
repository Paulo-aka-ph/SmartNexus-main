
from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


# Dados recebidos ao cadastrar ou atualizar um contrato
class ContratoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    usuario_id: int = Field(gt=0)
    plano_id: int = Field(gt=0)
    colaborador_id: int | None = Field(default=None, gt=0)

    data_inicio: date
    data_fim: date | None = None

    status: Literal[
        "proposta",
        "ativo",
        "pausado",
        "cancelado",
        "renovado"
    ] = "proposta"

    valor_negociado: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2
    )

    qtd_anuncios_customizado: int | None = Field(
        default=None,
        gt=0
    )

    observacoes: str | None = None

    # Verifica se a data final não é anterior à data inicial
    @model_validator(mode="after")
    def validar_datas(self):
        if self.data_fim is not None and self.data_fim < self.data_inicio:
            raise ValueError(
                "A data de término não pode ser anterior à data de início."
            )

        return self


# Dados devolvidos pela API
class ContratoSaida(ContratoEntrada):
    contrato_id: int
