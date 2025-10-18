def desconto(preco):
    return preco * 0.10

preco = float(input("digite o preço: "))

adicionar_desconto = desconto(preco)

print(adicionar_desconto)