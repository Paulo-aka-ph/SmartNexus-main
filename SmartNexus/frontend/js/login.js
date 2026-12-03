/* SMART NEXUS — LOGIN */
(() => {
    const API = "http://127.0.0.1:8000";
    const form = document.getElementById("form-login");
    if (!form) return;

    const msg = document.getElementById("msg-login");
    const botao = form.querySelector('button[type="submit"]');

    form.addEventListener("submit", async e => {
        e.preventDefault();
        msg.textContent = "";

        const email = form.elements.email.value.trim().toLowerCase();
        const senha = form.elements.senha.value;
        if (!email || !senha) {
            msg.textContent = "Informe seu e-mail e sua senha.";
            return;
        }

        botao.disabled = true;
        botao.textContent = "Entrando...";

        try {
            const resposta = await fetch(`${API}/auth/login`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ email, senha })
            });
            const corpo = await resposta.json().catch(() => ({}));

            if (!resposta.ok) {
                throw new Error(corpo.detail || "E-mail ou senha incorretos.");
            }
            if (!corpo.access_token || !corpo.usuario?.usuario_id) {
                throw new Error("O servidor não retornou uma sessão válida para esta conta.");
            }

            // Limpa qualquer sessão anterior antes de guardar a conta autenticada.
            sessionStorage.removeItem("access_token");
            sessionStorage.removeItem("refresh_token");
            sessionStorage.removeItem("usuario_id");
            sessionStorage.setItem("access_token", corpo.access_token);
            if (corpo.refresh_token) {
                sessionStorage.setItem("refresh_token", corpo.refresh_token);
            }
            sessionStorage.setItem("usuario_id", String(corpo.usuario.usuario_id));

            window.location.replace("usuario.html");
        } catch (erro) {
            console.error("Erro no login:", erro);
            msg.textContent = erro.message || "Não foi possível entrar.";
            botao.disabled = false;
            botao.textContent = "Entrar";
        }
    });
})();
