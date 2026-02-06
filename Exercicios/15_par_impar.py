
def par_impar(numero:int):
    if numero % 2 == 0:
        return "par"
    else:
        return "impar"
    
numero = int(input("Digite um número inteiro: "))
resultado = par_impar(numero)

print(f"O número {numero} é {resultado}.")
