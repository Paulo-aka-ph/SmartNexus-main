
from pydantic import BaseModel, Field, EmailStr


class CadastroAuthEntrada(BaseModel):
    razao_social: str = Field(min_length=1, max_length=150)
    cnpj: str
    email: EmailStr
    telefone: str
    senha: str = Field(min_length=8, max_length=72)


class LoginEntrada(BaseModel):
    email: EmailStr
    senha: str = Field(min_length=1)


class PerfilAtualizacao(BaseModel):
    razao_social: str = Field(min_length=1, max_length=150)
    cnpj: str
    email: EmailStr
    telefone: str
