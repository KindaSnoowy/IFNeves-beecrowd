# Questão 1009 - Salário com Bônus - Nível 2
nome = str(input())
salarioFixo = float(input())
vendasTotais = float(input())
receber = salarioFixo + (vendasTotais * 0.15)
print(f"TOTAL = R$ {receber:.2f}")
