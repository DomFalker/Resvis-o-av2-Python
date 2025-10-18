from q3main import preco_acao

def calculo_da_bolsa(preco_acao):
    match(preco_acao):
        case p if preco_acao >= 159.99:
            return "Esta ação está muito cara! Cuidado!" 
        case p2 if preco_acao <=159.99:
            return "Esta ação está barata"