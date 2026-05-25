usuario_correto = "admin"
senha_correta = "1234"
senha_correta2 = "abcd"

usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")

if usuario == usuario_correto and (senha == senha_correta or senha == senha_correta2):
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha incorretos.")