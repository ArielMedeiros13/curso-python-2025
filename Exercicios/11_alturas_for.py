#%%

#Receber 4 alturas e devolver a soma com for

soma = 0
qtde_entradas = 4 # quantidade de alturas a serem lidas

for i in range(qtde_entradas):
    altura = input("Digite uma altura em metros (por exemplo, 1.75): ")
    altura = float(altura)  # converte a entrada para número decimal
    soma += altura    # acumula a soma das alturas


print(f"A soma das alturas é: {soma:.2f} metros.")
