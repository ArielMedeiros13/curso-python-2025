#Lista de numeros do usuários e quantas vezes um número específico aparece na lista

lista = [1, 2, 3, 4, 5, 1, 2, 1, 6, 7, 1, 2, 2, 5, 4]  # Exemplo de lista de números

numero = input("Digite um número para verificar quantas vezes ele aparece na lista: ")
numero = int(numero)  # converte a entrada para número inteiro

contador = 0
for item in lista:
    if item == int(numero):
        contador += 1

print(f"O número {numero} aparece {contador} vezes na lista.")
