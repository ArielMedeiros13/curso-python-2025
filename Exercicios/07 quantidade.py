#%%

opcao = input("""Escolha a sua água 
            1 - sem gás - R$1,50
            2 - com gás) - R$2,50: 
            """)

valor_item = 0

if opcao == "1":
    valor_item =  1.5

elif opcao == "2":
    valor_item = 2.5

if valor_item == 0:
    print ("Ramelou demais, tem que escolher 1 ou 2. Respeite o programador.")

else:
    qtde = input("Quantas garrafas você quer? ")
    qtde = int(qtde)
    valor_total = valor_item * qtde
    print("O valor da sua conta é R$", valor_total)
