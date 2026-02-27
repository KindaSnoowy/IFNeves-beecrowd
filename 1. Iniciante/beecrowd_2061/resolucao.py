# Questão 2061 - As Abas de Péricles - Nível 1
abas, acoes = map(int,input().split())
for _ in range(0,acoes):
    acao = input()
    if acao == 'fechou': abas += 1
    else: abas -= 1
print(abas)
