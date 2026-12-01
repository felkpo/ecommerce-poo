"""Módulo de Pedido com composição e cálculo de total."""
from datetime import datetime
from .excecoes import EstoqueInsuficienteError


class ItemPedido:
    """Representa um item dentro de um pedido (composição)."""

    def __init__(self, produto, quantidade: int):
        self.__produto = produto
        self.__quantidade = quantidade
        self.__preco_unitario = produto.calcular_preco_final()

    @property
    def produto(self):
        return self.__produto

    @property
    def quantidade(self) -> int:
        return self.__quantidade

    @property
    def subtotal(self) -> float:
        return self.__preco_unitario * self.__quantidade

    def __str__(self) -> str:
        return f"{self.__produto.nome} x{self.__quantidade} = R$ {self.subtotal:.2f}"


class Pedido:
    """Pedido realizado por um cliente, contendo múltiplos itens."""

    _contador_id = 1000

    def __init__(self, cliente, produtos: list, quantidades: list):
        if len(produtos) != len(quantidades):
            raise ValueError("Listas de produtos e quantidades devem ter mesmo tamanho")
        if not produtos:
            raise ValueError("Pedido deve conter pelo menos um produto")

        # Valida estoque antes de criar o pedido
        for prod, qtd in zip(produtos, quantidades):
            if qtd <= 0:
                from .excecoes import ValorInvalidoError
                raise ValorInvalidoError(f"Quantidade deve ser positiva: {qtd}")
            if qtd > prod.estoque:
                raise EstoqueInsuficienteError(prod.nome, qtd, prod.estoque)

        # Reduz estoque após validação
        for prod, qtd in zip(produtos, quantidades):
            prod.reduzir_estoque(qtd)

        Pedido._contador_id += 1
        self.__id = Pedido._contador_id
        self.__cliente = cliente
        self.__itens = [ItemPedido(p, q) for p, q in zip(produtos, quantidades)]
        self.__data = datetime.now()
        self.__status = "Confirmado"

        # Adiciona ao histórico do cliente
        cliente.adicionar_pedido(self)

    @property
    def id(self) -> int:
        return self.__id

    @property
    def cliente(self):
        return self.__cliente

    @property
    def itens(self) -> list:
        return self.__itens.copy()

    @property
    def data(self) -> datetime:
        return self.__data

    @property
    def status(self) -> str:
        return self.__status

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.__itens)

    def cancelar(self):
        """Cancela o pedido e devolve o estoque (polimorfismo no produto)."""
        if self.__status == "Cancelado":
            return
        for item in self.__itens:
            item.produto.repor_estoque(item.quantidade)
        self.__status = "Cancelado"

    def __str__(self) -> str:
        itens_str = ", ".join(str(i) for i in self.__itens)
        return (f"Pedido #{self.__id} | {self.__cliente.nome} | "
                f"{self.__data.strftime('%d/%m/%Y %H:%M')} | "
                f"Total: R$ {self.total:.2f} | {self.__status}")

    def __repr__(self) -> str:
        return f"Pedido(id={self.__id}, total={self.total:.2f})"

