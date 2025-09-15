total = 0
salario = float(input("Digite seu salario:  "))
while True:
    entrada = input("Digite a descriçao da despesa (ou 'sair' para encerrar):  ")
    if entrada.lower() == "sair":
        break
    else:
        valor = float(input("Digite o valor da despesa:  "))
    total += valor
print("\n" + "="*40)
print(f"[Pote Salario] salario:{salario:2f} R$")
print(f"[Pote Despesas] Despesas:{total:.2f} R$")

saldo_restante = salario - total

if saldo_restante <= salario/3:
    print(f"Você esta no VERMELHO! Seu Saldo é:{saldo_restante} ")
elif saldo_restante >= salario/2:
    print(f"Você esta no Azul, Seu saldo é: {saldo_restante}")