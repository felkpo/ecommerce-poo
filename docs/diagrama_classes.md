# Diagrama de Classes UML

## Visualizacao

Copie o codigo abaixo em https://mermaid.live para visualizar o diagrama.

```mermaid
classDiagram
    class Produto {
        <<abstract>>
        -__nome: str
        -__preco: float
        -__estoque: int
        +nome: str
        +preco: float
        +estoque: int
        +reduzir_estoque(qtd: int)
        +repor_estoque(qtd: int)
        +calcular_preco_final()* float
    }

    class ProdutoFisico {
        -__peso: float
        -__frete: float
        +peso: float
        +frete: float
        +calcular_preco_final() float
    }

    class ProdutoDigital {
        -__link_download: str
        -__tamanho_mb: float
        +link_download: str
        +tamanho_mb: float
        +calcular_preco_final() float
    }

    class Cliente {
        -__nome: str
        -__cpf: str
        -__email: str
        -__historico_pedidos: list
        +nome: str
        +cpf: str
        +email: str
        +adicionar_pedido(pedido)
    }

    class ItemPedido {
        -__produto: Produto
        -__quantidade: int
        -__preco_unitario: float
        +subtotal: float
    }

    class Pedido {
        -__id: int
        -__cliente: Cliente
        -__itens: list~ItemPedido~
        -__data: datetime
        -__status: str
        +total: float
        +cancelar()
    }

    class LojaVirtual {
        -__nome: str
        -__produtos: list~Produto~
        -__clientes: list~Cliente~
        -__pedidos: list~Pedido~
        +adicionar_produto(produto)
        +cadastrar_cliente(cliente)
        +buscar_cliente(cpf) Cliente
        +realizar_pedido(cliente, produtos, qtds) Pedido
        +buscar_produto(termo) list
    }

    class EstoqueInsuficienteError {
        +produto: str
        +quantidade_solicitada: int
        +quantidade_disponivel: int
    }

    class ValorInvalidoError

    Produto <|-- ProdutoFisico : heranca
    Produto <|-- ProdutoDigital : heranca
    Pedido *-- ItemPedido : composicao
    ItemPedido --> Produto : referencia
    Pedido --> Cliente : associacao
    Cliente o-- Pedido : historico
    LojaVirtual o-- Produto : agregacao
    LojaVirtual o-- Cliente : agregacao
    LojaVirtual o-- Pedido : agregacao
    Produto ..> EstoqueInsuficienteError : lanca
    Produto ..> ValorInvalidoError : lanca
```

## Relacionamentos

| Classe A | Tipo | Classe B | Cardinalidade | Justificativa |
|---|---|---|---|---|
| Produto | Heranca | ProdutoFisico | 1:N | ProdutoFisico especializa Produto com peso e frete |
| Produto | Heranca | ProdutoDigital | 1:N | ProdutoDigital especializa Produto com link e tamanho |
| Pedido | Composicao | ItemPedido | 1:N | Itens so existem dentro de um pedido |
| ItemPedido | Associacao | Produto | N:1 | Cada item referencia um produto do catalogo |
| Pedido | Associacao | Cliente | N:1 | Todo pedido pertence a um cliente |
| Cliente | Agregacao | Pedido | 1:N | Cliente mantem historico de pedidos |
| LojaVirtual | Agregacao | Produto | 1:N | Loja gerencia catalogo de produtos |
| LojaVirtual | Agregacao | Cliente | 1:N | Loja gerencia base de clientes |
| LojaVirtual | Agregacao | Pedido | 1:N | Loja registra todos os pedidos |
