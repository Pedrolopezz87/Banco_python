from database import conectar

def criar_cliente(nome, cpf):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO clientes (nome, cpf) VALUES (%s, %s)",
        (nome, cpf)
    )

    conn.commit()
    cursor.close()
    conn.close()