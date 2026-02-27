# Questão 1040 - Média 3 - Nível 5
a , b , c , d = map(float , input().split())
media = (a * 2 + b * 3 + c * 4 + d) / 10
print(f"Media: {media:.1f}")
if 6.9 > media >= 5:
  print("Aluno em exame.")
  notaexame = float(input())
  print(f"Nota do exame: {notaexame:.1f}")
  mediafinal = (media + notaexame) / 2
  if mediafinal >= 5:
    print(f'''Aluno aprovado.
Media final: {mediafinal:.1f}''')
  else:
    print("Aluno reprovado.")
elif media >= 7:
  print("Aluno aprovado.")
else: 
  print("Aluno reprovado.")
