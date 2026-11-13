from typing import Literal
from pydantic import BaseModel, Field


class AtivoCriativoEntrada(BaseModel):
    campanha_id: int

    tipo: Literal[
        "imagem",
        "video",
        "carrossel",
        "texto"
    ]

    url_arquivo: str = Field(min_length=1)
    versao: int
    status: str = Field(min_length=1)


class AtivoCriativoSaida(AtivoCriativoEntrada):
    ativo_id: int
