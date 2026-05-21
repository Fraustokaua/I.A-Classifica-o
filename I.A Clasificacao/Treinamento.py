import pandas as pd
import re
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline

def limpar_html(texto):
    if not isinstance(texto, str):
        return ""
    texto_limpo = re.sub(r'<[^>]+>', ' ', texto)
    texto_limpo = ' '.join(texto_limpo.split())
    return texto_limpo

def treinar_e_salvar_modelos():
    print("Iniciando o processo de treinamento...")
    
    caminho_arquivo = r'Banco/nova_base_ia.xlsx'
    print(f"Lendo dados do arquivo: {caminho_arquivo}")
    
    df = pd.read_excel(caminho_arquivo)
    
    print(f"Dados carregados: {len(df)} registros.")
    print("Limpando tags HTML do texto bruto...")
    df['Descricao_Chamado'] = df['Descricao_Chamado'].fillna("")
    df['texto_limpo'] = df['Descricao_Chamado'].apply(limpar_html)
    
    X = df['texto_limpo']
    y_categoria = df['Categoria']
    
    pipeline_categoria = Pipeline([
        ('tfidf', TfidfVectorizer(max_features=5000)),
        ('clf', LinearSVC(random_state=42))
    ])
    
    print("Treinando a IA para a Categoria...")
    pipeline_categoria.fit(X, y_categoria)
    
    print("Salvando os modelos em disco...")
    joblib.dump(pipeline_categoria, 'modelo_categoria.pkl')
    
    print("✅ Treinamento concluído! Arquivo 'modelo_categoria.pkl' gerado com sucesso.")

if __name__ == "__main__":
    treinar_e_salvar_modelos()
