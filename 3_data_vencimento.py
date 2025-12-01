#O programa deve:
   #1-Pedir o valor da conta.
   #2-Pedir a data de vencimento.
   #2-Verificar quantos dias já se passaram até hoje.
   #4-Calcular os juros de 2,5% ao dia.
   #5-Mostrar o valor final.

from datetime import datetime

# Entrada dos dados
valor = float(input("Digite o valor da conta: "))
venc = input("Digite a data de vencimento (dd/mm/aaaa): ")

# Converte a data informada
data_venc = datetime.strptime(venc, "%d/%m/%Y")
hoje = datetime.today()

# Calcula dias de atraso
dias_atraso = (hoje - data_venc).days

if dias_atraso <= 0:
    print("Sem atraso. Valor a pagar: R$", valor)
else:
    juros = valor * 0.025 * dias_atraso
    valor_final = valor + juros

    print("Dias de atraso:", dias_atraso)
    print("Juros cobrados: R$", round(juros, 2))
    print("Valor final a pagar: R$", round(valor_final, 2))
