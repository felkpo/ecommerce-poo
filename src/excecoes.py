"""Exceções personalizadas para o sistema de E-commerce."""


class EstoqueInsuficienteError(Exception):
    """Lançada quando a quantidade solicitada excede o estoque disponível."""
    def __init__(self, produto, quantidade_solicitada, quantidade_disponivel):
        self.produto = produto
        self.quantidade_solicitada = quantidade_solicitada
        self.quantidade_disponivel = quantidade_disponivel
        super().__init__(
            f"Estoque insuficiente para '{produto}': "
            f"solicitado {quantidade_solicitada}, disponível {quantidade_disponivel}"
        )


class ValorInvalidoError(Exception):
    """Lançada quando um valor monetário ou numérico é inválido."""
    pass


class ClienteNaoEncontradoError(Exception):
    """Lançada quando o CPF não corresponde a nenhum cliente cadastrado."""
    pass

