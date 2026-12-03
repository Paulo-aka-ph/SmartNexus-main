/* =====================================================
   SMART NEXUS — CADASTRO
   Cria a credencial no Supabase Auth e cria/vincula a empresa.
   ===================================================== */
(() => {
    const API = "http://127.0.0.1:8000";
    const form = document.getElementById("form-cadastro");
    if (!form) return;

    const msg = document.getElementById("msg-cadastro");
    const botao = form.querySelector('button[type="submit"]');
    const numeros = valor => String(valor || "").replace(/\D/g, "");

    function mascaraTelefone(valor) {
        const n = numeros(valor).slice(0, 11);
        if (n.length <= 2) return n;
        if (n.length <= 6) return `(${n.slice(0, 2)}) ${n.slice(2)}`;
        if (n.length <= 10) return `(${n.slice(0, 2)}) ${n.slice(2, 6)}-${n.slice(6)}`;
        return `(${n.slice(0, 2)}) ${n.slice(2, 7)}-${n.slice(7)}`;
    }

    function mascaraCnpj(valor) {
        const n = numeros(valor).slice(0, 14);
        return n.replace(/^(\d{2})(\d)/, "$1.$2")
            .replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3")
            .replace(/\.(\d{3})(\d)/, ".$1/$2")
            .replace(/(\d{4})(\d)/, "$1-$2");
    }

    form.elements.telefone.addEventListener("input", e => {
        e.target.value = mascaraTelefone(e.target.value);
    });
    form.elements.cnpj.addEventListener("input", e => {
        e.target.value = mascaraCnpj(e.target.value);
    });

    form.addEventListener("submit", async e => {
        e.preventDefault();
        msg.textContent = "";

        const dados = {
            razao_social: form.elements.razao_social.value.trim(),
            cnpj: numeros(form.elements.cnpj.value),
            email: form.elements.email.value.trim().toLowerCase(),
            telefone: numeros(form.elements.telefone.value),
            senha: form.elements.senha.value
        };

        if (Object.values(dados).some(valor => !valor)) {
            msg.textContent = "Preencha todos os campos.";
            return;
        }
        if (dados.cnpj.length !== 14) {
            msg.textContent = "Digite o CNPJ completo (14 números).";
            return;
        }
        if (dados.telefone.length < 10 || dados.telefone.length > 11) {
            msg.textContent = "Digite um telefone com DDD (10 ou 11 números).";
            return;
        }
        if (dados.senha.length < 8) {
            msg.textContent = "A senha precisa ter pelo menos 8 caracteres.";
            return;
        }

        botao.disabled = true;
        botao.textContent = "Criando conta...";

        try {
            const resposta = await fetch(`${API}/auth/cadastro`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(dados)
            });
            const corpo = await resposta.json().catch(() => ({}));

            if (!resposta.ok) {
                throw new Error(corpo.detail || "Não foi possível criar a conta.");
            }

            // Se o Supabase exigir confirmação de e-mail, ainda não existe sessão.
            if (!corpo.access_token) {
                msg.textContent = corpo.message ||
                    "Conta criada! Confirme o e-mail enviado pelo Supabase e depois entre pela tela de login.";
                form.elements.senha.value = "";
                botao.disabled = false;
                botao.textContent = "Criar Conta";
                return;
            }

            if (!corpo.usuario || !corpo.usuario.usuario_id) {
                throw new Error("O servidor não retornou o ID da empresa cadastrada.");
            }

            sessionStorage.setItem("access_token", corpo.access_token);
            if (corpo.refresh_token) {
                sessionStorage.setItem("refresh_token", corpo.refresh_token);
            }
            sessionStorage.setItem("usuario_id", String(corpo.usuario.usuario_id));

            window.location.href = "planos.html";
        } catch (erro) {
            console.error("Erro no cadastro:", erro);
            msg.textContent = erro.message || "Erro inesperado ao criar a conta.";
            botao.disabled = false;
            botao.textContent = "Criar Conta";
        }
    });
})();
