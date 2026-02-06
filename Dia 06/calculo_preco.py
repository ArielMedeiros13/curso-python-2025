
def calc_imposto(preco:float, tx_base:float, **kwargs) -> float:
   imposto = preco * tx_base

   for i in kwargs:
      print(i, kwargs[i])
      imposto += preco * kwargs[i]

   return imposto
#%%
calc_imposto(100, 0.03, municipio=0.02, estado=0.04, federal=0.05)

#%%
impostos_gerais = {
    "municipio": 0.02,
    "estado": 0.04,
    "federal": 0.05
    }

calc_imposto(100, 0.03, **impostos_gerais)
