
from fastapi import APIRouter, Depends, Header, HTTPException, status
from postgrest.exceptions import APIError
from supabase import create_client

from database import supabase, url, chave
from models.auth import (
    CadastroAuthEntrada,
    LoginEntrada,
    PerfilAtualizacao
)

router = APIRouter(prefix="/auth", tags=["Autenticação"])


# =====================================================
# CLIENTE DE AUTENTICAÇÃO
# =====================================================

def novo_cliente_auth():
    return create_client(url, chave)


# =====================================================
# VALIDAR USUÁRIO LOGADO
# =====================================================

def obter_usuario_autenticado(
    authorization: str = Header(default="")
) -> str:

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Faça login para continuar."
        )

    token = authorization.replace("Bearer ", "", 1).strip()

    try:
        resposta = novo_cliente_auth().auth.get_user(token)

        usuario_auth = resposta.user

        if not usuario_auth:
            raise ValueError("Usuário não encontrado.")

        return str(usuario_auth.id)

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Sessão inválida ou expirada. Faça login novamente."
        )


# =====================================================
# BUSCAR PERFIL PELO ID DO AUTH
# =====================================================

def buscar_perfil_por_auth_id(auth_user_id: str):

    resposta = (
        supabase.table("usuario")
        .select("*")
        .eq("auth_user_id", auth_user_id)
        .limit(1)
        .execute()
    )

    return resposta.data[0] if resposta.data else None


# =====================================================
# TRATAR NÚMEROS
# =====================================================

def numeros(valor: str) -> str:
    return "".join(c for c in str(valor) if c.isdigit())


# =====================================================
# CADASTRAR USUÁRIO
# =====================================================

@router.post(
    "/cadastro",
    status_code=status.HTTP_201_CREATED
)
def cadastrar_com_login(dados: CadastroAuthEntrada):

    email = str(dados.email).strip().lower()
    cnpj = numeros(dados.cnpj)
    telefone = numeros(dados.telefone)

    if len(cnpj) != 14:
        raise HTTPException(
            status_code=422,
            detail="O CNPJ deve conter 14 números."
        )

    if len(telefone) not in (10, 11):
        raise HTTPException(
            status_code=422,
            detail="Informe um telefone com DDD."
        )

    try:

        # Verifica se o e-mail já existe na tabela usuario

        existente_email = (
            supabase.table("usuario")
            .select("*")
            .eq("email", email)
            .limit(1)
            .execute()
        )

        # Verifica CNPJ

        existente_cnpj = (
            supabase.table("usuario")
            .select("usuario_id, email")
            .eq("cnpj", cnpj)
            .limit(1)
            .execute()
        )

        if existente_cnpj.data:
            raise HTTPException(
                status_code=409,
                detail="Este CNPJ já está cadastrado."
            )

        if existente_email.data and existente_email.data[0].get("auth_user_id"):
            raise HTTPException(
                status_code=409,
                detail="Este e-mail já possui cadastro. Faça login."
            )

        # Cria usuário no Supabase Auth

        cliente = novo_cliente_auth()

        resposta_auth = cliente.auth.sign_up({
            "email": email,
            "password": dados.senha
        })

        usuario_auth = resposta_auth.user

        if not usuario_auth:
            raise HTTPException(
                status_code=400,
                detail="Não foi possível criar a conta."
            )

        if getattr(usuario_auth, "identities", None) == []:
            raise HTTPException(
                status_code=409,
                detail="Este e-mail já possui uma conta."
            )

        auth_user_id = str(usuario_auth.id)

        conteudo = {
            "razao_social": dados.razao_social.strip(),
            "cnpj": cnpj,
            "email": email,
            "telefone": telefone,
            "auth_user_id": auth_user_id
        }

        # Vincula um cadastro antigo ou cria um novo

        if existente_email.data:

            perfil = (
                supabase.table("usuario")
                .update({"auth_user_id": auth_user_id})
                .eq("usuario_id", existente_email.data[0]["usuario_id"])
                .is_("auth_user_id", "null")
                .select("*")
                .execute()
            )

            if not perfil.data:
                raise HTTPException(
                    status_code=409,
                    detail="Não foi possível vincular o cadastro existente."
                )

            perfil = perfil.data[0]

        else:

            perfil = (
                supabase.table("usuario")
                .insert(conteudo)
                .select("*")
                .execute()
            )

            if not perfil.data:
                raise HTTPException(
                    status_code=502,
                    detail="Não foi possível salvar o cadastro."
                )

            perfil = perfil.data[0]

        sessao = resposta_auth.session

        return {
            "usuario": perfil,
            "access_token": sessao.access_token if sessao else None,
            "refresh_token": sessao.refresh_token if sessao else None,
            "email_confirmation_required": sessao is None
        }

    except HTTPException:
        raise

    except APIError as erro:
        print("ERRO SUPABASE CADASTRO:", erro)

        raise HTTPException(
            status_code=502,
            detail="Erro ao salvar os dados no Supabase."
        )

    except Exception as erro:
        print("ERRO CADASTRO:", erro)

        raise HTTPException(
            status_code=400,
            detail="Não foi possível criar a conta. Verifique os dados e o Supabase."
        )


# =====================================================
# LOGIN
# =====================================================

@router.post("/login")
def login(dados: LoginEntrada):

    email = str(dados.email).strip().lower()

    try:

        cliente = novo_cliente_auth()

        resposta = cliente.auth.sign_in_with_password({
            "email": email,
            "password": dados.senha
        })

        sessao = resposta.session
        usuario_auth = resposta.user

        if not sessao or not usuario_auth:
            raise HTTPException(
                status_code=401,
                detail="E-mail ou senha incorretos."
            )

        auth_user_id = str(usuario_auth.id)

        # Busca o perfil pertencente ao usuário autenticado

        perfil = buscar_perfil_por_auth_id(auth_user_id)

        # Vincula cadastro antigo, caso ainda não esteja vinculado

        if not perfil:

            antigo = (
                supabase.table("usuario")
                .select("*")
                .eq("email", email)
                .limit(1)
                .execute()
            )

            if antigo.data:

                vinculado = (
                    supabase.table("usuario")
                    .update({"auth_user_id": auth_user_id})
                    .eq("usuario_id", antigo.data[0]["usuario_id"])
                    .is_("auth_user_id", "null")
                    .select("*")
                    .execute()
                )

                perfil = (
                    vinculado.data[0]
                    if vinculado.data
                    else buscar_perfil_por_auth_id(auth_user_id)
                )

        if not perfil:
            raise HTTPException(
                status_code=404,
                detail="Não existe empresa vinculada a esta conta."
            )

        return {
            "usuario": perfil,
            "access_token": sessao.access_token,
            "refresh_token": sessao.refresh_token,
            "token_type": "bearer"
        }

    except HTTPException:
        raise

    except Exception as erro:
        print("ERRO REAL NO LOGIN:", erro)

        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha incorretos. Verifique suas credenciais."
        )


# =====================================================
# CARREGAR MEU PERFIL
# =====================================================

@router.get("/me")
def meu_perfil(
    auth_user_id: str = Depends(obter_usuario_autenticado)
):

    try:

        perfil = buscar_perfil_por_auth_id(auth_user_id)

        if not perfil:
            raise HTTPException(
                status_code=404,
                detail="Perfil não encontrado."
            )

        return perfil

    except HTTPException:
        raise

    except Exception as erro:
        print("ERRO AO CARREGAR PERFIL:", erro)

        raise HTTPException(
            status_code=502,
            detail="Não foi possível carregar seu perfil."
        )


# =====================================================
# EDITAR MEU PERFIL
# =====================================================

@router.put("/me")
def atualizar_meu_perfil(
    dados: PerfilAtualizacao,
    auth_user_id: str = Depends(obter_usuario_autenticado)
):

    email = str(dados.email).strip().lower()
    cnpj = numeros(dados.cnpj)
    telefone = numeros(dados.telefone)

    if len(cnpj) != 14:
        raise HTTPException(
            status_code=422,
            detail="O CNPJ deve conter 14 números."
        )

    if len(telefone) not in (10, 11):
        raise HTTPException(
            status_code=422,
            detail="Informe um telefone com DDD."
        )

    try:

        atual = buscar_perfil_por_auth_id(auth_user_id)

        if not atual:
            raise HTTPException(
                status_code=404,
                detail="Perfil não encontrado."
            )

        if email != atual["email"].lower():
            raise HTTPException(
                status_code=400,
                detail="O e-mail de login não pode ser alterado nesta tela."
            )

        atualizado = (
            supabase.table("usuario")
            .update({
                "razao_social": dados.razao_social.strip(),
                "cnpj": cnpj,
                "telefone": telefone
            })
            .eq("auth_user_id", auth_user_id)
            .select("*")
            .execute()
        )

        if not atualizado.data:
            raise HTTPException(
                status_code=404,
                detail="Não foi possível localizar o perfil."
            )

        return atualizado.data[0]

    except HTTPException:
        raise

    except APIError as erro:
        print("ERRO SUPABASE ATUALIZAÇÃO:", erro)

        raise HTTPException(
            status_code=409,
            detail="Erro ao atualizar. Verifique se o CNPJ já está sendo utilizado."
        )

    except Exception as erro:
        print("ERRO AO ATUALIZAR PERFIL:", erro)

        raise HTTPException(
            status_code=502,
            detail="Não foi possível atualizar o perfil."
        )
