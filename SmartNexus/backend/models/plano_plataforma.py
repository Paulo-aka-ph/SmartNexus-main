from pydantic import BaseModel, Field


class PlanoPlataformaEntrada(BaseModel):
    plano_id: int = Field(gt=0)
    plataforma_id: int = Field(gt=0)


class PlanoPlataformaSaida(PlanoPlataformaEntrada):
    pass
    