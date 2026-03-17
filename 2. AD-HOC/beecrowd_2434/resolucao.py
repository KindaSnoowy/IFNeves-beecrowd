# Questão 2434 - Saldo do Vovô - Nível 1
dias, saldo = map(int, input().split())
movimentacoes = [saldo]
for dia in range(0, dias):
    movimentacao = int(input())
    saldo += movimentacao
    movimentacoes.append(saldo)
print(min(movimentacoes))
