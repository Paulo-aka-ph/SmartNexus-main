/* Carrega e atualiza o perfil do usuário identificado pelo ID salvo no cadastro. */
(function () {
    const API = "http://127.0.0.1:8000";
    const token = sessionStorage.getItem("access_token");
    const $ = id => document.getElementById(id);
    let usuarioAtual = null;

    function definir(id, texto) { $(id).textContent = texto ?? "Não informado"; }
    function somenteNumeros(v) { return String(v || "").replace(/\D/g, ""); }
    function formatarCnpj(v) {
        const n = somenteNumeros(v);
        if (n.length !== 14) return v || "Não informado";
        return n.replace(/^(\d{2})(\d{3})(\d{3})(\d{4})(\d{2})$/, "$1.$2.$3/$4-$5");
    }
    function formatarTelefone(v) {
        const n = somenteNumeros(v);
        if (n.length === 11) return n.replace(/^(\d{2})(\d{5})(\d{4})$/, "($1) $2-$3");
        if (n.length === 10) return n.replace(/^(\d{2})(\d{4})(\d{4})$/, "($1) $2-$3");
        return v || "Não informado";
    }
    function formatarData(v) {
        if (!v) return "Não informado";
        const data = new Date(v);
        return Number.isNaN(data.getTime()) ? v : data.toLocaleDateString("pt-BR", { timeZone: "UTC" });
    }

    function mostrarUsuario(usuario) {
        definir("razao-social", usuario.razao_social);
        definir("email-topo", usuario.email);
        definir("email-usuario", usuario.email);
        definir("telefone-usuario", formatarTelefone(usuario.telefone));
        definir("cnpj-usuario", formatarCnpj(usuario.cnpj));
        definir("data-cadastro", formatarData(usuario.data_cadastro));
        $("btn-editar").disabled = false;
    }

    async function carregarUsuario() {
        if (!token) {
            window.location.href = "login.html";
            return;
        }

        try {
            const resposta = await fetch(`${API}/auth/me`, { headers: { "Authorization": `Bearer ${token}` } });
            const corpo = await resposta.json().catch(() => ({}));
            if (resposta.status === 401) {
                sessionStorage.removeItem("access_token");
                sessionStorage.removeItem("usuario_id");
                window.location.href = "login.html";
                return;
            }
            if (!resposta.ok) throw new Error(corpo.detail || "Não foi possível buscar o usuário.");
            usuarioAtual = corpo;
            mostrarUsuario(usuarioAtual);
        } catch (erro) {
            console.error("Erro ao carregar perfil:", erro);
            definir("razao-social", "Erro ao carregar");
            definir("email-topo", "Não foi possível carregar os dados.");
            definir("email-usuario", "—");
            definir("telefone-usuario", "—");
            definir("cnpj-usuario", "—");
            definir("data-cadastro", "—");
            definir("mensagem-perfil", erro.message);
        }
    }

    function abrirModal() {
        if (!usuarioAtual) return;
        $("edit-razao-social").value = usuarioAtual.razao_social || "";
        $("edit-email").value = usuarioAtual.email || "";
        $("edit-telefone").value = usuarioAtual.telefone || "";
        $("edit-cnpj").value = usuarioAtual.cnpj || "";
        $("erro-edicao").textContent = "";
        $("modal-editar").hidden = false;
    }
    function fecharModal() { $("modal-editar").hidden = true; }

    $("btn-editar").addEventListener("click", abrirModal);
    $("fechar-modal").addEventListener("click", fecharModal);
    $("cancelar-edicao").addEventListener("click", fecharModal);
    $("modal-editar").addEventListener("click", e => {
        if (e.target === $("modal-editar")) fecharModal();
    });

    $("form-editar-perfil").addEventListener("submit", async e => {
        e.preventDefault();
        if (!token || !usuarioAtual) return;

        const dados = {
            razao_social: $("edit-razao-social").value.trim(),
            email: $("edit-email").value.trim(),
            telefone: somenteNumeros($("edit-telefone").value),
            cnpj: somenteNumeros($("edit-cnpj").value)
        };
        if (dados.cnpj.length !== 14) {
            $("erro-edicao").textContent = "O CNPJ deve conter 14 números.";
            return;
        }
        if (dados.telefone.length < 10 || dados.telefone.length > 11) {
            $("erro-edicao").textContent = "O telefone deve conter DDD e 10 ou 11 números.";
            return;
        }

        const botao = $("salvar-edicao");
        botao.disabled = true;
        botao.textContent = "Salvando...";
        $("erro-edicao").textContent = "";
        try {
            const resposta = await fetch(`${API}/auth/me`, {
                method: "PUT",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
                body: JSON.stringify(dados)
            });
            const corpo = await resposta.json().catch(() => ({}));
            if (!resposta.ok) throw new Error(corpo.detail || "Não foi possível atualizar o perfil.");
            usuarioAtual = corpo;
            mostrarUsuario(usuarioAtual);
            definir("mensagem-perfil", "Perfil atualizado com sucesso.");
            fecharModal();
        } catch (erro) {
            console.error("Erro ao salvar perfil:", erro);
            $("erro-edicao").textContent = erro.message;
        } finally {
            botao.disabled = false;
            botao.textContent = "Salvar alterações";
        }
    });

    const btnSair = document.getElementById("btn-sair");
    if (btnSair) btnSair.addEventListener("click", () => {
        sessionStorage.removeItem("access_token");
        sessionStorage.removeItem("refresh_token");
        sessionStorage.removeItem("usuario_id");
        window.location.replace("login.html");
    });

    carregarUsuario();
})();
