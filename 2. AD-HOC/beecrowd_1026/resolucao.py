while True:
    try:
        numero1, numero2 = map(int, input().split())
        print(numero1 ^ numero2)
    except EOFError:
        break

