# print("\nMédia por funcionario")
# print(30 * "-")

# try:

#     # bloco que instruções

#     total_produzido = float(input("Informe o total das vendas: "))
#     vendedores = float(input("Quantos vendedores: "))

#     media_por_vendedores = total_produzido / vendedores

#     print(f"\nA média produzida por vendedores é: {media_por_vendedores:.2f}")

# except ValueError:

#     print("\nErro - Informe apenas números.")

# except ZeroDivisionError:

#     print("\nErro - Quantidade de vendedores não pode ser zero")



for i in range(3):

    try:
        # bloco que instruções

        total_produzido = float(input("Informe o total das vendas: "))
        vendedores = float(input("Quantos vendedores: "))

        media_por_vendedores = total_produzido / vendedores

        print(f"\nA média produzida por vendedores é: {media_por_vendedores:.2f}")

    except ValueError:

        print("\nErro - Informe apenas números.")

    except ZeroDivisionError:

        print("\nErro - Quantidade de vendedores não pode ser zero.")

    except KeyboardInterrupt:

        print("\nErro - Erro de fluxo.")