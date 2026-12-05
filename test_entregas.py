from regras_entrega import registrar_entrega
from database import conectar

def test_bloqueio_duplicidade():
    conn = conectar()
    conn.execute("INSERT OR IGNORE INTO familias (id, nome, cpf_nis) VALUES (1, 'Familia Teste', '12345678900')")
    conn.execute("DELETE FROM entregas WHERE familia_id = 1")
    conn.commit()
    conn.close()

    primeiro = registrar_entrega(1, "2026-12")
    segundo = registrar_entrega(1, "2026-12")

    assert primeiro["status"] == "aprovado"
    assert segundo["status"] == "bloqueado"
