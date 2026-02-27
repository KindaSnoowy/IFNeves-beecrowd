# Questão 2486 - C Mais ou Menos? - Nível 3
alimentos_vitamina_c = {
  'suco de laranja': 120,
  'morango fresco': 85,
  'mamao': 85,
  'goiaba vermelha': 70,
  'manga': 56,
  'laranja': 50,
  'brocolis': 34
}
quantidade_diaria = range(110,131)
while True:
  testes = int(input())
  if testes == 0: break
  vitamina_c_total = 0
  for teste in range(testes):
    informacoes = input().split()
    quantidade = int(informacoes[0])
    alimento = ' '.join(informacoes[1:])
    vitamina_c_total += alimentos_vitamina_c[alimento] * quantidade
    
    
  if vitamina_c_total in quantidade_diaria:
    resposta = str(vitamina_c_total)
  elif vitamina_c_total < 110:
    resposta = f'Mais {110 - vitamina_c_total}'
  else:
    resposta = f'Menos {vitamina_c_total - 130}'
  
  print(resposta + ' mg')
  
    
