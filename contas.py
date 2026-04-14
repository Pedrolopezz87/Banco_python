from database import conectar

def criar_conta(cliente_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO contas (cliente_id, saldo) VALUES (%s, 0)",
        (cliente_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()