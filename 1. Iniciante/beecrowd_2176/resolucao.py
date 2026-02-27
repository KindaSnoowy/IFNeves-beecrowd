# Questão 2176 - Paridade - Nível 1
def bits_pares(binario):
    i = 0
    for _ in range(0,len(binario)):
        if binario[_] == "1":
            i += 1
    if i % 2 == 0:
        return True
    else:
        return False
    

binario = input()
if bits_pares(binario):
    binario += '0'
else:
    binario += '1'
    
print(binario)
    
