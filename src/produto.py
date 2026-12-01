"""Módulo de Produtos com herança e encapsulamento."""
from abc import ABC, abstractmethod
from .excecoes import ValorInvalidoError


class Produto(ABC):
    """Classe abstrata base para todos os produtos."""

    def __init__(self, nome: str, preco: float, estoque: int = 0):
        if not nome or not nome.strip():
            raise ValorInvalidoError("Nome do produto não pode ser vazio")
        if preco < 0:
            raise ValorInvalidoError(f"Preço não pode ser negativo: R$ {preco}")
        if estoque < 0:
            raise ValorInvalidoError(f"Estoque não pode ser negativo: {estoque}")

        self.__nome = nome.strip()
        self.__preco = round(preco, 2)
        self.__estoque = estoque

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def preco(self) -> float:
        return self.__preco

    @preco.setter
    def preco(self, valor: float):
        if valor < 0:
            raise ValorInvalidoError(f"Preço não pode ser negativo: R$ {valor}")
        self.__preco = round(valor, 2)

    @property
    def estoque(self) -> int:
        return self.__estoque

    @estoque.setter
    def estoque(self, valor: int):
        if valor < 0:
            raise ValorInvalidoError(f"Estoque não pode ser negativo: {valor}")
        self.__estoque = valor

    def reduzir_estoque(self, quantidade: int):
        from .excecoes import EstoqueInsuficienteError
        if quantidade > self.__estoque:
            raise EstoqueInsuficienteError(self.__nome, quantidade, self.__estoque)
        self.__estoque -= quantidade

    def repor_estoque(self, quantidade: int):
        if quantidade <= 0:
            raise ValorInvalidoError("Quantidade de reposição deve ser positiva")
        self.__estoque += quantidade

    @abstractmethod
    def calcular_preco_final(self) -> float:
        """Calcula o preço final considerando características específicas."""
        pass

    def __str__(self) -> str:
        return f"{self.__nome} | R$ {self.__preco:.2f} | Estoque: {self.__estoque}"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(nome='{self.__nome}', preco={self.__preco})"


class ProdutoFisico(Produto):
    """Produto físico com peso e frete."""

    def __init__(self, nome: str, preco: float, estoque: int, peso: float, frete: float = 0.0):
        super().__init__(nome, preco, estoque)
        if peso <= 0:
            raise ValorInvalidoError(f"Peso deve ser positivo: {peso} kg")
        if frete < 0:
            raise ValorInvalidoError(f"Frete não pode ser negativo: R$ {frete}")
        self.__peso = peso
        self.__frete = frete

    @property
    def peso(self) -> float:
        return self.__peso

    @property
    def frete(self) -> float:
        return self.__frete

    def calcular_preco_final(self) -> float:
        return self.preco + self.__frete

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} | Peso: {self.__peso}kg | Frete: R$ {self.__frete:.2f}"


class ProdutoDigital(Produto):
    """Produto digital com link de download e tamanho."""

    def __init__(self, nome: str, preco: float, link_download: str, tamanho_mb: float):
        super().__init__(nome, preco, estoque=999)  # Digital tem estoque virtual
        if not link_download or not link_download.strip():
            raise ValorInvalidoError("Link de download não pode ser vazio")
        if tamanho_mb <= 0:
            raise ValorInvalidoError(f"Tamanho deve ser positivo: {tamanho_mb} MB")
        self.__link_download = link_download.strip()
        self.__tamanho_mb = tamanho_mb

    @property
    def link_download(self) -> str:
        return self.__link_download

    @property
    def tamanho_mb(self) -> float:
        return self.__tamanho_mb

    def calcular_preco_final(self) -> float:
        return self.preco  # Digital não tem frete

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} | Tamanho: {self.__tamanho_mb}MB"

