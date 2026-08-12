"""Exceções de domínio do Projeto Atlas.

Estas exceções são convertidas em respostas HTTP apropriadas pelos routers.
"""


class InvalidRequestDataError(Exception):
    """Lançada quando os dados de uma solicitação violam uma regra de negócio."""

    def __init__(self, message: str) -> None:
        super().__init__(message)


class RequestNotFoundError(Exception):
    """Lançada quando uma solicitação não é encontrada pelo id informado."""

    def __init__(self, request_id: int) -> None:
        self.request_id = request_id
        super().__init__(f"Solicitação {request_id} não encontrada.")


class DuplicateActiveRequestError(Exception):
    """Lançada quando já existe solicitação ativa para o mesmo cidadão e serviço."""

    def __init__(self, message: str) -> None:
        super().__init__(message)


class InvalidStatusTransitionError(Exception):
    """Lançada quando uma transição de status não é permitida pelas regras de negócio."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
