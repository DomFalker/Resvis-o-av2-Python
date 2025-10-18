#Crie uma função que:
#receba peso e altura, calcule o IMC e retorne o valor. (peso/(altura**2))
#Depois, outra função deve classificar o IMC: Abaixo de 18.5 → “Abaixo do
#peso” Entre 18.5 e 24.9 → “Peso normal” 25 ou mais → “Acima do peso”

def calculo_imc(altura, peso):
    resposta = peso / (altura ** 2)
    return resposta

def teste(resposta):
    match resposta:
        case a if resposta < 18.5:
            print("abaixo do peso")
        case b if resposta >= 18.5 and resposta <= 24.9:
            print("peso normal")
        case c if resposta > 25:
            print("Acima do peso")

#Main

altura = float(input("Digite a sua altura: "))
peso = float(input("Digite o seu peso: ")) 

calculo1 = calculo_imc(altura, peso)
resultado = teste(calculo1)

