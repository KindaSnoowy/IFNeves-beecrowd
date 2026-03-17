# Questão 1961 - Pula Sapo - Nível 2
altura_pulo , quantidade = map(int, input().split())
canos = list(map(int,input().split()))
resposta = 'YOU WIN'

for i in range(0,quantidade - 1):
    diferenca = canos[i] - canos[i+1]
    if abs(diferenca) > altura_pulo:
        resposta = 'GAME OVER'
        break

print(resposta)
# versão mais otimizada
# vou tentar otmimizar de verdade
