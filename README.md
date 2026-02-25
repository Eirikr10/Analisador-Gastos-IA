# Analisador de Gastos com IA (Gemini 2.5 Flash)

Este projeto é um MVP (Mínimo Produto Viável) desenvolvido para automatizar a categorização de transações bancárias e gerar insights financeiros estratégicos utilizando Inteligência Artificial de última geração.

## 🚀 Diferenciais Técnicos
- **Processamento em Lote (Batch Processing):** Otimização de chamadas de API enviando apenas descrições únicas, reduzindo latência e consumo de tokens.
- **Integração com Google Gemini:** Engenharia de Prompt para retorno estritamente em JSON, garantindo integridade no mapeamento de dados com Pandas.
- **Dashboard Interativo:** Visualização de dados com Chart.js e agrupamento matemático de despesas vs. receitas.
- **UX Moderna:** Interface com suporte a Drag & Drop, Modo Noturno persistente (localStorage) e feedback visual de carregamento.

## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.10+
- **Framework Web:** Django 6.x
- **Análise de Dados:** Pandas
- **IA:** Google Generative AI (Gemini 2.5 Flash)
- **Frontend:** HTML5, CSS3 (Variáveis CSS), JavaScript Vanilla e Chart.js

## 📋 Contrato de Dados (Importante)
Para o funcionamento correto, o sistema espera um arquivo `.csv` com os seguintes cabeçalhos:
- `data`: Data da transação (AAAA-MM-DD).
- `descricao`: Texto da fatura ou transação.
- `valor`: Valor numérico (negativo para despesas, positivo para receitas).

## 🧪 Gerando Dados de Teste
Caso não possua um extrato em mãos, utilize o script utilitário incluso:
`python gerar_relatorio.py`
Isso criará um arquivo `extrato_gigante.csv` com 300 transações aleatórias para teste imediato.

## 🔧 Como Executar
1. Clone o repositório.
2. Crie um ambiente virtual: `python3 -m venv venv`.
3. Ative o ambiente: `source venv/bin/activate`.
4. Instale as dependências: `pip install -r requirements.txt`.
5. Crie um arquivo `.env` na raiz e adicione sua chave: `GEMINI_API_KEY=sua_chave_aqui`.
6. Execute as migrações: `python manage.py migrate`.
7. Inicie o servidor: `python manage.py runserver`.