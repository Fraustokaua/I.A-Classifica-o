# Documentação: Sistema de Inteligência Artificial para Classificação de Chamados (Movidesk)

Este documento explica como utilizar, configurar e entender o fluxo completo do sistema de IA que lê, classifica e atualiza automaticamente os chamados do Movidesk.

---

## 1. Visão Geral dos Arquivos

O projeto é dividido em módulos independentes que conversam entre si para formar o fluxo completo:

- **`gerar_dados.py`**: Script utilitário que gera uma planilha Excel (`Banco/nova_base_ia.xlsx`) com centenas de exemplos de chamados de suporte, categorizados exatamente com as categorias permitidas no Movidesk.
- **`Treinamento.py`**: Responsável por ler a planilha gerada e treinar a Inteligência Artificial. Ele cria o "cérebro" do sistema (o arquivo `.pkl`).
- **`Leitura.py`**: Conecta-se à API do Movidesk usando seu token para buscar o chamado mais recente que foi aberto.
- **`Classificador.py`**: O maestro do sistema. Pega os dados lidos, submete o texto à IA para decidir a **Categoria** e usa uma lógica inteligente de palavras para decidir a **Urgência**.
- **`Atualizacao.py`**: Conecta-se novamente à API do Movidesk para salvar a Categoria e a Urgência previstas pela IA de volta no chamado original.

---

## 2. Como Usar o Sistema no Dia a Dia

No dia a dia, o único arquivo que você precisa executar para que o processo de leitura e atualização aconteça é o **`Classificador.py`**.

```bash
python Classificador.py
```

### O que acontece quando você roda este comando?
1. Ele chama o `Leitura.py` em segundo plano para ir no Movidesk e baixar o chamado mais recente.
2. Ele envia o texto do chamado para o modelo de IA que vai adivinhar a Categoria apropriada (ex: *Problema*, *Dúvida*, *Customização*, etc).
3. Ele varre o texto em busca de palavras de gravidade (ex: "urgente", "parado", "rapido") para definir a Urgência.
4. Por fim, ele chama o `Atualizacao.py` que altera instantaneamente o chamado no Movidesk.

---

## 3. Como Melhorar ou Retreinar a IA

Se com o tempo você perceber que a IA está errando muito ou se você adicionar novas categorias no painel do Movidesk, você pode treinar o robô novamente. O processo é muito simples:

### Passo A: Atualizar a Base de Dados
A IA aprende com base no arquivo Excel localizado em `Banco/nova_base_ia.xlsx`.
- Você pode editar esse Excel manualmente, adicionando exemplos reais dos seus clientes e dizendo qual categoria eles deveriam ter.
- **OU** você pode editar e rodar o arquivo `gerar_dados.py` para gerar uma nova carga de dados fictícios.

### Passo B: Treinar a IA
Sempre que a planilha for alterada, a IA **precisa ser retreinada**. Para isso, execute:

```bash
python Treinamento.py
```
Isso vai ler toda a planilha novamente e criar um novo arquivo `modelo_categoria.pkl`, substituindo o antigo. A partir desse momento, a IA já estará mais inteligente.

---

## 4. Variáveis de Configuração e Permissões

Para que o código consiga conversar com seu Movidesk, ele precisa do seu Token de API.

1. Garanta que na mesma pasta dos scripts exista um arquivo chamado `.env` (com o ponto na frente).
2. Dentro dele, deve haver apenas a linha:
```text
Token=SEU_TOKEN_AQUI
```

Se em algum momento a integração parar de funcionar com o erro **"Token não encontrado"** ou **"Erro 401 Unauthorized"**, significa que seu Token venceu ou o arquivo `.env` foi apagado/renomeado.

---

## 5. Personalizando a Lógica de Urgência

Como a Inteligência Artificial foi treinada apenas para adivinhar a Categoria, a Urgência (Alta, Baixa, Média, Urgente) é definida no arquivo `Classificador.py` baseada em regras claras de leitura de texto.

Para alterar que tipo de palavra gera uma Urgência Alta, basta abrir o `Classificador.py` em um bloco de notas e procurar por essa lista de palavras na função de urgência, alterando ao seu gosto:

```python
if "urgente" in texto_lower or "parado" in texto_lower:
    return "Urgente"
elif "rápido" in texto_lower:
    return "Alta"
```

Qualquer palavra-chave nova pode ser adicionada aí com facilidade.
