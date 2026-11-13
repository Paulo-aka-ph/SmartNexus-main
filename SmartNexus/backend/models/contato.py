
from pydantic import BaseModel, ConfigDict, Field, EmailStr


# Dados recebidos ao cadastrar ou atualizar um contato
class ContatoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    usuario_id: int = Field(gt=0)
    nome: str = Field(min_length=1, max_length=150)
    cargo: str | None = Field(default=None, max_length=100)
    email: EmailStr
    telefone: str | None = Field(default=None, max_length=20)
    is_financeiro: bool = False
    is_aprovador: bool = False


# Dados devolvidos pela API
class ContatoSaida(ContatoEntrada):
    contato_id: int
