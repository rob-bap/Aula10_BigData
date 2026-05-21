print("\nMédia por funcionario")
print(30 * "-")

try:
    # bloco que instruções

    total_produzido = float(input("Informe o total das vendas: "))
    vendedores = float(input("Quantos vendedores: "))

    media_por_vendedores = total_produzido / vendedores

# Exeções Multiplas
    
# except Exception as e:        # é usado Exception para puxar qualquer tipo de erro encontrado pelo agoritimo
#     print(f"\nErro Inesperado! {e} ")
    
except (ValueError, TypeError):

    print("\nErro - Informe os dados corretos.")

except ZeroDivisionError:

    print("\nErro - Quantidade de vendedores não pode ser zero.")

except KeyboardInterrupt:

    print("\nErro - Erro de fluxo.")
    exit()  # mesma função do "break"

else:
    
    print(f"\nA média produzida por vendedores é: {media_por_vendedores:.2f}")

finally:
    print("\nPrograma finalizado!")


