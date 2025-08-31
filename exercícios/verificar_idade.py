idade = int(input("Qual a sua idade?\n"))
nome = input("Qual seu nome?\n")

if idade >= 18:

    print(f"{nome}, você pode entrar!")

elif idade >= 16:

    print(f"{nome}, você precisa de autorização!")

else:

    print(f"{nome}, você não pode entrar!")
