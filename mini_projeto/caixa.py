def simulador_caixa():

    nome = input("Informe seu nome: ")
    saldo = float(input("Informe seu saldo: R$ "))

    while (saldo >= 2):

        print(
            "Produtos:\n[1] Água R$ 2,00\n[2] Suco R$ 5,00\n[3] Refrigerante R$ 10,00\n ")

        produto_escolhido = int(
            input(f"Olá, {nome}!\nInforme o número do produto desejado: "))

        qtd_produto = int(input("Informe a quantidade desejada:"))

        if (produto_escolhido == 1):
            valor_total = float((qtd_produto)*2)
            print(f"\nValor total = R$ ", valor_total)

            if (valor_total <= saldo):
                print("Venda realizada!")
                saldo = saldo - valor_total

                print(f"Seu saldo é de: R$ {saldo} \n")

            else:
                print("Saldo insuficiente! Não foi possível realizar a compra\n")

        elif (produto_escolhido == 2):
            valor_total = float((qtd_produto)*5)
            print(f"\nValor total = R$ ", valor_total)

            if (valor_total <= saldo):
                print("Venda realizada!")
                saldo = saldo - valor_total

                print(f"Seu saldo é de: R$ {saldo}\n")

            else:
                print("Saldo insuficiente! Não foi possível realizar a compra\n")

        elif (produto_escolhido == 3):
            valor_total = float((qtd_produto)*10)
            print(f"\nValor total = R$ ", valor_total)

            if (valor_total <= saldo):
                print("Venda realizada!")
                saldo = saldo - valor_total

                print(f"Seu saldo é de: R$ {saldo} \n")

            else:
                print("Saldo insuficiente! Não foi possível realizar a compra\n")

        else:
            print("Produto inválido! Escolha novamente")
