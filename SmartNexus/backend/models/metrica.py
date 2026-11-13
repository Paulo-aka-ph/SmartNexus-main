
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# Dados recebidos ao cadastrar ou atualizar uma métrica
class MetricaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    campanha_id: int = Field(gt=0)
    data_referencia: date

    impressoes: int = Field(default=0, ge=0)
    cliques: int = Field(default=0, ge=0)
    conversoes: int = Field(default=0, ge=0)

    custo: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        max_digits=10,
        decimal_places=2
    )

    roi: Decimal | None = None


# Dados devolvidos pela API
class MetricaSaida(MetricaEntrada):
    metrica_id: int
