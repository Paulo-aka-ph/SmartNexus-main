from datetime import datetime
from pydantic import BaseModel, Field


class usuarioEntrada(BaseModel):
    razao_social: str = Field(min_length=1, max_length=150)

    # Aceita CNPJ com ou sem formatação
    cnpj: str = Field(min_length=14, max_length=18)

    email: str = Field(min_length=1, max_length=150)

    # Telefone deve ser texto, não Decimal
    telefone: str = Field(min_length=1, max_length=20)


class usuarioSaida(usuarioEntrada):
    usuario_id: int
    data_cadastro: datetime
