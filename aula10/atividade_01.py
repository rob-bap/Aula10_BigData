try:

    saldo = 1000
    saque = float(input("Digite o valor do saque: R$"))

    saldo_novo = saldo - saque

    if saque < 50:
        print("Erro 02 - Caixa eletrônico com saque minimo de R$ 50,00.")
        exit()
    
    elif saque > saldo:
        print("Erro 03 - Saldo insuficiente para o saque")
        exit()
    
except (TypeError, ValueError):

    print("Erro 01 - Digite um valor válido.")

else:
    print(f"\nSaque de {saque} realizado, seu saldo atual é {saldo_novo}")

finally:
    print("Operação encerrada.")
    exit()