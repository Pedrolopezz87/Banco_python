from database import conectar

def depositar(conta_id, valor):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE contas SET saldo = saldo + %s WHERE id = %s",
        (valor, conta_id)
    )

    cursor.execute(
        "INSERT INTO transacoes (conta_id, tipo, valor) VALUES (%s, 'deposito', %s)",
        (conta_id, valor)
    )

    conn.commit()
    cursor.close()
    conn.close()


def sacar(conta_id, valor):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT saldo FROM contas WHERE id = %s", (conta_id,))
    saldo = cursor.fetchone()[0]

    if saldo >= valor:
        cursor.execute(
            "UPDATE contas SET saldo = saldo - %s WHERE id = %s",
            (valor, conta_id)
        )

        cursor.execute(
            "INSERT INTO transacoes (conta_id, tipo, valor) VALUES (%s, 'saque', %s)",
            (conta_id, valor)
        )

        conn.commit()
    else:
        print("Saldo insuficiente")

    cursor.close()
    conn.close()


def transferir(origem, destino, valor):
    conn = conectar()
    cursor = conn.cursor()

    try:
        conn.start_transaction()

        cursor.execute("SELECT saldo FROM contas WHERE id = %s", (origem,))
        saldo = cursor.fetchone()[0]

        if saldo >= valor:
            cursor.execute("UPDATE contas SET saldo = saldo - %s WHERE id = %s", (valor, origem))
            cursor.execute("UPDATE contas SET saldo = saldo + %s WHERE id = %s", (valor, destino))

            cursor.execute(
                "INSERT INTO transacoes (conta_id, tipo, valor) VALUES (%s, 'envio', %s)",
                (origem, valor)
            )

            cursor.execute(
                "INSERT INTO transacoes (conta_id, tipo, valor) VALUES (%s, 'recebimento', %s)",
                (destino, valor)
            )

            conn.commit()
        else:
            print("Saldo insuficiente")
            conn.rollback()

    except:
        conn.rollback()
        print("Erro na transferência")

    cursor.close()
    conn.close()