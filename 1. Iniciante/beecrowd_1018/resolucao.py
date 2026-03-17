# Questão 1018 - Cédulas - Nível 4
valor = int(input())
cedulas = [100,50,20,10,5,2,1]

print(valor)
for cedula in cedulas:
    quantidade = valor // cedula
    print(f'{quantidade} nota(s) de R$ {cedula},00')
    valor %= cedula 
# Reescrevi esse código pq o antigo era uma bosta
# e parecia que eu tava programando em Java 


