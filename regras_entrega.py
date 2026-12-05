from database import conectar

def registrar_entrega(familia_id: int, mes_referencia: str) -> dict:
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM entregas WHERE familia_id = ? AND mes_referencia = ?",
        (familia_id, mes_referencia)
    )
    if cursor.fetchone():
        conn.close()
        return {"status": "bloqueado", "motivo": "Familia ja recebeu cesta neste ciclo mensal"}

    cursor.execute(
        "INSERT INTO entregas (familia_id, mes_referencia) VALUES (?, ?)",
        (familia_id, mes_referencia)
    )
    conn.commit()
    conn.close()
    return {"status": "aprovado", "mensagem": "Entrega registrada com sucesso"}
