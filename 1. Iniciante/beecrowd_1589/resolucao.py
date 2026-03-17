# Questão 1589 - Bob Conduite - Nível 1
caso_teste = int(input())
while caso_teste > 0:
    cabo_raio1 , cabo_raio2 = map(int,input().split())
    print(cabo_raio1 + cabo_raio2)
    caso_teste -= 1
