#primeira questão 1

def login(email, senha):
    
    if email !=  "admin" and senha == "admin":
        print("Email errado")
    elif email == "admin" and senha != "admin":
        print("senha errada")
    elif email != "admin" and senha != "admin":
        print("Email e senha errados!")
    elif email == "admin" and senha == "admin":
        print("Logado")



email = input("Digite o seu email: ")
senha = input("Digite a sua senha: ")
verificar = login(email, senha)


#PERGUNTAR DEPOIS

# def login(email, senha):
 #   email == "admin" and senha == "admin"

 #   match (email, senha):
  #      case(True, True):
  #          return "logado"
  #      case(True, False):
  #          return "Senha errada"
  #      case(False, True):
  #          return "Email Errado"
  #      case(False, False):
 #           return "Negado"
        
#email = input("Digite o seu email: ")
#senha = input("Digite a sua senha: ")

#print(login(email, senha))
