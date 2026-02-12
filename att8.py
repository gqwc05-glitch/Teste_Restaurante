def login_pwd():
    nome_usuario = ""

    while len(nome_usuario) < 5:
        nome_usuario = input("Digite um nome de usuário (mínimo 5 caracteres): ")

    senha_user = ""

    while len(senha_user) < 8:
        senha_user = input("Digite uma senha (mínimo 8 caracteres): ")

    print("Cadastro realizado com sucesso!")
    
