
produtos = []

def cadastrar_produto(nome, descricao, preco, quantidade, estoque_minimo):
    produto = {
        "id": len(produtos) + 1,
        "nome": nome,
        "descricao": descricao,
        "preco": preco,
        "quantidade": quantidade,
        "estoque_minimo": estoque_minimo
    }

    produtos.append(produto)
    return produto

def listar_produtos():
    return produtos
