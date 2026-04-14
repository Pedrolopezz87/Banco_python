from clientes import criar_cliente
from contas import criar_conta
from operacoes import depositar, sacar, transferir

while True:
    print("\n1 - Criar cliente")
    print("2 - Criar conta")
    print("3 - Depositar")
    print("4 - Sacar")
    print("5 - Transferir")
    print("0 - Sair")

    op = input("Escolha: ")

    if op == "1":
        nome = input("Nome: ")
        cpf = input("CPF: ")
        criar_cliente(nome, cpf)

    elif op == "2":
        cliente_id = input("ID do cliente: ")
        criar_conta(cliente_id)

    elif op == "3":
        conta = input("Conta: ")
        valor = float(input("Valor: "))
        depositar(conta, valor)

    elif op == "4":
        conta = input("Conta: ")
        valor = float(input("Valor: "))
        sacar(conta, valor)

    elif op == "5":
        origem = input("Conta origem: ")
        destino = input("Conta destino: ")
        valor = float(input("Valor: "))
        transferir(origem, destino, valor)

    elif op == "0":
        break