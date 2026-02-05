#Solicite frases ao usuário, pode parar apenas quando apertar o enter
#Deve apresentar cada frase e quantas repetições
dados = {}

while True:
    frase = input("Digite uma frase (ou aperte enter para sair): ")
    if frase == "":
        break

    if frase not in dados:
        dados[frase] = 1

    else:
        dados[frase] += 1

for i, j in dados.items():
    print(f"A frase '{i}' foi dita {j} vezes.")

#%%
dados = {
    "frase1": 1,
    "frase2": 2,
    "frase3": 3,
    "frase4": 4
}

items = list(dados.items())
items.sort(key=lambda x: x[-1], reverse=True)

for i, j in items:
    print(f"A frase '{i}' foi dita {j} vezes.")
