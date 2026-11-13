
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


# Dados recebidos ao cadastrar um histórico de status
class StatusHistoricoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    contrato_id: int = Field(gt=0)
    colaborador_id: int | None = Field(default=None, gt=0)

    status_anterior: str = Field(
        min_length=1,
        max_length=30
    )

    status_novo: str = Field(
        min_length=1,
        max_length=30
    )

    data_alteracao: datetime | None = None


# Dados devolvidos pela API
class StatusHistoricoSaida(StatusHistoricoEntrada):
    status_id: int
