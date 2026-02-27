# Questão 2162 - Picos e Vales - Nível 4
quantidade_montanhas = int(input())
alturas = [int(k) for k in input().split()]
resposta = 0
if alturas[0] > alturas[1]:
    switch = 0
elif alturas[0] < alturas[1]:
    switch = 1
else:
    switch = -1
    

for i in range(0, quantidade_montanhas - 1):
    if switch == 0 and alturas[i] > alturas[i+1]:
        switch += 1
    elif switch == 1 and alturas[i] < alturas[i+1]:
        switch -= 1
    else:
        resposta = 0
        break
    resposta = 1
print(resposta)
