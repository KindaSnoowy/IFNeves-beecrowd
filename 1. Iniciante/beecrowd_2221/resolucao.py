# Questão 2221 - Batalha de Pomekons - Nível 2
def verificar_par(numero):
    if numero % 2 == 0:
        return 1
    else:
        return 0

instancias = int(input())
for _ in range(0,instancias):
    bonus = int(input())
    ataque_dabriel, defesa_dabriel, level_dabriel = map(int,input().split())
    ataque_guarte, defesa_guarte, level_guarte = map(int,input().split())
    
    valorgolpe_dabriel = (ataque_dabriel + defesa_dabriel) / 2 + (bonus * verificar_par(level_dabriel))
    valorgolpe_guarte = (ataque_guarte + defesa_guarte) / 2 + (bonus * verificar_par(level_guarte))
    
    if valorgolpe_dabriel > valorgolpe_guarte:
        resposta = "Dabriel"
    elif valorgolpe_dabriel < valorgolpe_guarte:
        resposta = "Guarte"
    else:
        resposta = "Empate"
    print(resposta)
    

