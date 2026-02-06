
#%%
def juros_compostos(aporte:int, taxa:float, anos:int)->float:
    """juros_compostos serve para calcular o montante 
    de um investimento com juros compostos.
    
    aporte: 
        valor inicial investido
        
    taxa:
        taxa de juros em decimal (0.05 = 5%)
        
    anos:
        número inteiro >=1 de anos que o dinheiro ficará investido
    
  """
    
    return float(aporte * (1 + taxa) ** anos)

juros_compostos(aporte=1000, taxa=0.05, anos=10)

print(juros_compostos(aporte=1000, taxa=0.05, anos=10))
