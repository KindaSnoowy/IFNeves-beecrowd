# Questão 1983 - O Escolhido - Nível 2
quantidade_alunos = int(input())
alunos_aprovados = {}
while quantidade_alunos > 0:
    codigo, nota = input().split()
    if float(nota) >= 8:
        alunos_aprovados[codigo] = float(nota)

    quantidade_alunos -= 1
if len(alunos_aprovados) != 0:
    print(max(alunos_aprovados))
else:
    print('Minimum note not reached')
