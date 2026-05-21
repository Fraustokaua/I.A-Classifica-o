import os
import requests
from dotenv import load_dotenv

def atualizar_chamado(id, categoria, urgencia):
    load_dotenv()
    token = os.getenv("Token")

    if not token:
        print("❌ ERRO: Token não encontrado no arquivo .env!")
        return False

    url = "https://api.movidesk.com/public/v1/tickets"
    
    params = {
        "token": token,
        "id": id
    }
    
    payload = {
        "category": categoria,
        "urgency": urgencia
    }

    try:
        response = requests.patch(url, params=params, json=payload)
        response.raise_for_status()
        
        print(f"✅ Chamado ID {id} atualizado com sucesso no Movidesk!")
        print(f"   ➡ Nova Categoria: {categoria} | Nova Urgência: {urgencia}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Erro ao atualizar chamado {id} no Movidesk: {e}")
        if e.response is not None:
            print(f"Detalhes do erro: {e.response.text}")
        return False

if __name__ == "__main__":
    print("Módulo de Atualização do Movidesk.")
