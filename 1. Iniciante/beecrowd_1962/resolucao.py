# Questão 1962 - Há Muito, Muito Tempo Atrás - Nível 2
testes = int(input())
while testes > 0:
    ano = int(input())
    if ano >= 2015:
        epoca = ano - 2014
        texto = 'A.C.'
    else:
        epoca = 2015 - ano 
        texto = 'D.C.'
    print(f'{epoca} {texto}')
    testes -= 1
