import uuid  # para gerar um identificador único

# JSON do estoque
data = {
    "estoque": [
        {"codigoProduto": 101, "descricaoProduto": "Caneta Azul", "estoque": 150},
        {"codigoProduto": 102, "descricaoProduto": "Caderno Universitário", "estoque": 75},
        {"codigoProduto": 103, "descricaoProduto": "Borracha Branca", "estoque": 200},
        {"codigoProduto": 104, "descricaoProduto": "Lápis Preto HB", "estoque": 320},
        {"codigoProduto": 105, "descricaoProduto": "Marcador de Texto Amarelo", "estoque": 90}
    ]
}

# Função para buscar um produto pelo código
def buscar_produto(codigo):
    for produto in data["estoque"]:
        if produto["codigoProduto"] == codigo:
            return produto
    return None


# Função para registrar movimentação
def movimentar_estoque():
    codigo = int(input("Digite o código do produto: "))
    produto = buscar_produto(codigo)

    if not produto:
        print("❌ Produto não encontrado!")
        return

    print(f"\nProduto: {produto['descricaoProduto']}")
    print(f"Estoque atual: {produto['estoque']}")

    tipo = input("\nTipo de movimentação (E para Entrada / S para Saída): ").upper()

    if tipo not in ["E", "S"]:
        print("❌ Tipo inválido!")
        return

    quantidade = int(input("Quantidade da movimentação: "))

    descricao = input("Descrição da movimentação: ")

    movimento_id = uuid.uuid4()  # gera um identificador único

    # Processamento da movimentação
    if tipo == "E":
        produto["estoque"] += quantidade
    else:
        if quantidade > produto["estoque"]:
            print("❌ Estoque insuficiente para saída!")
            return
        produto["estoque"] -= quantidade

    # Resultado final
    print("\n✔ Movimentação registrada com sucesso!")
    print(f"ID da Movimentação: {movimento_id}")
    print(f"Descrição: {descricao}")
    print(f"Estoque final do produto '{produto['descricaoProduto']}': {produto['estoque']}")


# Programa principal
movimentar_estoque()