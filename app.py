
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template_string("""
    <h1>Controle de Estoque</h1>
    <h2>Bem-vindo ao sistema!</h2>
    <p>Gerencie os produtos do seu mercadinho.</p>
    <ul>
        <li>Cadastro de produtos</li>
        <li>Entrada e saída de estoque</li>
        <li>Consulta de produtos</li>
        <li>Alertas de estoque baixo</li>
    </ul>
    """)

if __name__ == "__main__":
    app.run(debug=True)
