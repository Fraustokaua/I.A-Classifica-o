import os
import requests
from dotenv import load_dotenv

def buscar_ultimo_chamado():
    load_dotenv()
    token = os.getenv("Token")

    if not token:
        print("❌ ERRO: Token não encontrado no arquivo .env!")
        return None

    url = "https://api.movidesk.com/public/v1/tickets"
    
    params = {
        "token": token,
        "$select": "id,subject",
        "$expand": "actions($select=description)",
        "$orderby": "createdDate desc",
        "$top": "1"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        dados = response.json()
        
        if not dados or len(dados) == 0:
            print("Nenhum chamado encontrado.")
            return None
            
        ultimo_chamado = dados[0]
        chamado_id = ultimo_chamado.get("id")
        assunto = ultimo_chamado.get("subject", "")
        
        texto_cliente = ""
        acoes = ultimo_chamado.get("actions", [])
        if acoes:
            texto_cliente = acoes[0].get("description", "")
            
        return {
            "id": chamado_id,
            "assunto": assunto,
            "texto_cliente": texto_cliente
        }

    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao buscar chamado no Movidesk: {e}")
        return None

if __name__ == "__main__":
    resultado = buscar_ultimo_chamado()
    if resultado:
        print("Teste de Leitura:")
        print(f"ID: {resultado['id']}")
        print(f"Assunto: {resultado['assunto']}")
        print(f"Texto: {resultado['texto_cliente'][:100]}...")
