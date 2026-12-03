# Cadastro, login e perfil — Smart Nexus

## 1. Banco de dados
No Supabase, abra **SQL Editor** e execute uma única vez `database/migracao_auth_usuario.sql`. A migração adiciona `auth_user_id` à tabela `public.usuario`, vinculando a empresa à identidade do Supabase Auth.

## 2. Configuração do backend
Crie `backend/.env` com:

```env
SUPABASE_URL=https://SEU-PROJETO.supabase.co
SUPABASE_KEY=SUA_CHAVE_DO_SUPABASE
```

Use no backend uma chave que tenha permissão para consultar e atualizar `public.usuario`. Se o projeto usar RLS e a chave anon não tiver políticas adequadas, configure a chave `service_role` (ou a chave secreta equivalente do projeto) **somente no backend**. Nunca coloque essa chave em HTML ou JavaScript. Não envie o arquivo `.env` ao GitHub.

## 3. Confirmação de e-mail
Se a confirmação de e-mail estiver habilitada em Supabase Auth, o cadastro pode ser concluído sem criar uma sessão imediatamente. A pessoa deve confirmar o e-mail recebido e depois entrar pela página `frontend/paginas/login.html`. Para testes, ajuste a opção de confirmação em Authentication conforme a política do seu projeto.

## 4. Executar
No terminal, entre em `backend`, ative seu ambiente virtual, instale `requirements.txt` e execute:

```bash
uvicorn main:app --reload
```

Abra `frontend/paginas/cadastro.html` pelo Live Server. A porta/origem do Live Server deve ser `http://127.0.0.1:5500` ou `http://localhost:5500`, conforme CORS configurado em `backend/main.py`.

## 5. Fluxo de navegação
- Em `cadastro.html`, o botão **Já tenho conta · Entrar** abre `login.html`.
- `cadastro.js` envia um único POST para `/auth/cadastro`.
- `login.js` envia e-mail e senha para `/auth/login`; somente após sucesso salva o token e abre `usuario.html`.
- `usuario.js` consulta `/auth/me`, que identifica a empresa pelo token validado no Supabase Auth. Não usa o primeiro registro da tabela nem confia no ID enviado pelo navegador.
- A edição usa `PUT /auth/me`; o e-mail de login permanece somente leitura nesta versão.
- Sair limpa os dados da sessão do navegador.

## 6. Contas antigas
Uma empresa antiga pode criar sua credencial usando o mesmo e-mail já registrado em `public.usuario`. O backend vincula o UUID do Supabase Auth ao registro antigo. Se já houver uma credencial Auth, use diretamente o login.

## 7. Rotas de autenticação
- `POST /auth/cadastro` — cria credencial e cria/vincula empresa.
- `POST /auth/login` — autentica e devolve token e perfil.
- `GET /auth/me` — devolve o perfil do token autenticado.
- `PUT /auth/me` — atualiza os dados da empresa autenticada.

A senha nunca é armazenada em `public.usuario`.
