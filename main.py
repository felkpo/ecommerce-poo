"""
Sistema de E-commerce - Projeto Final POO
2ª Série EM - 4º Bimestre - AV2
"""
import sys
from src.loja import LojaVirtual
from src.produto import Produto, ProdutoFisico, ProdutoDigital
from src.cliente import Cliente
from src.pedido import Pedido
from src.excecoes import EstoqueInsuficienteError, ValorInvalidoError


def exibir_menu():
    print("\n" + "="*50)
    print("       SISTEMA DE E-COMMERCE")
    print("="*50)
    print("1. Cadastrar produto físico")
    print("2. Cadastrar produto digital")
    print("3. Listar produtos")
    print("4. Cadastrar cliente")
    print("5. Realizar pedido")
    print("6. Listar pedidos")
    print("7. Buscar produto por nome")
    print("8. Sair")
    print("-"*50)


def cadastrar_produto_fisico(loja):
    try:
        nome = input("Nome do produto: ")
        preco = float(input("Preço: R$ "))
        estoque = int(input("Quantidade em estoque: "))
        peso = float(input("Peso (kg): "))
        frete = float(input("Frete: R$ "))
        
        produto = ProdutoFisico(nome, preco, estoque, peso, frete)
        loja.adicionar_produto(produto)
        print(f"✓ Produto '{nome}' cadastrado com sucesso!")
    except ValueError as e:
        print(f"✗ Erro de entrada: {e}")
    except Exception as e:
        print(f"✗ Erro ao cadastrar: {e}")


def cadastrar_produto_digital(loja):
    try:
        nome = input("Nome do produto: ")
        preco = float(input("Preço: R$ "))
        link_download = input("Link de download: ")
        tamanho_mb = float(input("Tamanho (MB): "))
        
        produto = ProdutoDigital(nome, preco, link_download, tamanho_mb)
        loja.adicionar_produto(produto)
        print(f"✓ Produto digital '{nome}' cadastrado com sucesso!")
    except ValueError as e:
        print(f"✗ Erro de entrada: {e}")
    except Exception as e:
        print(f"✗ Erro ao cadastrar: {e}")


def realizar_pedido(loja):
    try:
        cpf = input("CPF do cliente: ")
        cliente = loja.buscar_cliente(cpf)
        if not cliente:
            print("✗ Cliente não encontrado. Cadastre primeiro.")
            return
        
        print("\nProdutos disponíveis:")
        for i, p in enumerate(loja.listar_produtos(), 1):
            print(f"  {i}. {p.nome} - R$ {p.preco:.2f} (Estoque: {p.estoque})")
        
        idx = int(input("Número do produto: ")) - 1
        produtos = loja.listar_produtos()
        if idx < 0 or idx >= len(produtos):
            raise ValorInvalidoError("Número de produto inválido")
        
        qtd = int(input("Quantidade: "))
        pedido = loja.realizar_pedido(cliente, [produtos[idx]], [qtd])
        print(f"✓ Pedido #{pedido.id} realizado! Total: R$ {pedido.total:.2f}")
    except EstoqueInsuficienteError as e:
        print(f"✗ {e}")
    except ValorInvalidoError as e:
        print(f"✗ {e}")
    except Exception as e:
        print(f"✗ Erro: {e}")


def main():
    loja = LojaVirtual("Minha Loja Virtual")
    
    # Dados de exemplo para demonstração
    try:
        p1 = ProdutoFisico("Fone Bluetooth", 15.90, 50, 0.02, 5.0)
        p2 = ProdutoDigital("E-book Python", 29.90, "https://exemplo.com/ebook", 2.5)
        loja.adicionar_produto(p1)
        loja.adicionar_produto(p2)
        c1 = Cliente("João Silva", "123.456.789-00", "joao@email.com")
        loja.cadastrar_cliente(c1)
    except Exception:
        pass
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            cadastrar_produto_fisico(loja)
        elif opcao == "2":
            cadastrar_produto_digital(loja)
        elif opcao == "3":
            produtos = loja.listar_produtos()
            if not produtos:
                print("Nenhum produto cadastrado.")
            else:
                print("\n--- Catálogo ---")
                for p in produtos:
                    print(f"  • {p}")
        elif opcao == "4":
            try:
                nome = input("Nome: ")
                cpf = input("CPF: ")
                email = input("Email: ")
                cliente = Cliente(nome, cpf, email)
                loja.cadastrar_cliente(cliente)
                print(f"✓ Cliente '{nome}' cadastrado!")
            except Exception as e:
                print(f"✗ Erro: {e}")
        elif opcao == "5":
            realizar_pedido(loja)
        elif opcao == "6":
            pedidos = loja.listar_pedidos()
            if not pedidos:
                print("Nenhum pedido registrado.")
            else:
                print("\n--- Pedidos ---")
                for ped in pedidos:
                    print(f"  {ped}")
        elif opcao == "7":
            termo = input("Buscar: ")
            resultados = loja.buscar_produto(termo)
            if resultados:
                for p in resultados:
                    print(f"  • {p}")
            else:
                print("Nenhum produto encontrado.")
        elif opcao == "8":
            print("Obrigado por usar o sistema!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()

