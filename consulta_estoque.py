
from produtos import listar_produtos

def consultar_estoque():
    return listar_produtos()

def verificar_estoque_baixo():
    alertas = []

    for produto in listar_produtos():
        if produto["quantidade"] <= produto["estoque_minimo"]:
            alertas.append({
                "produto": produto["nome"],
                "quantidade_atual": produto["quantidade"],
                "estoque_minimo": produto["estoque_minimo"],
                "situacao": "Estoque baixo"
            })

    return alertas
