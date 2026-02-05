#%%

dados_ariel = {
    "nome": "Ariel", 
    "idade": 28, 
    "cidade": "Porto Alegre",
    "formação": "medicina", "cursos": ["Python", "Panda", "SQL"],
    "cargos": [
        {"empresa": "Hospital A", "cargo": "Açougueiro Jr.", "período": "2015-2018"},
        {"empresa": "Clínica B", "cargo": "Açougueiro Senior", "período": "2018-2021"},
        {"empresa": "Hospital C", "cargo": "Açougueiro Pleno", "período": "2021-presente"}
    ]}
print(dados_ariel)

print(dados_ariel["formação"][-1])

print(dados_ariel["cargos"][1]["empresa"])

#%%

print("Chaves:", list(dados_ariel.keys()))
print("Valores:", list(dados_ariel.values()))
print("Itens:", list(dados_ariel.items()))

#%%
for i in dados_ariel["cursos"]:
    print(i)

#%%
for chave, valor in dados_ariel.items():
    print(f"{chave}: {valor}")

#%%
for itens in dados_ariel["cargos"]:
    print(f"Empresa: {itens['empresa']}, Cargo: {itens['cargo']}, Período: {itens['período']}")