
from produtos import produtos

def movimentar_estoque(id_produto, tipo, quantidade):
    for produto in produtos:
        if produto["id"] == id_produto:
            if quantidade <= 0:
                return "Informe uma quantidade válida."

            if tipo == "entrada":
                produto["quantidade"] += quantidade
                return "Entrada registrada com sucesso."

            elif tipo == "saida":
                if quantidade > produto["quantidade"]:
                    return "Estoque insuficiente."

                produto["quantidade"] -= quantidade
                return "Saída registrada com sucesso."

            return "Tipo de movimentação inválido."

    return "Produto não encontrado."
