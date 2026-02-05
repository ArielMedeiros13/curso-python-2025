#%%

#Divisiveis por 4 no intervalo de 4 a 100

count = 4
while count <= 100:
    resto = count % 4 # calcula o resto da divisão por 4
    if resto == 0:
        print(count, "é divisível por 4.")

    count += 1 # incrementa o contador