# Questão 1865 - Mjölnir - Nível 1
teste = int(input())
while teste > 0:
    nome , forca = input().split()
    print('Y' if nome == 'Thor' and int(forca) > 0
          else 'N')
    teste -=1
