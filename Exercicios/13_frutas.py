#Solicite a fruta e devolva o preço

fruta = input("Digite o nome da fruta: ").strip().lower()

frutas = {
    "maçã": 2.50,
    "banana": 1.20,
    "laranja": 1.80,
    "uva": 3.00,
    "pera": 2.00
}

if fruta in frutas:
    preco = frutas[fruta]
    print(f"O preço da {fruta} é R$ {preco:.2f}")

else:
    print("Ih, deu ruim, entre com uma fruta válida.")
