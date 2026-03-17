# Questão 2756 - Saída 10 - Nível 1
def desenhar_losango():
    for passo in range(0, 9):
        resposta = ""
        match passo:
            case 0 | 8:
                resposta += " " * 7 + "A"
            case 1 | 7:
                resposta += " " * 6 + "B" + " " + "B"
            case 2 | 6:
                resposta += " " * 5 + "C" + " " * 3 + "C"
            case 3 | 5:
                resposta += " " * 4 + "D" + " " * 5 + "D"
            case 4:
                resposta += " " * 3 + "E" + " " * 7 + "E"
        print(resposta)


desenhar_losango()

