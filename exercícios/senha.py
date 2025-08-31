senha_correta = "python123"
tentativas = 0

while tentativas < 5:

    senha = input("Digite a senha: ")

    if senha == senha_correta:
        print("Acesso liberado!")
        break

    else:
        tentativas = tentativas + 1
        print(f"Senha incorreta!\nNúmero de tentativas: {tentativas}\n")

    if tentativas == 5:
        print(f"Acesso Negado! Número de tentativas excedido.")
