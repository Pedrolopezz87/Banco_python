from flask import Flask, render_template, request, redirect

from clientes import criar_cliente
from contas import criar_conta
from operacoes import depositar, sacar, transferir

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/cliente", methods=["GET", "POST"])
def cliente():
    if request.method == "POST":
        nome = request.form["nome"]
        cpf = request.form["cpf"]

        criar_cliente(nome, cpf)

        return redirect("/")

    return render_template("cliente.html")


@app.route("/conta", methods=["GET", "POST"])
def conta():
    if request.method == "POST":
        cliente_id = request.form["cliente_id"]

        criar_conta(cliente_id)

        return redirect("/")

    return render_template("conta.html")


@app.route("/depositar", methods=["POST"])
def rota_depositar():
    conta = request.form["conta"]
    valor = float(request.form["valor"])

    depositar(conta, valor)

    return redirect("/")


@app.route("/sacar", methods=["POST"])
def rota_sacar():
    conta = request.form["conta"]
    valor = float(request.form["valor"])

    sacar(conta, valor)

    return redirect("/")


@app.route("/transferir", methods=["POST"])
def rota_transferir():
    origem = request.form["origem"]
    destino = request.form["destino"]
    valor = float(request.form["valor"])

    transferir(origem, destino, valor)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

valor = float(request.form["valor"])
conta = int(request.form["conta"])