# 4. Crie uma função que receba a idade de uma pessoa e retorne: "Maior de idade" se for 18 anos ou mais. "Menor de idade" caso contrário.

def verificacao_idade(idade):
    match idade:
        case idade if idade >= 18:
            return "Maior de Idade !"
        case idade if  idade < 18:
            return "Menor de Idade!"
        case idade if idade <= 0:
            return "Não existe idade 0 ou menor do que zero!"
            

while True:
    idade = int (input("Digite a sua idade: "))
          
    if idade == 9999:
        break

    resposta = verificacao_idade(idade) 

    print(resposta)
    