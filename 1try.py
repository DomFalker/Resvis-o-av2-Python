#Peça ao usuário dois números e mostre o resultado da divisão. Use try ...
#except para tratar o caso em que o usuário digite zero no divisor.
while True:
    numero1 = int(input("Digite 1 numero: "))
    if numero1 == 9999:
           break
    numero2 = int(input("Digite 2 numero: "))


    try:   
            resultado = numero1 / numero2
            print(f"Resultado final é {resultado:.2}")

    except ZeroDivisionError:
            print("Não se pode dividir por zero")

    