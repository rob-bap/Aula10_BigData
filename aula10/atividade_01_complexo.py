SALDO = 1000

def sacar(x):
    s = SALDO - x
    return s

def depositar(x):
    d = SALDO + x
    return d


while True:

    print("===== CAIXA ELETRÔNICO ====")
    print("[1] - Ver saldo \n[2] - Sacar \n[3] - Depositar")
    
    try:
        opcao = int(input("\nDigite a opção desejada: "))

    except (TypeError, ValueError):

        print("Erro 01 - Digite uma opção válida.")
    
    
    match opcao:
        
        case 1:
            print(f"\nSeu saldo atual é de R${SALDO}")
            
        case 2:
            saque = float(input("Digite o valor de saque: "))
            saldo_novo = sacar(saque)

            print(f"\nSeu saldo atual é de R${SALDO}")

        case 3:
            deposito = float(input("Digite o valor de deposito: "))
            saldo_novo = depositar(deposito)
            print(f"{saldo_novo}")
            


