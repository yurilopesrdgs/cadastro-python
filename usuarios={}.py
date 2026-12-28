usuarios={}

def cadastrar():
    print("Realização de cadastro")
    nome=input("Digite o seu nome: ").strip()
    idade=int(input("Digite sua idade: "))
    email=input("Digite seu e-mail: ").strip()
    if not nome or not idade or not email:
        print("Preencha todos os campos!")
    elif idade <=0:
        print("Idade inválida!")
    else:
        print("Cadastro realizado com sucesso!")
        usuarios[nome]={"idade":idade, "email":email}

def listar():
    for nome,dados in usuarios.items():
        print(nome, dados ["idade"], dados ["email"])

def pesquisar():
    busca=input("Digite o nome que deseja buscar: ").strip()
    if busca in usuarios:
        busca=usuarios[busca]
        print("Idade: ", busca["idade"])
        print("Email: ", busca["email"])


while True:
    print("1-Cadastrar")
    print("2-Listar")
    print("3-Pesquisar")

    op=input("Digite a opção: ").strip()
    if op=="1":
        cadastrar()
    elif op=="2":
        listar()
    elif op=="3":
        pesquisar()
    elif op=="4":
        print("Saindo...")
        break
    else:
        print("Opção Inválida!")