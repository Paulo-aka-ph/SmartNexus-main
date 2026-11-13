from datetime import datetime
from typing import Literal
from decimal import Decimal
from pydantic import BaseModel, Field

class CampanhaEntrada(BaseModel):
    campanha_id: int
    contrato_id: int
    platafroma_id: int

    razao_social: str = Field(min_length=1, max_length=150)
    data_inicio: datetime
    data_fim: datetime
    orcamento: Decimal
    status:Literal[

        "ativa",
        "encerrada",
        "em_producao",
    ]

class CampanhaSaida(CampanhaEntrada):
    campanha_id: int
