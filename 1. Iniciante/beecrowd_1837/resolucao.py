# Questão 1837 - Prefácio - Nível 7
numerador , denominador = map(int,input().split())
if denominador < 0:
    quociente = numerador // abs(denominador)
    quociente *= -1
else:
    quociente = numerador // denominador
resto = numerador % abs(denominador)
print(quociente,resto)
