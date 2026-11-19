from pydantic import BaseModel, Field, ConfigDict


class PlanoServicoEntrada(BaseModel):
    plano_id: int = Field(gt=0)
    servico_id: int = Field(gt=0)

    model_config = ConfigDict(extra="forbid")


class PlanoServicoSaida(PlanoServicoEntrada):
    pass