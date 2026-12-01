"""Testes unitários do sistema de E-commerce."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.produto import ProdutoFisico, ProdutoDigital
from src.cliente import Cliente
from src.pedido import Pedido
from src.loja import LojaVirtual
from src.excecoes import EstoqueInsuficienteError, ValorInvalidoError


def test_produto_fisico():
    p = ProdutoFisico("Celular", 1500.0, 10, 0.2, 15.0)
    assert p.nome == "Celular"
    assert p.preco == 1500.0
    assert p.calcular_preco_final() == 1515.0
    print("✓ test_produto_fisico passou")


def test_produto_digital():
    p = ProdutoDigital("E-book", 29.90, "https://ex.com/book", 5.0)
    assert p.calcular_preco_final() == 29.90
    assert p.estoque == 999
    print("✓ test_produto_digital passou")


def test_validacao_preco_negativo():
    try:
        ProdutoFisico("Teste", -10, 5, 0.1, 0)
        assert False, "Deveria lançar exceção"
    except ValorInvalidoError:
        print("✓ test_validacao_preco_negativo passou")


def test_cliente_validacao_cpf():
    try:
        Cliente("João", "123", "joao@email.com")
        assert False, "Deveria lançar exceção"
    except ValorInvalidoError:
        print("✓ test_cliente_validacao_cpf passou")


def test_pedido_reduz_estoque():
    p = ProdutoFisico("Fone", 10.0, 5, 0.01, 2.0)
    c = Cliente("Maria", "12345678901", "maria@email.com")
    pedido = Pedido(c, [p], [3])
    assert p.estoque == 2
    assert pedido.total == 36.0  # (10+2)*3
    print("✓ test_pedido_reduz_estoque passou")


def test_estoque_insuficiente():
    p = ProdutoFisico("Cabo", 5.0, 2, 0.01, 1.0)
    c = Cliente("Pedro", "98765432100", "pedro@email.com")
    try:
        Pedido(c, [p], [5])
        assert False, "Deveria lançar exceção"
    except EstoqueInsuficienteError:
        print("✓ test_estoque_insuficiente passou")


def test_loja_busca_produto():
    loja = LojaVirtual("Teste")
    loja.adicionar_produto(ProdutoFisico("Mouse", 25.0, 10, 0.1, 5.0))
    loja.adicionar_produto(ProdutoDigital("Curso", 99.0, "link", 500.0))
    resultados = loja.buscar_produto("mouse")
    assert len(resultados) == 1
    assert resultados[0].nome == "Mouse"
    print("✓ test_loja_busca_produto passou")


if __name__ == "__main__":
    test_produto_fisico()
    test_produto_digital()
    test_validacao_preco_negativo()
    test_cliente_validacao_cpf()
    test_pedido_reduz_estoque()
    test_estoque_insuficiente()
    test_loja_busca_produto()
    print("\n=== Todos os testes passaram! ===")

"""Testes unitarios do sistema de E-commerce."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.produto import ProdutoFisico, ProdutoDigital
from src.cliente import Cliente
from src.pedido import Pedido
from src.loja import LojaVirtual
from src.excecoes import EstoqueInsuficienteError, ValorInvalidoError


def test_produto_fisico():
    p = ProdutoFisico("Celular", 1500.0, 10, 0.2, 15.0)
    assert p.nome == "Celular"
    assert p.preco == 1500.0
    assert p.calcular_preco_final() == 1515.0
    print("[OK] test_produto_fisico")


def test_produto_digital():
    p = ProdutoDigital("E-book", 29.90, "https://ex.com/book", 5.0)
    assert p.calcular_preco_final() == 29.90
    assert p.estoque == 999
    print("[OK] test_produto_digital")


def test_validacao_preco_negativo():
    try:
        ProdutoFisico("Teste", -10, 5, 0.1, 0)
        assert False, "Deveria lancar excecao"
    except ValorInvalidoError:
        print("[OK] test_validacao_preco_negativo")


def test_cliente_validacao_cpf():
    try:
        Cliente("Joao", "123", "joao@email.com")
        assert False, "Deveria lancar excecao"
    except ValorInvalidoError:
        print("[OK] test_cliente_validacao_cpf")


def test_pedido_reduz_estoque():
    p = ProdutoFisico("Fone", 10.0, 5, 0.01, 2.0)
    c = Cliente("Maria", "12345678901", "maria@email.com")
    pedido = Pedido(c, [p], [3])
    assert p.estoque == 2
    assert pedido.total == 36.0  # (10+2)*3
    print("[OK] test_pedido_reduz_estoque")


def test_estoque_insuficiente():
    p = ProdutoFisico("Cabo", 5.0, 2, 0.01, 1.0)
    c = Cliente("Pedro", "98765432100", "pedro@email.com")
    try:
        Pedido(c, [p], [5])
        assert False, "Deveria lancar excecao"
    except EstoqueInsuficienteError:
        print("[OK] test_estoque_insuficiente")


def test_loja_busca_produto():
    loja = LojaVirtual("Teste")
    loja.adicionar_produto(ProdutoFisico("Mouse", 25.0, 10, 0.1, 5.0))
    loja.adicionar_produto(ProdutoDigital("Curso", 99.0, "link", 500.0))
    resultados = loja.buscar_produto("mouse")
    assert len(resultados) == 1
    assert resultados[0].nome == "Mouse"
    print("[OK] test_loja_busca_produto")


if __name__ == "__main__":
    test_produto_fisico()
    test_produto_digital()
    test_validacao_preco_negativo()
    test_cliente_validacao_cpf()
    test_pedido_reduz_estoque()
    test_estoque_insuficiente()
    test_loja_busca_produto()
    print("")
    print("=== Todos os 7 testes passaram! ===")

