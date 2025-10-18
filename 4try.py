#Crie uma função chamada dividir(a, b) que: Retorne o resultado de a / b Use
#try...except para evitar erro de divisão por zero Retorne uma mensagem de
#erro se isso acontecer

def dividir(number1, number2):
    resposta = number1/number2
    return print(f"Resultado: {resposta:.2}")
while True:
    try:
        number1 = int(input("Digite o número 1: "))
        if number1 == 0000:
            break
        number2 = int(input("Digite o número 2: "))

        resultado = dividir(number1,number2)
    except ValueError:
        print("Só pode ter números")
    except ZeroDivisionError:
        print("Não se pode dividir por 0")
