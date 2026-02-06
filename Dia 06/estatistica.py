#%%

def soma(a:float, b:float, *args) -> float:
    valores = [a,b] + list(args)
    return sum(valores)

def media(a:float, b:float, *args) -> float:
    return soma(a, b, *args) / (2 + len(args))

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: ")) 
c = float(input("Digite o terceiro número: "))

print(f"A média entre {a}, {b} e {c} é: {media(a, b, c)}")
      
#%%

def soma(valores:list) -> float:
    return sum (valores)

def media(valores:list) -> float:
    return soma(valores) / len(valores)

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: ")) 
c = float(input("Digite o terceiro número: "))

print(f"A média entre {a}, {b} e {c} é: {media([a, b, c])}")

# %%
