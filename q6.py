#Crie uma função que receba o preço de um produto:
#adicione 15% de imposto. Retorne o valor final com imposto.

def imposto_calculo(preco):
    preco_final = preco * 1.15
    return preco_final

preco = float(input("Digite o preço do produto: "))

resultado = imposto_calculo(preco)

print(f"O valor final é {resultado:.2f}")