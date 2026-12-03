-- Execute uma única vez no SQL Editor do Supabase.
-- Liga cada registro da tabela usuario a uma identidade do Supabase Auth.
ALTER TABLE public.usuario
ADD COLUMN IF NOT EXISTS auth_user_id UUID UNIQUE;

COMMENT ON COLUMN public.usuario.auth_user_id IS
'UUID do usuário correspondente em auth.users; não armazena senha.';

-- Contas antigas ficam com auth_user_id NULL até criarem uma credencial
-- usando o mesmo e-mail cadastrado. O endpoint /auth/cadastro faz o vínculo.
