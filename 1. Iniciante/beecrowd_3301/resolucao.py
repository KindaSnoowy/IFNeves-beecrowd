# Questão 3301 - Sobrinho do Meio - Nível 1
idades = [int(k) for k in input().split()]

for i, n in enumerate(idades):
    if n is not max(idades) and n is not min(idades):
        match i:
            case 0:
                resposta = "huguinho"
            case 1:
                resposta = "zezinho"
            case 2:
                resposta = "luisinho"
        break
print(resposta)
