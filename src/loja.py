"""Módulo LojaVirtual - classe principal de integração."""
from .produto import Produto
from .cliente import Cliente
from .pedido import Pedido
from .excecoes import ClienteNaoEncontradoError


class LojaVirtual:
    """Gerencia produtos, clientes e pedidos da loja."""

    def __init__(self, nome: str):
        self.__nome = nome
        self.__produtos: list[Produto] = []
        self.__clientes: list[Cliente] = []
        self.__pedidos: list[Pedido] = []

    @property
    def nome(self) -> str:
        return self.__nome

    def adicionar_produto(self, produto: Produto):
        if not isinstance(produto, Produto):
            raise TypeError("Objeto deve ser instância de Produto")
        self.__produtos.append(produto)

    def cadastrar_cliente(self, cliente: Cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("Objeto deve ser instância de Cliente")
        # Verifica duplicidade por CPF
        for c in self.__clientes:
            if c.cpf == cliente.cpf:
                raise ValueError(f"Cliente com CPF {cliente.cpf} já cadastrado")
        self.__clientes.append(cliente)

    def buscar_cliente(self, cpf: str) -> Cliente | None:
        cpf_limpo = cpf.replace(".", "").replace("-", "").strip()
        for c in self.__clientes:
            if c.cpf == cpf_limpo:
                return c
        return None

    def listar_produtos(self) -> list[Produto]:
        return self.__produtos.copy()

    def buscar_produto(self, termo: str) -> list[Produto]:
        termo_lower = termo.lower()
        return [p for p in self.__produtos if termo_lower in p.nome.lower()]

    def realizar_pedido(self, cliente: Cliente, produtos: list, quantidades: list) -> Pedido:
        pedido = Pedido(cliente, produtos, quantidades)
        self.__pedidos.append(pedido)
        return pedido

    def listar_pedidos(self) -> list[Pedido]:
        return self.__pedidos.copy()

    def __str__(self) -> str:
        return (f"{self.__nome} | Produtos: {len(self.__produtos)} | "
                f"Clientes: {len(self.__clientes)} | Pedidos: {len(self.__pedidos)}")

