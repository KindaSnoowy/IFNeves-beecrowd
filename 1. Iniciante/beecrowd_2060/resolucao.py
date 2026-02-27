# Questão 2060 - Desafio de Bino - Nível 1
valores = {2: 0,
           3: 0,
           4: 0,
           5: 0}
tamanho_lista = int(input()) 
lista = [int(k) for k in input().split()]

for numero in lista:
    for i in range(2,6):
        if numero % i == 0:
            valores[i] += 1
print(f'''{valores[2]} Multiplo(s) de 2
{valores[3]} Multiplo(s) de 3
{valores[4]} Multiplo(s) de 4
{valores[5]} Multiplo(s) de 5''')
