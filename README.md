# Sistema de E-commerce - Projeto Final POO

## Descrição
Sistema de loja virtual desenvolvido em Python com Programação Orientada a Objetos.
Projeto final da disciplina de POO - 2ª Série EM - 4º Bimestre (AV2).

## Funcionalidades
- Cadastro de produtos físicos e digitais (herança)
- Gerenciamento de estoque com encapsulamento
- Cadastro de clientes com validação de CPF e email
- Realização de pedidos com verificação de estoque
- Menu interativo para operação do sistema
- Tratamento de exceções personalizadas

## Estrutura do Projeto
```
ecommerce-poo/
├── main.py              # Ponto de entrada com menu interativo
├── src/
│   ├── __init__.py
│   ├── produto.py       # Classes Produto, ProdutoFisico, ProdutoDigital
│   ├── cliente.py       # Classe Cliente
│   ├── pedido.py        # Classes Pedido e ItemPedido
│   ├── loja.py          # Classe LojaVirtual
│   └── excecoes.py      # Exceções personalizadas
├── tests/
│   └── test_sistema.py  # Testes unitários
└── README.md
```

## Como Executar
```bash
python main.py
```

## Requisitos
- Python 3.10+
- Nenhuma biblioteca externa necessária

## Conceitos de POO Aplicados
- **Abstração**: Classe abstrata Produto com método calcular_preco_final()
- **Encapsulamento**: Atributos privados com properties e validações
- **Herança**: ProdutoFisico e ProdutoDigital herdam de Produto
- **Polimorfismo**: calcular_preco_final() tem implementação diferente em cada subclasse
- **Composição**: Pedido contém lista de ItemPedido
- **Exceções Personalizadas**: EstoqueInsuficienteError, ValorInvalidoError

## Autor
Projeto desenvolvido como trabalho acadêmico.

