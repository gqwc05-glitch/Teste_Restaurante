def impar_ou_par():
    
    while True:
        entrada = input("Digite um número inteiro: ")

        if entrada.isdigit():
            numero = int(entrada)
            break
        else:
            print("Digite apenas números inteiros!")

    if numero % 2 == 0:
        print ("O numero é impar")
    else: print("O número é par")

impar_ou_par()