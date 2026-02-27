# Questão 1541 - Construindo Casas - Nível 2
import math


while True:
    try:
        altura , largura , espaco_permitido = map(int,input().split())
        tamanho_lado = (altura * largura * 100) / espaco_permitido
        print(int(tamanho_lado ** (1/2)))
    except:
        break
# Essa eu precisei pesquisar
