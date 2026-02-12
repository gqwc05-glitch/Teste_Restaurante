def saudacao(hora):
    if hora <12 :
        print("Bora dia")
    elif hora < 18 :
        print("Boa tarde")
    else:
        print("Boa noite")

hora_agora = int(input("Digite a hora atual:"))
print(saudacao(hora_agora))
