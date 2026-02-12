import json

ARQUIVO_JSON = "banco_de_dados.json"

banco_de_dados = []

def carregar_banco():
    global banco_de_dados
    try:
        with open(ARQUIVO_JSON, "r") as f:
            banco_de_dados = json.load(f)
    except FileNotFoundError: 
        banco_de_dados = []     

def salvar_banco():
    with open(ARQUIVO_JSON, "w") as f:
        json.dump(banco_de_dados, f, indent=4)

def cadastrar_Pessoas():
    print("\n Cadastro de Pessoas \n")
    while True:
        nome = input("Digite o nome Completo da pessoa: ").strip()
        if not nome:
            print("Nome não pode ser vazio.")
            continue
        
        if any(p["nome"].lower() == nome.lower() for p in banco_de_dados):
            print("Pessoa com este nome já cadastrada!")
            continue
        break

    while True:
        try:
            idade = int(input("Digite a idade da pessoa: "))
            if idade < 0 or idade > 120:
                print("Idade inválida. Por favor, digite uma idade válida.")
                continue
            break
        except ValueError as e:
            print(f"Idade inválida {e}. Digite um valor numérico.")

    while True:
        cpf = input("Digite o CPF da pessoa: ").strip()
        if len(cpf) != 11 or not cpf.isdigit():
            print("CPF inválido. Digite 11 números.")
            continue
        
        if any(p["cpf"] == cpf for p in banco_de_dados):
            print("CPF já cadastrado!")
            continue
        break

    while True:
        try:
            email = input("Digite o email para cadastro: ").strip()
            if email.count('@') != 1:
                raise ValueError("Email deve conter exatamente um '@'.")
            if not (email.endswith('.com') or email.endswith('.gov')):
                raise ValueError("Email deve terminar com '.com' ou '.gov'.")
            
            if any(p["email"].lower() == email.lower() for p in banco_de_dados):
                raise ValueError("Email já cadastrado!")
            
            break
        except ValueError as e:
            print(f"Email inválido: {e}")
            
    pessoa = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf,
        "email": email
    }

    banco_de_dados.append(pessoa)
    salvar_banco()
    print(f"\n✓ {nome} cadastrado com sucesso!")

def Procurar_Pessoa():
    print("\n Procurar Pessoa \n")
    nome_busca = input("Digite o nome Completo da pessoa que deseja procurar: ").strip()
   
    encontrado = False
    for p in banco_de_dados:
        if p["nome"].lower() == nome_busca.lower():
            print(f"\nPessoa encontrada:\n Nome: {p['nome']}\n Idade: {p['idade']}\n CPF: {p['cpf']}\n Email: {p['email']}")
            encontrado = True
            break
    if not encontrado:
        print("Pessoa não encontrada no banco de dados.")    

def listar_Pessoas():
    print("\n Listar Pessoas Cadastradas \n")
    if not banco_de_dados:
        print("Nenhuma pessoa cadastrada.")
        return
    for i, pessoa in enumerate(banco_de_dados, 1):
        print(f"{i}. {pessoa['nome']}")
    print(f"\nTotal: {len(banco_de_dados)} pessoa(s)")

def menu():
    while True:
        print("\n" + "="*40)
        print("     SISTEMA DE CADASTRO DE PESSOAS")
        print("="*40)
        opcao = input("\n 1 - Cadastrar Pessoa\n 2 - Procurar Pessoa\n 3 - Listar Pessoas\n 4 - Sair\n\n Digite a opção desejada: ")
        
        match opcao:
            case "1":
                cadastrar_Pessoas()
            case "2":
                Procurar_Pessoa()
            case "3":
                listar_Pessoas()
            case "4":
                salvar_banco() 
                print("\nSaindo do programa. Até logo!")
                break 
            case _:
                print("\n✗ Opção inválida. Tente novamente.")

# Inicia o programa
carregar_banco()
menu()