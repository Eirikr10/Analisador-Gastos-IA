import csv
import random
from datetime import datetime, timedelta

# Dicionário base simulando o caos de nomes de faturas reais
EMPRESAS = [
    "UBER *TRIP", "IFOOD *", "PG *MERCADOPAGO", "AMAZON PRIME", 
    "POSTO IPIRANGA", "FARMACIA SAO PAULO", "NETFLIX", "SPOTIFY",
    "CONTA DE LUZ ENEL", "SABESP", "PIX TRANSFERENCIA", "MCDONALDS",
    "PAGAMENTO SALARIO", "RENDIMENTO CDB", "TAXA DE MANUTENCAO",
    "COMPRA CARTAO FINAL 4021", "ZARA SAO PAULO", "ACADEMIA SMARTFIT"
]

def gerar_csv(nome_arquivo, qtd_linhas):
    # Abre o arquivo em modo de escrita ('w')
    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Escreve o cabeçalho estrito que a nossa View exige
        writer.writerow(['data', 'descricao', 'valor'])
        
        data_atual = datetime(2026, 1, 1)
        
        # Laço de repetição para gerar as linhas solicitadas
        for _ in range(qtd_linhas):
            data_str = data_atual.strftime('%Y-%m-%d')
            descricao = random.choice(EMPRESAS)
            
            # Lógica para simular se é receita ou despesa com base no nome
            if "SALARIO" in descricao or "RENDIMENTO" in descricao or "PIX" in descricao:
                valor = round(random.uniform(50.0, 5000.0), 2)
            else:
                valor = round(random.uniform(-500.0, -10.0), 2)
                
            # Adiciona ruído à descrição simulando códigos de transação bancária
            descricao_ruido = f"{descricao} {random.randint(1000, 9999)}"
            
            # Grava a linha gerada no arquivo
            writer.writerow([data_str, descricao_ruido, valor])
            
            # Avança o relógio para a próxima transação (de 0 a 2 dias)
            data_atual += timedelta(days=random.randint(0, 2))

    print(f"Arquivo '{nome_arquivo}' gerado com {qtd_linhas} linhas.")

# Chama a função para gerar 300 linhas de teste inicial
gerar_csv('extrato_gigante.csv', 300)