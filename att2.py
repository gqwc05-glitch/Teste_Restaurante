while True:
    def sua_idade():
        age = int(input("Digite sua idade:"))
        
        if 0 <= age <= 12:
                print("Você é uma criança")
        elif 13 <= age <= 18:
            print("Você é um adolescente")
        else:
            print("Vá trabaia cabra safado")
    sua_idade()