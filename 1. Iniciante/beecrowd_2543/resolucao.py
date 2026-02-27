# Questão 2543 - Jogatina UFPR - Nível 1
while True:
    try:
        gameplay_counterstrike = 0
        gameplays, registro_mestre = input().split()
        
        for gameplay in range(int(gameplays)):
            registro, tipo_gameplay = input().split()
            if registro == registro_mestre and tipo_gameplay == '0':
                gameplay_counterstrike += 1
                
        print(gameplay_counterstrike)
    except EOFError:
        break 
