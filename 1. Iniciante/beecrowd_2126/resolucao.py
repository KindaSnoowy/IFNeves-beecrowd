# Questão 2126 - Procurando Subsequências - Nível 2
def valores_subsequencia(n1,n2):
    texto = ''
    for p in range(len(n2) - 1, -1, -1):
        texto += n2[p]
        if n1 in texto[::-1]: break
    quantidade_subsequencia = 0
    while True:
        if n1 not in n2: break
        posicao_inicial = n2.index(n1)
        for i in range(posicao_inicial,len(n2)):
            if n2[i] == n1[len(n1) - 1]:
                n2 = n2[i+1:]
                quantidade_subsequencia += 1
                break
    return quantidade_subsequencia, p+1

                
        
def find_subsequencia(n1,n2):
    if n1 not in n2: return 'Nao existe subsequencia', None
    else: return valores_subsequencia(n1,n2)
            
i = 1
while True:
    try:
        numero_1 = input()
        numero_2 = input()
        quantidade , posicao = find_subsequencia(numero_1, numero_2)
        if posicao == None:
          resposta = quantidade
        else:
          resposta = f'''Qtd.Subsequencias: {quantidade}
Pos: {posicao}'''
        print(f'''Caso #{i}:
{resposta}''')
        print()
        i += 1
    except EOFError:
        break
