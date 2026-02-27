# Questão 1048 - Aumento de Salário - Nível 2
salario = float(input())

if salario <= 400:
  nsalario = salario + (salario * (15/100))
  reajuste = nsalario - salario
  percentual = "15 %"
elif 800 >= salario > 400:
  nsalario = salario + (salario * (12/100))
  reajuste = nsalario - salario
  percentual = "12 %"
elif 1200 >= salario > 800:
  nsalario = salario + (salario * (10/100))
  reajuste = nsalario - salario
  percentual = "10 %"
elif 2000 >= salario > 1200:
  nsalario = salario + (salario * (7/100))
  reajuste = nsalario - salario
  percentual = "7 %"
else:
  nsalario = salario + (salario * (4/100))
  reajuste = nsalario - salario
  percentual = "4 %"
print(f'''Novo salario: {nsalario:.2f}
Reajuste ganho: {reajuste:.2f}
Em percentual: {percentual}''')
