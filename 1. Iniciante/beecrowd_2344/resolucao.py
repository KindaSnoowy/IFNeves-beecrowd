# Questão 2344 - Notas da Prova - Nível 1
def transformar_numero_em_letra(n : int) -> str:
    if n == 0:
        return "E"
    elif 35 >= n > 0:
        return "D"
    elif 60 >= n > 35:
        return "C"
    elif 85 >= n > 61:
        return "B"
    else:
        return "A"


nota_numero = int(input())
print(transformar_numero_em_letra(nota_numero))
