#Recebe 4 alturas usando um laço e as soma

soma = 0

qtde_entradas = 4 # quantidade de alturas a serem lidas

while qtde_entradas > 0:
    altura = input("Digite uma altura em metros (por exemplo, 1.75): ")
    altura = float(altura)  # converte a entrada para número decimal
    soma += altura    # acumula a soma das alturas
    qtde_entradas -= 1  # decresce a quantidade de entradas restantes
    
print(f"A soma das alturas é: {soma:.2f} metros.")

# Fim do programa