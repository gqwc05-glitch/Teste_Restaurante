#1 - Crie um dicionário representando informações sobre uma pessoa, como nome, idade e cidade.

pessoa = {
    "nome": "João",
    "altura": "1.60m",
    "força": "8/10"
}

# Modificando dados
pessoa["nome"] = "Adalberto"
pessoa["Profissão"] = "Dev Zik4"

del pessoa ["força"]

# Exibindo sem chaves
for chave, valor in pessoa.items():
    print(f"{chave}: {valor}")


