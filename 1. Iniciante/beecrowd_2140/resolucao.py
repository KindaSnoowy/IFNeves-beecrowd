# Questão 2140 - Duas Notas - Nível 2
while True:
    notas = [100,50,20,10,5,2]
    uso = 0
    valor_compra, valor_pago = map(int, input().split())
    if valor_compra == valor_pago == 0: break
    devendo = abs(valor_compra - valor_pago)
    for nota in notas:
      if uso == 2: break
      if devendo // nota != 0:
        devendo -= nota
        uso += 1
    print('possible' if devendo == 0 and uso == 2 else 'impossible')
               
