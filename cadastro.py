import json

ARQUIVO = "usuarios.json"

def carregar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def salvar():
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)

usuarios = carregar()

def cadastrar():
    print("Realização de cadastro")
    nome=input("Digite o seu nome: ").strip().lower()
    if nome in usuarios:
        print("Esse nome já existe!")
        return
    idade=int(input("Digite sua idade: "))
    email=input("Digite seu e-mail: ").strip()
    if not nome or not idade or not email:
        print("Preencha todos os campos!")
    elif idade <=0:
        print("Idade inválida!")
    else:
        print("Cadastro realizado com sucesso!")
        usuarios[nome]={"nome":nome, "idade":idade, "email":email}
        salvar()

def listar():
    for nome,dados in usuarios.items():
        print(nome, dados ["idade"], dados ["email"])

def pesquisar():
    busca=input("Digite o nome que deseja buscar: ").strip()
    if busca in usuarios:
        busca=usuarios[busca]
        print("Nome: ", busca["nome"])
        print("Idade: ", busca["idade"])
        print("Email: ", busca["email"])
    else:
        print("Usuário não encontrado!")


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