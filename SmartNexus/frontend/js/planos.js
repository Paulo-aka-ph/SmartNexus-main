/* Página de planos. O sessionStorage permanece disponível durante a navegação na mesma aba. */
(function () {
    const API = "http://127.0.0.1:8000";
    const reais = n => "R$ " + Number(n).toLocaleString("pt-BR", { maximumFractionDigits: 0 });

    fetch(`${API}/api/planos`)
        .then(r => r.ok ? r.json() : Promise.reject(new Error("Planos indisponíveis")))
        .then(planos => {
            planos.forEach(p => {
                const card = document.querySelector(`.card-plano[data-plano-id="${p.plano_id}"]`);
                const preco = card?.querySelector(".plano-preco");
                if (preco) preco.lastChild.textContent = " " + reais(p.preco_base);
            });
        })
        .catch(() => { /* Os preços já definidos no HTML continuam visíveis. */ });

    // O ID não precisa ser copiado para a URL: sessionStorage continua entre páginas na mesma aba.
    const usuarioId = sessionStorage.getItem("usuario_id");
    if (usuarioId) console.log("Conta ativa nesta sessão:", usuarioId);
})();
