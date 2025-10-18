# Crie um código que possa gerar dois tipos de erro diferentes (ex: ValueError
# e ZeroDivisionError) e trate cada um de forma separada.
while True: 
    try:
        number1 = int(input("Digite o numero 1 : "))
        if number1 == 0000: 
            break
        number2 = int(input("Digite o numero 2 :"))

        resposta = number1 / number2

        print(f"O resultado final é {resposta:.2}")

    except ValueError:
        print("Somente números")

    except ZeroDivisionError:
        print("Não se pode dividir por zero")