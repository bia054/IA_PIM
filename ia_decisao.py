import os
import json
from datetime import datetime,timedelta

def carregar_dados():
    caminho_arquivo = os.path.join(os.getcwd(), "dados", "dados_alunos.json")
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        return json.load(f)

def sugerir_data(tipo, urgencia):
    hoje=datetime.today()
    dias={"alta":3, "media":7,"baixa":14}
    return hoje + timedelta(days=dias.get(urgencia,7))

def buscar_aluno_por_nome(nome):
    dados=carregar_dados()
    return[a for a in dados if nome.lower()in a ["nome"].lower()]

def alunos_para_reforco():
    dados=carregar_dados()
    return [a for a in dados if sum(a["notas"])/len(a["notas"])<6.0]
