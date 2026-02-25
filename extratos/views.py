import pandas as pd
from django.shortcuts import render
from .services import categorizar_lote
from .services import categorizar_lote, gerar_insights_financeiros

def processar_extrato(request):
    if request.method != 'POST' or 'documento' not in request.FILES:
        return render(request, 'extratos/upload.html')

    arquivo = request.FILES['documento']
    
    try:
        df = pd.read_csv(arquivo)
    except Exception:
        return render(request, 'extratos/upload.html', {'erro': 'Erro ao ler o arquivo. Envie um CSV válido.'})
    
    if 'descricao' not in df.columns or 'valor' not in df.columns:
        return render(request, 'extratos/upload.html', {'erro': 'O CSV exige as colunas "descricao" e "valor".'})
    
    # Garante que a coluna valor seja tratada como número decimal (float) pelo Python
    df['valor'] = pd.to_numeric(df['valor'], errors='coerce').fillna(0)
    
    descricoes_unicas = df['descricao'].dropna().unique().tolist()
    dicionario_categorias = categorizar_lote(descricoes_unicas)
    df['categoria'] = df['descricao'].map(dicionario_categorias).fillna('Outros')
    
    # Cálculos de sumarização financeira separando valores positivos e negativos
    total_receitas = df[df['valor'] > 0]['valor'].sum()
    total_despesas = df[df['valor'] < 0]['valor'].sum()
    saldo_liquido = total_receitas + total_despesas
    
    # Isola apenas os valores negativos (despesas), converte para positivo (abs) e agrupa por categoria
    df_despesas = df[df['valor'] < 0].copy()
    df_despesas['valor_abs'] = df_despesas['valor'].abs()
    gastos_agrupados = df_despesas.groupby('categoria')['valor_abs'].sum().to_dict()
    

    # Aciona o novo serviço de IA passando os dados pré-calculados e o total
    lista_insights = gerar_insights_financeiros(gastos_agrupados, total_despesas)

    contexto = {
        'resultados': df.to_dict('records'),
        'total_receitas': round(total_receitas, 2),
        'total_despesas': round(total_despesas, 2),
        'saldo_liquido': round(saldo_liquido, 2),
        # Extrai chaves e valores do dicionário para injetar no JavaScript do gráfico
        'labels_grafico': list(gastos_agrupados.keys()),
        'valores_grafico': list(gastos_agrupados.values()),
        'insights': lista_insights, # Injeta a lista gerada pela IA na tela
    }
    
    return render(request, 'extratos/resultado.html', contexto)