#Como funciona o for 

nome = "Arielzinho"

for letra in nome: #for percorre os elementos de um objeto
    print(letra)

#%%

numero = 2
max_numero = 100

for i in range(1, max_numero + 1): #range gera uma sequência de números
    print(numero, "x", i, "=", numero * i)

#%%

for i in range (4, 101):
    if i % 4 == 0: # verifica se o número é divisível por 4
        print(i, "é divisível por 4.")
