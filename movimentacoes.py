
from datetime import datetime
from produtos import produtos

historico_movimentacoes = []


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
            quantidade_anterior = produto["quantidade"]

            if tipo == "entrada":
                produto["quantidade"] += quantidade
                mensagem = "Entrada registrada com sucesso."

            else:
                if quantidade > produto["quantidade"]:
                    return "Estoque insuficiente."

                produto["quantidade"] -= quantidade
                mensagem = "Saída registrada com sucesso."

            historico_movimentacoes.append({
                "id_produto": produto["id"],
                "produto": produto["nome"],
                "tipo": tipo,
                "quantidade": quantidade,
                "quantidade_anterior": quantidade_anterior,
                "quantidade_atual": produto["quantidade"],
                "data_hora": datetime.now().strftime("%d/%m/%Y %H:%M")
            })

            return mensagem

    return "Produto não encontrado."


def listar_historico():
    return historico_movimentacoes
