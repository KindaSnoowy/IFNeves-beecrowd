# Questão 1960 - Numeração Romana para Números de Página - Nível 2
romanos = {'M': 1000,
           'CM': 900,
           'D': 500,
           'CD': 400,
           'C': 100,
           'XC': 90,
           'L': 50,
           'XL': 40,
           'X': 10,
           'IX': 9,
           'V': 5,
           'IV': 4,
           'I': 1} 
numero = int(input())
resposta = ''
for romano in romanos:
    while numero // romanos[romano] != 0:
        numero -= romanos[romano]
        resposta += romano
print(resposta)
