# Questão 1030 - A Lenda de Flavious Josephus - Nível 4
from collections import deque

def josephus(array : list[int],k : int):
    dih = deque(array)
    while len(dih) > 1:
        dih.rotate(1-k)
        dih.popleft()
    return dih.popleft()

# eu perdi a paciencia pra fazer essa merda em c++
# linguagem fudida do caralho
casos_teste = int(input())
for i in range(1,casos_teste + 1):
    pessoas,tamanho_salto = map(int,input().split())
    print(f"Case {i}: {josephus([i for i in range(1,pessoas+1)],tamanho_salto)}")
    

