def verificar_idade(idade):

    if idade >= 18:
        return "Entrada liberada"

    elif idade >= 16:
        return "Autorização necessária"

    else:
        return "Negado"


idades = [12, 13, 25, 63, 47, 58]
resultados_liberados = []
resultados_negados = []
resultados_pendentes = []

liberados = 0
negados = 0
pendente = 0

for idade in idades:

    resultado = verificar_idade(idade)
    if resultado == "Entrada liberda":
        liberados = liberados + 1

    elif resultado == "Autorização necessária":
        pendente = pendente + 1

    else:
        negados = negados + 1

"""resultados = []

for idade in idades:
    resultados.append(verificar_idade(idade))
    print(f'A idade que esta sendo verificada é: {idade}')

print(resultados)"""
