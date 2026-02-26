def impar_ou_par():
    while True:
        while True:
            entrada = input("Digite um número inteiro: ")

            if entrada.isdigit():
                numero = int(entrada)
                break
            else:
                print("Digite apenas números inteiros!")

        # verifica par ou ímpar
        if numero % 2 == 0:
            print(f"O número {numero} é PAR!")
        else:
            print(f"O número {numero} é ÍMPAR!")

        # pergunta se quer continuar
        opcao = input("Quer testar outro número? (s/n): ").lower()

        if opcao != "s":
            print("Encerrando o programa 👋")
            break

impar_ou_par()
