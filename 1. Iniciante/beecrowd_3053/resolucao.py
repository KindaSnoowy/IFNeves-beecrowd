# Questão 3053 - Jogo Dos Copos - Nível 4
copos = {'A': False,
         'B': False,
         'C': False}
movimentos = int(input())
moeda_copo = input()
copos[moeda_copo] = True
for movimento in range(0,movimentos):
    tipo_movimento = int(input())
    match tipo_movimento:
        case 1 if copos['A'] == True or copos['B'] == True:
            if copos['A'] == True: 
                copos['B'] = True
                copos['A'] = False
            else:
                copos['A'] = True
                copos['B'] = False
        case 2 if copos['B'] == True or copos['C'] == True:
            if copos['B'] == True: 
                copos['C'] = True
                copos['B'] = False
            else:
                copos['B'] = True
                copos['C'] = False
            
        case 3 if copos['C'] == True or copos['A'] == True:
            if copos['C'] == True: 
                copos['A'] = True
                copos['C'] = False
            else:
                copos['C'] = True
                copos['A'] = False
        case _: 
            pass
for copo,moeda in copos.items():
    if moeda == True:
        print(copo)

