# Gestao-cestas-gerando-falcoes
# Sistema Integrado de Gestão e Triagem Comunitária – Rede Gerando Falcões

MVP desenvolvido em Python (FastAPI + SQLite) para substituir o controle manual na distribuição de cestas básicas, garantindo cadastro único por CPF/NIS e bloqueio automático de entregas duplicadas no mesmo ciclo mensal (alinhado ao ODS 1 e ODS 2 da ONU).

## Como executar
1. Instale as dependências: `pip install fastapi uvicorn pytest`
2. Inicie o servidor: `uvicorn main:app --reload`
3. Execute os testes: `pytest`
