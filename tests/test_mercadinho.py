
import pytest

from produtos import produtos, cadastrar_produto, listar_produtos
from movimentacoes import movimentar_estoque
from consulta_estoque import consultar_estoque, verificar_estoque_baixo


@pytest.fixture(autouse=True)
def limpar_dados():
    produtos.clear()


def criar_produto():
    return cadastrar_produto(
        nome="Arroz",
        descricao="Pacote de arroz 5kg",
        preco=25.90,
        quantidade=10,
        estoque_minimo=5
    )


def test_cadastrar_produto():
    produto = criar_produto()

    assert produto["id"] == 1
    assert produto["nome"] == "Arroz"
    assert produto["quantidade"] == 10


def test_listar_produtos():
    criar_produto()

    resultado = listar_produtos()

    assert len(resultado) == 1
    assert resultado[0]["nome"] == "Arroz"


def test_registrar_entrada_no_estoque():
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], "entrada", 5)

    assert resultado == "Entrada registrada com sucesso."
    assert produto["quantidade"] == 15


def test_registrar_saida_no_estoque():
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], "saida", 3)

    assert resultado == "Saída registrada com sucesso."
    assert produto["quantidade"] == 7


def test_impedir_saida_com_estoque_insuficiente():
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], "saida", 15)

    assert resultado == "Estoque insuficiente."
    assert produto["quantidade"] == 10


@pytest.mark.parametrize("quantidade", [0, -1, 1.5, "3", True])
def test_rejeitar_quantidade_invalida(quantidade):
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], "entrada", quantidade)

    assert resultado == "Informe uma quantidade inteira e válida."
    assert produto["quantidade"] == 10


def test_rejeitar_tipo_de_movimentacao_invalido():
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], "transferencia", 2)

    assert resultado == "Tipo de movimentação inválido."
    assert produto["quantidade"] == 10


def test_rejeitar_tipo_de_movimentacao_incorreto():
    produto = criar_produto()

    resultado = movimentar_estoque(produto["id"], 123, 2)

    assert resultado == "Tipo de movimentação inválido."


def test_rejeitar_produto_inexistente():
    resultado = movimentar_estoque(999, "entrada", 2)

    assert resultado == "Produto não encontrado."


def test_consultar_estoque():
    criar_produto()

    resultado = consultar_estoque()

    assert len(resultado) == 1
    assert resultado[0]["nome"] == "Arroz"


def test_identificar_estoque_baixo():
    produto = criar_produto()
    produto["quantidade"] = 5

    alertas = verificar_estoque_baixo()

    assert len(alertas) == 1
    assert alertas[0]["produto"] == "Arroz"
    assert alertas[0]["situacao"] == "Estoque baixo"


def test_nao_alertar_estoque_acima_do_minimo():
    criar_produto()

    alertas = verificar_estoque_baixo()

    assert alertas == []
