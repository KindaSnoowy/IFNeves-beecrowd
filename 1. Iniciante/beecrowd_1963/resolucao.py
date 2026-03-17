# Questão 1963 - O Filme - Nível 2
def diferenca_valor_porcentual(valor_antigo,valor_novo):
    diferenca = (valor_novo * 100) / valor_antigo 
    return diferenca - 100 

x, y = map(float, input().split())
print(f'{diferenca_valor_porcentual(x, y):.2f}%')
