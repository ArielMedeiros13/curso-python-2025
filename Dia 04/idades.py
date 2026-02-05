#%%

idades = []

while True:
    idade = input("Digite uma idade (ou pressione Enter para finalizar): ")
    if idade == "":
        break

    idades.append(int(idade))

media = sum(idades) / len(idades) if idades else 0
print(f"A média das idades é: {media:.2f} anos.")

minimo = min(idades) if idades else 0
print(f"A menor idade é: {minimo} anos.")

maximo = max(idades) if idades else 0
print(f"A maior idade é: {maximo} anos.")

qtde = len(idades)
print(f"A quantidade de idades informadas é: {qtde}.")

#%%

media = sum(idades) / len(idades) if idades else 0
minimo = min(idades) if idades else 0
maximo = max(idades) if idades else 0
qtde = len(idades)

print (media)
print (minimo)
print (maximo)
print (qtde)
