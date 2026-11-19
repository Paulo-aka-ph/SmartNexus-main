
DDL = """
CREATE TABLE IF NOT EXISTS log_auditoria (
    log_id             SERIAL PRIMARY KEY,
    contrato_id        INTEGER NOT NULL REFERENCES contrato (contrato_id),
    colaborador_id     INTEGER NOT NULL REFERENCES colaborador (colaborador_id),
    entidade_alterada  VARCHAR(50)  NOT NULL,
    campo              VARCHAR(100) NOT NULL,
    valor_anterior     VARCHAR(255),
    valor_novo         VARCHAR(255),
    data_alteracao     TIMESTAMP NOT NULL DEFAULT NOW()
);
"""


class LogAuditoria:
    """Representa uma linha da tabela log_auditoria."""

    def __init__(self, contrato_id, colaborador_id, entidade_alterada, campo,
                 valor_anterior=None, valor_novo=None,
                 log_id=None, data_alteracao=None):
        self.log_id = log_id
        self.contrato_id = contrato_id
        self.colaborador_id = colaborador_id
        self.entidade_alterada = entidade_alterada
        self.campo = campo
        self.valor_anterior = valor_anterior
        self.valor_novo = valor_novo
        self.data_alteracao = data_alteracao

    def to_dict(self):
        """Converte o objeto em dicionário (para devolver como JSON)."""
        return {
            "log_id": self.log_id,
            "contrato_id": self.contrato_id,
            "colaborador_id": self.colaborador_id,
            "entidade_alterada": self.entidade_alterada,
            "campo": self.campo,
            "valor_anterior": self.valor_anterior,
            "valor_novo": self.valor_novo,
            "data_alteracao": str(self.data_alteracao) if self.data_alteracao else None,
        }