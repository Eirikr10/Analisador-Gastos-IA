import os
import json
import google.generativeai as genai

genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

def categorizar_lote(descricoes_unicas):
    # Converte a lista do Python num texto longo separado por quebras de linha
    lista_texto = "\n".join(descricoes_unicas)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Engenharia de Prompt restrita: exigimos formato JSON absoluto para evitar falhas de parsing
    prompt = f"""
    Aja como um classificador financeiro automatizado.
    Analise a lista de descrições e retorne um objeto JSON válido.
    As chaves do JSON devem ser a descrição exata, e o valor deve ser a categoria.
    Categorias permitidas: Alimentação, Transporte, Saúde, Lazer, Educação, Moradia, Serviços, Outros.
    Responda APENAS com o código JSON, sem formatação Markdown e sem introduções.
    
    Descrições a analisar:
    {lista_texto}
    """
    
    response = model.generate_content(prompt)
    
    # Higieniza a string de retorno caso a IA teime em colocar as tags ```json da linguagem Markdown
    texto_limpo = response.text.strip().replace('```json', '').replace('```', '')
    
    try:
        # Tenta converter a string de texto para um dicionário Python nativo
        return json.loads(texto_limpo)
    except json.JSONDecodeError:
        # Mecanismo de fallback (fail-safe) caso a IA devolva um formato quebrado
        return {}
    
def gerar_insights_financeiros(resumo_gastos, total_despesas):
    dados = str(resumo_gastos)
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Engenharia de Prompt refinada: alteramos a diretriz de comportamento (Persona)
    # de 'agressivo' para 'empático e estratégico', exigindo sugestões construtivas.
    prompt = f"""
    Aja como um conselheiro financeiro empático e estratégico.
    Analise o seguinte resumo de despesas agrupadas por categoria: {dados}.
    O valor total gasto no período foi de R$ {total_despesas}.
    
    Crie 3 dicas curtas e construtivas. Se uma categoria representar uma grande porcentagem do total, aponte isso com educação e sugira uma otimização prática (ex: 'Notamos que X% foi destinado a Lazer. Considere...').
    Evite tons alarmistas ou julgamentos de valor.
    
    Retorne ESTRITAMENTE um array JSON de strings.
    Exemplo: ["Insight 1", "Insight 2", "Insight 3"]
    Sem markdown, sem explicações.
    """
    
    response = model.generate_content(prompt)
    texto_limpo = response.text.strip().replace('```json', '').replace('```', '')
    
    try:
        return json.loads(texto_limpo)
    except json.JSONDecodeError:
        return ["Recomendamos revisar suas faturas para identificar oportunidades de economia.", "Estabelecer um teto de gastos por categoria pode ajudar no controle mensal."]