
from pydantic import BaseModel, Field

class plataformaEntrada(BaseModel):

    nome_plataforma: str = Field(
        min_length=1,
        max_length=150
    )

    tipo_plataforma: str = Field(
        min_length=1,
        max_length=150
    )
class plataformaSaida(plataformaEntrada):

    id_plataforma: int
