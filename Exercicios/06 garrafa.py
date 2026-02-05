# Agua mineral sem gás é R$1,50, água com gás é R$2,50.

#%%
texto = """Escolha a sua água:
(1) Água mineral sem gás - R$1,50
(2) Água mineral com gás - R$2,50
"""

opcao = input(texto)

if opcao == "1":
    print("Você escolheu água mineral sem gás. O valor é R$1,50.")

elif opcao == "2":
        print("Você escolheu água mineral com gás. O valor é R$2,50.")

else:
        print("Ramelou demais, tem que escolher 1 ou 2. Respeite o programador.")

#%%

opcao = input("""Escolha a sua água 
            1 - sem gás
            2 - com gás): 
            """)

conta = 0

if opcao == "1":
    conta =  1.5

elif opcao == "2":
    conta = 2.5

if conta == 0:
      print ("Ramelou demais, tem que escolher 1 ou 2. Respeite o programador.")

else:
      print("O valor da sua conta é R$", conta)
      
    