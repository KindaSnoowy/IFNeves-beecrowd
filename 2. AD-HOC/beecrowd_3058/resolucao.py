# Questão 3058 - Supermercado - Nível 1
quantidade_supermercados = int(input())

precos = []
for supermercado in range(0,quantidade_supermercados):
    bits, preco_grama = map(float,input().split())
    precos.append((1000 / preco_grama) * bits) 
print(f'{min(precos):.2f}')  
