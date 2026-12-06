from fastapi.testclient import TestClient
from main import app
from regras_entrega import registrar_entrega
from database import conectar

client = TestClient(app)

def setup_function():
    conn = conectar()
    conn.execute("DELETE FROM entregas")
    conn.execute("DELETE FROM familias")
    conn.commit()
    conn.close()

def test_unitario_bloqueio_duplicidade():
    conn = conectar()
    conn.execute("INSERT INTO familias (id, nome, cpf_nis) VALUES (1, 'Maria Silva', '11122233344')")
    conn.commit()
    conn.close()

    primeiro = registrar_entrega(1, "2026-12")
    segundo = registrar_entrega(1, "2026-12")

    assert primeiro["status"] == "aprovado"
    assert segundo["status"] == "bloqueado"

def test_integracao_cadastro_familia():
    resposta_ok = client.post("/familias/", json={"nome": "João Santos", "cpf_nis": "55566677788"})
    assert resposta_ok.status_code == 200
    assert resposta_ok.json()["mensagem"] == "Familia cadastrada com sucesso"

    resposta_duplicada = client.post("/familias/", json={"nome": "João Santos", "cpf_nis": "55566677788"})
    assert resposta_duplicada.status_code == 400
