# Devolver a raiz quadrada de um número inteiro

numero = input("Digite um número inteiro para calcular a raiz quadrada: ")
numero = int(numero)

raiz = numero ** 0.5
raiz = round(raiz, 2)

print("A raiz quadrada de", numero, "é", raiz)  
