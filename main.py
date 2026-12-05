from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import conectar

app = FastAPI(title="MVP Triagem - Rede Gerando Falcoes")

class Familia(BaseModel):
    nome: str
    cpf_nis: str

@app.post("/familias/")
def cadastrar_familia(familia: Familia):
    conn = conectar()
    try:
        conn.execute("INSERT INTO familias (nome, cpf_nis) VALUES (?, ?)", (familia.nome, familia.cpf_nis))
        conn.commit()
        return {"mensagem": "Familia cadastrada com sucesso"}
    except Exception:
        raise HTTPException(status_code=400, detail="CPF ou NIS ja cadastrado")
    finally:
        conn.close()
