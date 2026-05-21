from Leitura import buscar_ultimo_chamado

try:
    from Atualizacao import atualizar_chamado
except ImportError:
    def atualizar_chamado(id, categoria, urgencia):
        print(f"[Simulação] Atualizando chamado ID: {id} | Categoria: {categoria} | Urgência: {urgencia}")

import joblib
import re

def limpar_html(texto):
    if not isinstance(texto, str):
        return ""
    texto_limpo = re.sub(r'<[^>]+>', ' ', texto)
    return ' '.join(texto_limpo.split())

def classificar_com_ia():
    print("⏳ Buscando o último chamado no Movidesk...")
    
    contexto_chamado = buscar_ultimo_chamado()
    
    if contexto_chamado:
        print("\n✅ Chamado recebido com sucesso! Iniciando análise da IA...")
        
        texto_cliente = contexto_chamado.get("texto_cliente", "")
        chamado_id = contexto_chamado.get("id")
        
        try:
            print("🧠 Carregando o modelo de IA...")
            modelo_categoria = joblib.load('modelo_categoria.pkl')
        except FileNotFoundError:
            print("\n❌ ERRO: Arquivo de inteligência (.pkl) não encontrado!")
            print("👉 Dica: Execute o script 'Treinamento.py' primeiro para treinar e gerar o modelo.")
            return
        
        texto_processado = limpar_html(texto_cliente)
        
        previsao_categoria = modelo_categoria.predict([texto_processado])[0]
        
        def definir_urgencia(texto):
            texto_lower = str(texto).lower()
            if "urgente" in texto_lower or "parado" in texto_lower or "fora do ar" in texto_lower or "caiu" in texto_lower:
                return "Urgente"
            elif "rápido" in texto_lower or "rapido" in texto_lower or "prioridade" in texto_lower:
                return "Alta"
            elif "quando puder" in texto_lower or "sem pressa" in texto_lower:
                return "Baixa"
            return "Média"

        previsao_urgencia = definir_urgencia(texto_cliente)
        
        print("\n🎯 Resultados da IA (Treinada com Novos Parâmetros):")
        print(f"   ➡ Categoria prevista: {previsao_categoria}")
        print(f"   ➡ Urgência calculada: {previsao_urgencia}")
        
        print("\n⏳ Enviando a classificação final para o Movidesk...")
        atualizar_chamado(chamado_id, previsao_categoria, previsao_urgencia)
        print("✅ Processo de classificação concluído com sucesso!")
        
    else:
        print("❌ Não foi possível obter o chamado para classificação.")

if __name__ == "__main__":
    classificar_com_ia()