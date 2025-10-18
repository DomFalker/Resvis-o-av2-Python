#Peça ao usuário para digitar um número. Use try ... except para tratar a
#exceção caso ele digite algo que não seja número (ex: texto).
while True:
    try:
        number = int(input("Digite o número: "))
        if number == 0000:
            break
    except ValueError:
        print("somente números")