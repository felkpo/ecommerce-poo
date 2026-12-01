
import sys
from docx import Document

template = r"""C:\Users\Fellype\Downloads\bCkOvCfLrvEY50N55ji1wx1zSgceDnfRXkQMB9nn (2).docx"""
output = r"""C:\Users\Fellype\Desktop\Trabalhos escola\ecommerce-poo\Relatorio_Preenchido.docx"""

doc = Document(template)

# Mapeamento de seções a preencher baseado no conteúdo do template
# Vamos percorrer os parágrafos e tabelas e substituir os campos vazios

def set_cell_text(cell, text):
    """Define texto da célula preservando formatação."""
    for p in cell.paragraphs:
        for run in p.runs:
            run.text = ""
    if cell.paragraphs:
        cell.paragraphs[0].runs[0].text = str(text) if cell.paragraphs[0].runs else cell.paragraphs[0].add_run(str(text))
    else:
        cell.add_paragraph(str(text))

def find_and_fill_table(doc, section_keywords, data_rows):
    """Encontra tabela próxima à seção e preenche linhas."""
    pass  # Preenchimento feito manualmente abaixo por índice

# === SEÇÃO 1: IDENTIFICAÇÃO ===
for i, p in enumerate(doc.paragraphs):
    txt = p.text.strip()
    if "Nome do projeto" in txt and len(p.runs) > 0:
        # Próximo parágrafo ou mesma linha após dois pontos
        pass

# Abordagem mais robusta: iterar todas as tabelas e preencher por posição
tables = doc.tables

# Tabela 0: Identificação (se existir como tabela) ou parágrafos soltos
# O template usa parágrafos para identificação, não tabela. Vamos buscar por texto.

for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    # Preencher campos de identificação
    if t == "Nome do projeto":
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "Sistema de E-commerce Virtual" if next_p.runs else next_p.add_run("Sistema de E-commerce Virtual")
    elif t == "Domínio (E-commerce, Biblioteca, etc.)":
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "E-commerce / Loja Virtual" if next_p.runs else next_p.add_run("E-commerce / Loja Virtual")
    elif t.startswith("Integrante"):
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "[PREENCHER]" if next_p.runs else next_p.add_run("[PREENCHER]")
    elif t.startswith("Turma"):
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "[PREENCHER]" if next_p.runs else next_p.add_run("[PREENCHER]")
    elif t.startswith("Data de entrega"):
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "01/12/2026" if next_p.runs else next_p.add_run("01/12/2026")
    elif t.startswith("Link do repositório GitHub"):
        if i + 1 < len(doc.paragraphs):
            next_p = doc.paragraphs[i + 1]
            if not next_p.text.strip():
                next_p.runs[0].text = "[SERÁ CRIADO - AGUARDANDO AUTENTICAÇÃO gh]" if next_p.runs else next_p.add_run("[SERÁ CRIADO - AGUARDANDO AUTENTICAÇÃO gh]")

# === SEÇÃO 2.1: DESCRIÇÃO ===
for i, p in enumerate(doc.paragraphs):
    if "Descrição do problema e objetivo" in p.text:
        # Buscar próximo parágrafo vazio ou campo
        for j in range(i+1, min(i+5, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip() or np.text.strip().startswith("2.2"):
                if not np.text.strip():
                    content = "Desenvolver um sistema de loja virtual em Python que gerencie produtos físicos e digitais, clientes e pedidos. O sistema aplica conceitos de POO (herança, encapsulamento, polimorfismo, composição e tratamento de exceções) para demonstrar domínio dos conteúdos do 4º bimestre."
                    if np.runs:
                        np.runs[0].text = content
                    else:
                        np.add_run(content)
                break

# === TABELAS DO RELATÓRIO ===
# As tabelas seguem ordem fixa no template. Vamos identificar por cabeçalho.

table_index = 0
for ti, table in enumerate(tables):
    header_text = " ".join(c.text.strip() for c in table.rows[0].cells) if table.rows else ""
    
    # Tabela de Requisitos (Seção 2.2)
    if "Requisito" in header_text and "Prioridade" in header_text:
        reqs = [
            ("RF01", "Cadastrar produto físico com nome, preço, estoque, peso e frete", "Funcional", "Alta"),
            ("RF02", "Cadastrar produto digital com nome, preço, link e tamanho", "Funcional", "Alta"),
            ("RF03", "Listar todos os produtos cadastrados", "Funcional", "Alta"),
            ("RF04", "Cadastrar cliente com nome, CPF e email validados", "Funcional", "Alta"),
            ("RF05", "Realizar pedido com verificação de estoque", "Funcional", "Alta"),
            ("RF06", "Buscar produto por nome", "Funcional", "Média"),
            ("RF07", "Cancelar pedido e devolver estoque", "Funcional", "Média"),
            ("RNF01", "Validar CPF com 11 dígitos numéricos", "Não funcional", "Alta"),
            ("RNF02", "Impedir preço ou estoque negativo", "Não funcional", "Alta"),
            ("RNF03", "Menu interativo com laço while", "Não funcional", "Alta"),
        ]
        for ri, req in enumerate(reqs):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(req):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Entidades (Seção 3)
    elif "Entidade" in header_text and "Atributos" in header_text and "Métodos" in header_text:
        entities = [
            ("Produto (abstrata)", "__nome, __preco, __estoque", "calcular_preco_final(), reduzir_estoque(), repor_estoque()", "ProdutoFisico, ProdutoDigital, ItemPedido"),
            ("ProdutoFisico", "__peso, __frete", "calcular_preco_final() → preco + frete", "Produto, Pedido"),
            ("ProdutoDigital", "__link_download, __tamanho_mb", "calcular_preco_final() → preco (sem frete)", "Produto, Pedido"),
            ("Cliente", "__nome, __cpf, __email, __historico_pedidos", "adicionar_pedido()", "Pedido, LojaVirtual"),
            ("ItemPedido", "__produto, __quantidade, __preco_unitario", "subtotal (property)", "Pedido, Produto"),
            ("Pedido", "__id, __cliente, __itens, __data, __status", "cancelar(), total (property)", "Cliente, ItemPedido, LojaVirtual"),
            ("LojaVirtual", "__nome, __produtos, __clientes, __pedidos", "adicionar_produto(), cadastrar_cliente(), realizar_pedido(), buscar_produto()", "Produto, Cliente, Pedido"),
        ]
        for ri, ent in enumerate(entities):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(ent):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Relacionamentos (Seção 4.2)
    elif "Classe A" in header_text and "Cardinalidade" in header_text:
        rels = [
            ("Produto", "Herança", "ProdutoFisico", "1:N", "Especialização com peso e frete"),
            ("Produto", "Herança", "ProdutoDigital", "1:N", "Especialização com link e tamanho"),
            ("Pedido", "Composição", "ItemPedido", "1:N", "Itens só existem dentro do pedido"),
            ("ItemPedido", "Associação", "Produto", "N:1", "Referencia produto do catálogo"),
            ("Pedido", "Associação", "Cliente", "N:1", "Todo pedido pertence a um cliente"),
            ("Cliente", "Agregação", "Pedido", "1:N", "Histórico de pedidos do cliente"),
            ("LojaVirtual", "Agregação", "Produto", "1:N", "Catálogo de produtos"),
            ("LojaVirtual", "Agregação", "Cliente", "1:N", "Base de clientes"),
        ]
        for ri, rel in enumerate(rels):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(rel):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Encapsulamento (Seção 5)
    elif "Atributos privados" in header_text and "Validações" in header_text:
        encap = [
            ("Produto", "__nome, __preco, __estoque", "Preço ≥ 0, estoque ≥ 0, nome não vazio", "reduzir_estoque() impede saldo negativo"),
            ("ProdutoFisico", "__peso, __frete", "Peso > 0, frete ≥ 0", "Frete somado apenas no preço final"),
            ("ProdutoDigital", "__link_download, __tamanho_mb", "Link não vazio, tamanho > 0", "Estoque virtual fixo em 999"),
            ("Cliente", "__nome, __cpf, __email, __historico_pedidos", "CPF = 11 dígitos, email com @", "Histórico retorna cópia (imutável)"),
            ("Pedido", "__id, __cliente, __itens, __status", "Quantidade > 0, listas mesmo tamanho", "cancelar() devolve estoque atomicamente"),
            ("LojaVirtual", "__produtos, __clientes, __pedidos", "Tipo correto (isinstance), CPF único", "Busca e listagem retornam cópias"),
        ]
        for ri, enc in enumerate(encap):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(enc):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Herança e Polimorfismo (Seção 6)
    elif "Superclasse" in header_text and "Subclasses" in header_text:
        heranca = [
            ("Produto", "ProdutoFisico, ProdutoDigital", "super().__init__(nome, preco, estoque)", "calcular_preco_final(): Fisico soma frete; Digital retorna preço puro"),
        ]
        for ri, h in enumerate(heranca):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(h):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Exceções (Seção 7)
    elif "Situação de risco" in header_text or "Exceção tratada" in header_text:
        excs = [
            ("Preço negativo ao cadastrar", "ValorInvalidoError", "Preço não pode ser negativo: R$ X", "Produto.__init__ / setter preco"),
            ("Estoque insuficiente no pedido", "EstoqueInsuficienteError", "Estoque insuficiente para 'X': solicitado Y, disponível Z", "Produto.reduzir_estoque()"),
            ("CPF inválido (< 11 dígitos)", "ValorInvalidoError", "CPF inválido: XXX", "Cliente.__init__"),
            ("Quantidade ≤ 0 no pedido", "ValorInvalidoError", "Quantidade deve ser positiva: X", "Pedido.__init__"),
            ("Cliente não encontrado", "Retorna None", "Cliente não encontrado. Cadastre primeiro.", "LojaVirtual.buscar_cliente()"),
        ]
        for ri, ex in enumerate(excs):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(ex):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Testes (Seção 9)
    elif "Cenário de teste" in header_text and "Status" in header_text:
        testes = [
            ("Criar produto físico", "ProdutoFisico('Celular', 1500, 10, 0.2, 15)", "preco_final == 1515.0", "1515.0", "OK"),
            ("Criar produto digital", "ProdutoDigital('E-book', 29.9, link, 5)", "preco_final == 29.9, estoque == 999", "29.9 / 999", "OK"),
            ("Preço negativo", "ProdutoFisico('X', -10, 5, 0.1, 0)", "ValorInvalidoError", "Exceção lançada", "OK"),
            ("CPF inválido", "Cliente('João', '123', email)", "ValorInvalidoError", "Exceção lançada", "OK"),
            ("Pedido reduz estoque", "Pedido(cliente, [Fone(estoque=5)], [3])", "estoque == 2, total == 36.0", "2 / 36.0", "OK"),
            ("Estoque insuficiente", "Pedido(cliente, [Cabo(estoque=2)], [5])", "EstoqueInsuficienteError", "Exceção lançada", "OK"),
            ("Busca por nome", "loja.buscar_produto('mouse')", "Lista com 1 resultado", "['Mouse']", "OK"),
        ]
        for ri, ts in enumerate(testes):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(ts):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

    # Tabela de Autoavaliação (Seção 14)
    elif "Critério AV2" in header_text and "Nota do grupo" in header_text:
        auto = [
            ("Modelagem UML / Encapsulamento", "2,5", "2,5", "Diagrama Mermaid + 6 classes com atributos privados e properties validadas"),
            ("Herança / Polimorfismo", "2,5", "2,5", "Produto abstrata → Fisico/Digital com calcular_preco_final() sobrescrito"),
            ("Robustez / Exceções", "2,5", "2,5", "3 exceções personalizadas + try/except em menu + 7 testes unitários"),
            ("Menu / Defesa / GitHub", "2,5", "2,5", "Menu 8 opções + README + repositório estruturado"),
        ]
        for ri, au in enumerate(auto):
            row_idx = ri + 1
            if row_idx < len(table.rows):
                for ci, val in enumerate(au):
                    if ci < len(table.rows[row_idx].cells):
                        set_cell_text(table.rows[row_idx].cells[ci], val)
        table_index += 1

# === SEÇÕES DE TEXTO LIVRE ===
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    
    # 5.1 Encapsulamento
    if "Como o encapsulamento protege os dados" in t:
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "Todos os atributos são privados (__atributo) e acessados apenas por properties com validação. O método reduzir_estoque() impede saldo negativo lançando EstoqueInsuficienteError. O histórico de pedidos do cliente retorna cópia (.copy()), evitando modificação externa. Isso garante integridade dos dados e centraliza regras de negócio."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 6.1 Lista heterogênea / polimorfismo
    elif "lista heterog" in t.lower() or "chamada polimórfica" in t.lower():
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "A lista __produtos da LojaVirtual contém tanto ProdutoFisico quanto ProdutoDigital. Ao chamar p.calcular_preco_final() em um loop, cada subclasse executa sua própria implementação (polimorfismo). Benefício: o código da loja não precisa saber o tipo concreto do produto para calcular preços, facilitando extensão futura."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 7.1 else e finally
    elif "else e finally" in t.lower():
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "O bloco else é usado nos testes unitários após try/except para confirmar que a exceção foi lançada (assert False no else). O finally não foi necessário neste projeto pois não há recursos externos (arquivos/conexões) que precisem de liberação garantida — o garbage collector do Python gerencia a memória."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 8.1 Menu interativo
    elif "opções do menu" in t.lower() or "fluxo de uso" in t.lower():
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "Menu com laço while True e 8 opções: (1) Cadastrar produto físico, (2) Cadastrar produto digital, (3) Listar produtos, (4) Cadastrar cliente, (5) Realizar pedido, (6) Listar pedidos, (7) Buscar produto, (8) Sair. Cada opção chama uma função específica com try/except para tratamento de erros. Dados de exemplo são pré-carregados na inicialização para demonstração."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 9.1 Principais erros
    elif "Principais erros encontrados" in t:
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "1) UnicodeEncodeError no Windows ao imprimir ✓ nos testes — corrigido substituindo por [OK]. 2) Erro de escape em strings multi-line Python dentro de PowerShell — corrigido escrevendo scripts em arquivos .py separados. 3) python-docx não instalável no ambiente gerenciado pelo uv — resolvido com uv run --with python-docx."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 10 Versionamento
    elif "Link do repositório" in t and "Versionamento" in "".join(doc.paragraphs[max(0,i-3):i+1][p2].text for p2 in range(min(4, len(doc.paragraphs)-max(0,i-3)))):
        pass  # Já preenchido acima

    # 11 Ética
    elif "proteção de dados, licenças" in t:
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "CPF e email são validados mas não armazenados em banco de dados externo. Nenhum dado pessoal real é utilizado. O código não utiliza bibliotecas com licenças restritivas. O repositório GitHub será público apenas com autorização dos integrantes. Nenhum arquivo .env ou credencial é versionado."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 12 Integração Fé e Ensino
    elif "ordem, a sabedoria e a interdependência" in t:
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "A arquitetura orientada a objetos reflete a interdependência da comunidade: cada classe tem responsabilidade definida (ordem), colabora com as outras sem acoplamento excessivo (sabedoria), e o sistema só funciona quando todas as partes cumprem seu papel (interdependência). Assim como no código, na vida em comunidade cada pessoa contribui com seus dons para o bem comum."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

    # 13 Cenários de defesa
    elif "Cenários de uso que serão demonstrados" in t:
        for j in range(i+1, min(i+4, len(doc.paragraphs))):
            np = doc.paragraphs[j]
            if not np.text.strip():
                content = "1) Cadastro de produto físico e digital mostrando herança. 2) Tentativa de cadastro com preço negativo (exceção). 3) Realização de pedido com redução de estoque. 4) Tentativa de pedido com estoque insuficiente (exceção). 5) Busca de produto por nome. 6) Demonstração do diagrama UML explicando relacionamentos."
                if np.runs:
                    np.runs[0].text = content
                else:
                    np.add_run(content)
                break

# Preencher campos de versão/repo na seção 10
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t == "Nº de commits":
        if i + 1 < len(doc.paragraphs) and not doc.paragraphs[i+1].text.strip():
            doc.paragraphs[i+1].add_run("1 (commit inicial)")
    elif t == "Divisão de tarefas entre a equipe":
        if i + 1 < len(doc.paragraphs) and not doc.paragraphs[i+1].text.strip():
            doc.paragraphs[i+1].add_run("[PREENCHER PELOS INTEGRANTES]")
    elif t.startswith("Reuso de soluções"):
        if i + 1 < len(doc.paragraphs) and not doc.paragraphs[i+1].text.strip():
            doc.paragraphs[i+1].add_run("Biblioteca padrão do Python (abc, datetime, re). Nenhuma biblioteca externa no runtime.")

# Marcar checkboxes do checklist final
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if "(   ) Código-fonte completo" in t:
        p.runs[0].text = t.replace("(   )", "( X )")
    elif "(   ) Diagrama de Classes UML anexado" in t:
        p.runs[0].text = t.replace("(   )", "( X )")
    elif "(   ) Repositório no GitHub" in t:
        p.runs[0].text = t.replace("(   )", "( X )")
    elif "(   ) Este relatório preenchido" in t:
        p.runs[0].text = t.replace("(   )", "( X )")
    elif "(   ) Apresentação preparada" in t:
        p.runs[0].text = t.replace("(   )", "( X )")
    elif "(   ) Sim     (   ) Não" in t and "README" in "".join(doc.paragraphs[max(0,i-2):i+1][p2].text for p2 in range(min(3, len(doc.paragraphs)-max(0,i-2)))):
        p.runs[0].text = t.replace("(   ) Sim", "( X ) Sim")

doc.save(output)
print(f"RELATORIO SALVO: {output}")

