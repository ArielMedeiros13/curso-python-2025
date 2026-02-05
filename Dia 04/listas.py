#%%

#Uma maneira de definir listas
idades = [15, 22, 14, 18, 30]

print("Idades na lista:", idades)

#%%

ariel = ["ariel", 28, 1.72, "solteiro"]
print (ariel)

#%%
type(ariel)

#%%
#print da altura -> posição 2 da lista, começando em 0
print(ariel[2])

#%%

idades = [15, 22, 14, 18, 30]

print("A soma das idades é:", sum(idades))

print("Quantidade de idades na lista:", len(idades))

print("A média das idades é:", sum(idades) / len(idades))

print("A maior idade é:", max(idades))

print("A menor idade é:", min(idades))

#%%

ariel = ["ariel", 28, 1.72, "solteiro", ["python", "medicina", "corrida"], [1000, 2000, 3000, 4000]]

print("Hobbies de Ariel:", ariel[4])
print("Segundo hobby de Ariel:", ariel[4][1])

#%%
ariel[4].append("futebol")  # adiciona um hobby à lista de hobbies
print("Hobbies atualizados de Ariel:", ariel[4])

#%%
#primeiros elementos
ariel[0:3]  # do índice 0 ao 2 (3-1)

#%%

salarios = ariel[5]
print("Salários de Ariel:", salarios)

salarios[::-1]  # salários em ordem reversa
