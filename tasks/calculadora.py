while(True):
    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    option = input("Digite o número da operação desejada: ")

    if option == "1":
        number1 = float(input("Digite o primeiro número: "))
        number2 = float(input("Digite o segundo número: "))
        print("Resultado:", number1 + number2)
    elif option == "2":
        number1 = float(input("Digite o primeiro número: "))
        number2 = float(input("Digite o segundo número: "))
        print("Resultado:", number1 - number2)
    elif option == "3":
        number1 = float(input("Digite o primeiro número: "))
        number2 = float(input("Digite o segundo número: "))
        print("Resultado:", number1 * number2)
    elif option == "4":
        number1 = float(input("Digite o primeiro número: "))
        number2 = float(input("Digite o segundo número: "))
        if number2 == 0:
            print("Erro! O divisor não pode ser igual a zero, tente novamente!")
        else: 
            print("Resultado:", number1 / number2)
    elif option == "5":
        exit = input("Digite [y] se desejar sair ou [n] para continuar utilizando a calculadora: ")
        if exit == "y":
            print("Até breve, você saiu da calculadora!")
            break
    else:
        print("A operação escolhida é inválida! Tente novamente!")