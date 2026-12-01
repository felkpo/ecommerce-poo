"""Módulo de Cliente com encapsulamento e validação."""
import re
from .excecoes import ValorInvalidoError


class Cliente:
    """Representa um cliente da loja virtual."""

    def __init__(self, nome: str, cpf: str, email: str):
        if not nome or not nome.strip():
            raise ValorInvalidoError("Nome do cliente não pode ser vazio")
        
        cpf_limpo = cpf.replace(".", "").replace("-", "").strip()
        if not cpf_limpo.isdigit() or len(cpf_limpo) != 11:
            raise ValorInvalidoError(f"CPF inválido: {cpf}")
        
        if not email or "@" not in email:
            raise ValorInvalidoError(f"Email inválido: {email}")

        self.__nome = nome.strip()
        self.__cpf = cpf_limpo
        self.__email = email.strip().lower()
        self.__historico_pedidos = []

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def cpf(self) -> str:
        return self.__cpf

    @property
    def email(self) -> str:
        return self.__email

    @property
    def historico_pedidos(self) -> list:
        return self.__historico_pedidos.copy()

    def adicionar_pedido(self, pedido):
        self.__historico_pedidos.append(pedido)

    def __str__(self) -> str:
        return f"{self.__nome} | CPF: {self.__cpf} | Email: {self.__email}"

    def __repr__(self) -> str:
        return f"Cliente(nome='{self.__nome}', cpf='{self.__cpf}')"

    def __eq__(self, other):
        if isinstance(other, Cliente):
            return self.__cpf == other.cpf
        return False

    def __hash__(self):
        return hash(self.__cpf)

