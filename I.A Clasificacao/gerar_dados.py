import pandas as pd
import random
from datetime import datetime, timedelta
import os

categorias = {
    "Atendimento BA": [
        "Necessito de suporte BA para análise de dados",
        "Atendimento especial da equipe de Business Analytics",
        "Podem apoiar no cruzamento de dados de faturamento?",
        "Análise BA para a nossa base de clientes"
    ],
    "Ativação suporte": [
        "Por favor, ativem meu plano de suporte premium",
        "Necessito realizar a ativação do meu contrato de suporte",
        "Gostaria de liberar o acesso ao portal de atendimento",
        "Ativação de novas licenças de suporte técnico"
    ],
    "Atividade diária suporte": [
        "Verificação de rotina do sistema concluída",
        "Checklist diário das integrações, tudo ok",
        "Rotina diária de acompanhamento do servidor",
        "Backup diário realizado com sucesso"
    ],
    "Customização": [
        "Gostaria de mudar o layout do meu relatório em PDF",
        "Podem adicionar um campo novo na tela de cadastro?",
        "Quero customizar as cores para ficar com a cara da minha empresa",
        "Preciso de uma nova aba customizada no menu principal"
    ],
    "Dúvida": [
        "Como eu faço para exportar os resultados para Excel?",
        "Tenho uma dúvida de como configurar o novo módulo",
        "Onde eu clico para ver a lista de clientes bloqueados?",
        "Me ensina o passo a passo para alterar a senha?"
    ],
    "Problema": [
        "O sistema está apresentando erro fatal na tela de vendas",
        "O site trava sempre que tento anexar um arquivo PDF",
        "Estou com um bug, não consigo fazer login de jeito nenhum",
        "Falha ao gerar o relatório, a tela fica toda branca"
    ],
    "Solicitação de serviço": [
        "Preciso que importem uma lista de contatos",
        "Podem gerar a segunda via de todos os boletos do mês?",
        "Solicito a criação de 5 novos usuários com perfil administrador",
        "Auditoria dos logs de acesso do último trimestre, por favor"
    ],
    "Sugestão": [
        "Sugiro que coloquem uma opção de 'modo noturno' (dark mode)",
        "Seria ótimo se tivesse um botão para salvar automaticamente",
        "Gostaria de sugerir a integração direta com o sistema do governo",
        "Uma ideia: poderíamos ter um gráfico de pizza na página inicial"
    ]
}

dados = []
for i in range(1, 401):
    cat = random.choice(list(categorias.keys()))
    desc_base = random.choice(categorias[cat])
    
    variacoes = [
        f"{desc_base}",
        f"Olá equipe. {desc_base}. Aguardo retorno.",
        f"Bom dia, {desc_base.lower()} Obrigado.",
        f"URGENTE: {desc_base}",
        f"Por favor, me ajudem com isso: {desc_base}"
    ]
    
    desc_final = random.choice(variacoes)
    
    dados.append({
        "ID_Chamado": f"TKT-2026-{1000 + i}",
        "Data_Abertura": (datetime.now() - timedelta(days=random.randint(1, 90))).strftime("%Y-%m-%d"),
        "Solicitante": f"Cliente Simulado {random.randint(1, 30)}",
        "Categoria": cat,
        "Assunto": f"Novo ticket sobre {cat.lower()}",
        "Descricao_Chamado": desc_final,
        "Anexos": random.choice(["Sim", "Não"])
    })

df = pd.DataFrame(dados)

if not os.path.exists('Banco'):
    os.makedirs('Banco')

caminho_arquivo = 'Banco/nova_base_ia.xlsx'
df.to_excel(caminho_arquivo, index=False)
print(f"✅ Arquivo simulado criado com sucesso: {caminho_arquivo} com {len(df)} registros!")
