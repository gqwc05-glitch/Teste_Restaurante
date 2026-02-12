#função para calcular idade 

def calcular_idade(ano_nascimento, ano_atual):
    idade = ano_nascimento - ano_atual
    return idade

idade = calcular_idade(2005, 2026) 
print (f"A sua idade é de: {idade} anos")