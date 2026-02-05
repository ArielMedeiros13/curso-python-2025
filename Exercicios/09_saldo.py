#Quantidade indefinida de valores e para ao receber enter vazio

saldo_total = 0

while True:
    saldo = input("Digite um valor para o saldo (ou pressione Enter para finalizar): ")
    if saldo == "":
        break

    saldo_total += float(saldo)


print(f"O saldo total é R$ {saldo_total:.2f}")
