
from flask import Flask, render_template_string, request, redirect, url_for, flash
from produtos import cadastrar_produto, listar_produtos
from movimentacoes import movimentar_estoque, listar_historico
from consulta_estoque import verificar_estoque_baixo

app = Flask(__name__)
app.secret_key = "controle-estoque-mvp"

HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Controle de Estoque | Mercadinho</title>

    <style>
        :root {
            font-size: 16px;
            --fundo: #f3f6f4;
            --cartao: #ffffff;
            --texto: #24352b;
            --principal: #176b45;
            --borda: #dce5df;
        }

        * { box-sizing: border-box; }

        body {
            margin: 0;
            background: var(--fundo);
            color: var(--texto);
            font-family: Arial, sans-serif;
            line-height: 1.6;
        }

        body.alto-contraste {
            --fundo: #000000;
            --cartao: #000000;
            --texto: #ffffff;
            --principal: #ffff00;
            --borda: #ffffff;
        }

        body.alto-contraste .topo,
        body.alto-contraste .botao {
            background: #ffff00;
            color: #000000;
        }

        body.alto-contraste input,
        body.alto-contraste select {
            background: #000000;
            color: #ffffff;
            border: 2px solid #ffffff;
        }

        .topo {
            background: var(--principal);
            color: white;
            padding: 24px 5%;
        }

        .topo h1 { margin: 0; }

        .acessibilidade {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-top: 15px;
        }

        main {
            width: 90%;
            max-width: 1100px;
            margin: 28px auto;
        }

        .cartao {
            background: var(--cartao);
            border: 1px solid var(--borda);
            border-radius: 12px;
            padding: 22px;
            margin-bottom: 22px;
        }

        .colunas {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 20px;
        }

        h2 { margin-top: 0; }

        label {
            display: block;
            font-weight: bold;
            margin-top: 12px;
        }

        input, select {
            width: 100%;
            padding: 11px;
            margin-top: 5px;
            border: 1px solid #9aa99f;
            border-radius: 6px;
            font-size: 1rem;
        }

        button {
            cursor: pointer;
            padding: 11px 16px;
            border: 2px solid transparent;
            border-radius: 6px;
            font-size: 1rem;
            font-weight: bold;
        }

        button:focus, input:focus, select:focus {
            outline: 3px solid #e39b19;
            outline-offset: 2px;
        }

        .botao {
            background: var(--principal);
            color: white;
            margin-top: 16px;
        }

        .botao-acessibilidade {
            background: white;
            color: #17452f;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        th, td {
            text-align: left;
            padding: 12px;
            border-bottom: 1px solid var(--borda);
        }

        .tabela {
            overflow-x: auto;
        }

        .mensagem {
            background: #e4f5e9;
            color: #17452f;
            border: 1px solid #7bb88d;
            padding: 12px;
            border-radius: 6px;
            margin-bottom: 15px;
        }

        .alerta {
            color: #a33a20;
            font-weight: bold;
        }

        footer {
            text-align: center;
            padding: 20px;
        }
    </style>
</head>

<body>
    <header class="topo">
        <h1>Controle de Estoque</h1>
        <p>Organização e acompanhamento dos produtos do mercadinho.</p>

        <div class="acessibilidade" aria-label="Opções de acessibilidade">
            <button class="botao-acessibilidade"
                    type="button" onclick="alterarFonte(1)">
                Aumentar fonte
            </button>

            <button class="botao-acessibilidade"
                    type="button" onclick="alterarFonte(-1)">
                Diminuir fonte
            </button>

            <button class="botao-acessibilidade"
                    id="contraste"
                    type="button"
                    aria-pressed="false"
                    onclick="alternarContraste()">
                Alto contraste
            </button>
        </div>
    </header>

    <main>
        {% with mensagens = get_flashed_messages() %}
            {% for mensagem in mensagens %}
                <div class="mensagem" role="status" aria-live="polite">
                    {{ mensagem }}
                </div>
            {% endfor %}
        {% endwith %}

        <section class="colunas">
            <div class="cartao">
                <h2>Cadastrar produto</h2>

                <form method="POST">
                    <input type="hidden" name="acao" value="cadastrar">

                    <label for="nome">Nome do produto</label>
                    <input id="nome" name="nome" required maxlength="100">

                    <label for="descricao">Descrição</label>
                    <input id="descricao" name="descricao" maxlength="200">

                    <label for="preco">Preço (R$)</label>
                    <input id="preco" name="preco" type="number"
                           min="0" step="0.01" required>

                    <label for="quantidade">Quantidade inicial</label>
                    <input id="quantidade" name="quantidade"
                           type="number" min="0" step="1" required>

                    <label for="minimo">Estoque mínimo</label>
                    <input id="minimo" name="estoque_minimo"
                           type="number" min="0" step="1" required>

                    <button class="botao" type="submit">
                        Cadastrar produto
                    </button>
                </form>
            </div>

            <div class="cartao">
                <h2>Movimentar estoque</h2>

                <form method="POST">
                    <input type="hidden" name="acao" value="movimentar">

                    <label for="produto">Produto</label>
                    <select id="produto" name="id_produto" required>
                        <option value="">Selecione um produto</option>
                        {% for produto in produtos %}
                            <option value="{{ produto.id }}">
                                {{ produto.nome }}
                            </option>
                        {% endfor %}
                    </select>

                    <label for="tipo">Tipo de movimentação</label>
                    <select id="tipo" name="tipo" required>
                        <option value="entrada">Entrada</option>
                        <option value="saida">Saída</option>
                    </select>

                    <label for="qtd_movimento">Quantidade</label>
                    <input id="qtd_movimento" name="quantidade"
                           type="number" min="1" step="1" required>

                    <button class="botao" type="submit">
                        Registrar movimentação
                    </button>
                </form>
            </div>
        </section>

        <section class="cartao">
            <h2>Produtos cadastrados</h2>

            {% if produtos %}
                <div class="tabela">
                    <table>
                        <thead>
                            <tr>
                                <th>Produto</th>
                                <th>Preço</th>
                                <th>Quantidade</th>
                                <th>Estoque mínimo</th>
                            </tr>
                        </thead>

                        <tbody>
                            {% for produto in produtos %}
                                <tr>
                                    <td>{{ produto.nome }}</td>
                                    <td>R$ {{ "%.2f"|format(produto.preco) }}</td>
                                    <td>{{ produto.quantidade }}</td>
                                    <td>{{ produto.estoque_minimo }}</td>
                                </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            {% else %}
                <p>Nenhum produto cadastrado. Utilize o formulário acima.</p>
            {% endif %}
        </section>

        <section class="cartao">
            <h2>Alertas de estoque baixo</h2>

            {% if alertas %}
                {% for alerta in alertas %}
                    <p class="alerta">
                        {{ alerta.produto }}:
                        {{ alerta.quantidade_atual }} unidades.
                        {{ alerta.situacao }}.
                    </p>
                {% endfor %}
            {% else %}
                <p>Nenhum produto com estoque baixo no momento.</p>
            {% endif %}
        </section>

        <section class="cartao">
            <h2>Histórico de movimentações</h2>

            {% if historico %}
                <div class="tabela">
                    <table>
                        <thead>
                            <tr>
                                <th>Produto</th>
                                <th>Operação</th>
                                <th>Quantidade</th>
                                <th>Saldo anterior</th>
                                <th>Saldo atual</th>
                                <th>Data e horário</th>
                            </tr>
                        </thead>

                        <tbody>
                            {% for item in historico|reverse %}
                                <tr>
                                    <td>{{ item.produto }}</td>
                                    <td>
                                        {% if item.tipo == "entrada" %}
                                            Entrada
                                        {% else %}
                                            Saída
                                        {% endif %}
                                    </td>
                                    <td>{{ item.quantidade }}</td>
                                    <td>{{ item.quantidade_anterior }}</td>
                                    <td>{{ item.quantidade_atual }}</td>
                                    <td>{{ item.data_hora }}</td>
                                </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            {% else %}
                <p>Nenhuma movimentação registrada até o momento.</p>
            {% endif %}
        </section>
    </main>

    <footer>
        <p>Sistema de Controle de Estoque | Projeto de Software</p>
    </footer>

    <script>
        let tamanhoFonte = 16;

        function alterarFonte(valor) {
            tamanhoFonte += valor;

            if (tamanhoFonte < 12) tamanhoFonte = 12;
            if (tamanhoFonte > 24) tamanhoFonte = 24;

            document.documentElement.style.fontSize =
                tamanhoFonte + "px";
        }

        function alternarContraste() {
            const ativo = document.body.classList.toggle("alto-contraste");
            const botao = document.getElementById("contraste");

            botao.setAttribute("aria-pressed", ativo);
        }
    </script>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        acao = request.form.get("acao")

        try:
            if acao == "cadastrar":
                nome = request.form.get("nome", "").strip()
                descricao = request.form.get("descricao", "").strip()
                preco = float(request.form.get("preco", ""))
                quantidade = int(request.form.get("quantidade", ""))
                minimo = int(request.form.get("estoque_minimo", ""))

                if not nome or preco < 0 or quantidade < 0 or minimo < 0:
                    raise ValueError

                cadastrar_produto(nome, descricao, preco, quantidade, minimo)
                flash("Produto cadastrado com sucesso!")

            elif acao == "movimentar":
                id_produto = int(request.form.get("id_produto", ""))
                tipo = request.form.get("tipo", "")
                quantidade = int(request.form.get("quantidade", ""))

                resultado = movimentar_estoque(
                    id_produto, tipo, quantidade
                )
                flash(resultado)

        except (ValueError, TypeError):
            flash("Dados inválidos. Confira as informações preenchidas.")

        return redirect(url_for("inicio"))

    produtos = listar_produtos()
    alertas = verificar_estoque_baixo()
    historico = listar_historico()

    return render_template_string(
        HTML,
        produtos=produtos,
        alertas=alertas,
        historico=historico
    )


if __name__ == "__main__":
    app.run(debug=True)
