# Questão 1929 - Triângulo - Nível 3
def verificar_triangulo(valores):
    j = 0
    k = 1
    l = 2
    for i in range(0,4):
        if i == 1: l += 1
        if i == 2: k += 1
        if i == 3: j += 1
        
        a, b, c = valores[j], valores[k], valores[l]
        
        if (a < b + c) and (b < a + c) and (c < a + b):
            return 'S'
    return 'N'



tamanhos = list(map(int, input().split()))
print(verificar_triangulo(tamanhos))
