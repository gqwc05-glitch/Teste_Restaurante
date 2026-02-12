def validar_numero():
    while True:
            n = int(input("Escreva um número de 1 a 999: "))

            if 1 <= n <= 999:
                if n % 2 == 0:
                    print("O número é par")
                else:
                    print("O número é ímpar")
                break
            else:
                print("Erro: escolha um número entre 1 e 999.")
validar_numero()