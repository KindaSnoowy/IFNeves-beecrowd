# Questão 2388 - Tacógrafo - Nível 1
intervalo_tempo = int(input())
distancia = 0
for _ in range(0,intervalo_tempo):
    tempo , velocidade = map(int,input().split())
    distancia += (velocidade * tempo)
print(distancia)
