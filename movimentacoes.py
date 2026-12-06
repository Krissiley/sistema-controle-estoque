
from produtos import produtos


def movimentar_estoque(id_produto, tipo, quantidade):
    if (
        not isinstance(quantidade, int)
        or isinstance(quantidade, bool)
        or quantidade <= 0
    ):
        return "Informe uma quantidade inteira e válida."

    if not isinstance(tipo, str):
        return "Tipo de movimentação inválido."

    tipo = tipo.strip().lower()

    if tipo not in ["entrada", "saida"]:
        return "Tipo de movimentação inválido."

    for produto in produtos:
        if produto["id"] == id_produto:
            if tipo == "entrada":
                produto["quantidade"] += quantidade
                return "Entrada registrada com sucesso."

            if quantidade > produto["quantidade"]:
                return "Estoque insuficiente."

            produto["quantidade"] -= quantidade
            return "Saída registrada com sucesso."

    return "Produto não encontrado."
