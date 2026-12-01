from db.database import initDatabase
from services.create import cadastrar
from services.read import displayProd, displayID
from services.delete import delete 
from services.update import update
from util.exibicao import menu
from util.limpar import limpa

# Exibição de menu no terminal
def inicio():
    menu("Controle de Estoque", "")
    print(f"\n[1] Cadastrar\n[2] Atualizar produto\n[3] Exibir produto\n[4] Excluir produto\n[5] Encerrar")

initDatabase() #inicialização do banco de dados

while True:
    limpa()
    inicio() #chamada do menu

    #validação do input do usuario
    while True:
        print("[Insira uma opção numerica]")
        opc = int(input("\nInsira uma opção > "))

        if 1 <= opc <= 5:
            break
        else:
            print("[ERRO] Insira uma opção valida!")

    match(opc):
        case 1: # cadastrar
            limpa()
            menu("Cadastrar produto", "Cadastre produtos no sistema, todos os campos são obrigatorios!")

            produto = {"nome": str, "fabricante": str, "estoque": int, "valor": float}

            # passa pelos itens para realizar o input com tipo correto
            for chave, tipo in produto.items():
                if tipo is float:
                    while(True):
                        entrada = input("Insira o valor: ")

                        try:
                            produto[chave] = float(entrada.replace(",", "."))
                            break
                        except ValueError:
                            print(">> [ERRO] Insira um valor valido!")

                elif tipo is int:
                    while(True):                        
                        entrada = input("Quant. Estoque > ")
                        try:
                            produto[chave] = int(entrada)
                            break
                        except ValueError:
                            print(">> [ERRO] Insira um valor valido!")

                else:
                    while(True):
                        produto[chave] = input(f"Insira o {chave} > ")

                        if produto[chave] != "":
                            break
                        else:
                            print(">> [ERRO] Insira um valor valido!")

            cadastrar(produto)       

        case 2: # Atualizar produto
            limpa()
            menu("Atualizar produtos", "")

            displayProd() # mostra lista de itens cadastrados

            update_id = int(input("\nInsira o ID do produto > "))

            #dicionario que recebe os dados
            prod_info = {"nome": "", "fabricante": "", "estoque": "", "valor": ""}

            #Se estiver vazio o valor se mantém o valor antigo
            print("\nAlterar Registro\n>> Caso não deseje alterar algum valor\n já registrado deixe o campo [VAZIO]\n")

            print(f"|   Produto Selecionado   |\n")
            print(displayID(update_id), "\n")

            #solicita infomações que desejam ser alterada ao dicionario
            prod_info["nome"] = input("Nome > ")
            prod_info["fabricante"] = input("Fabricante > ")

            while True:
                prod_info["estoque"] = input("Estoque > ")
                try:
                    if prod_info["estoque"] == "":
                        break
                    prod_info["estoque"] = int(prod_info["estoque"])
                    break
                except ValueError:
                    print("[ERRO] Insira um número inteiro!")

            while True:
                prod_info["valor"] = input("Valor > ")
                if prod_info["valor"] == "":
                    break
                try:
                    prod_info["valor"] = float(prod_info["valor"].replace(",", "."))
                    break
                except ValueError:
                    print("[ERRO] Insira um número inteiro!")

            update(update_id, prod_info)
            print("\n>> Produto atualizado com sucesso!")

        case 3: # Exibir produto
            limpa()
            menu("Listagem de Produtos", "")

            displayProd() # mostra lista de itens cadastrados

            while True:
                continuar = input("\nDigite [s] para continuar > ")

                if continuar.lower() == "s":
                    break

        case 4: # Excluir produto
            limpa()
            menu("Excluir produtos", "")

            displayProd() # mostra lista de itens cadastrados

            prod_id = int(input("\nInsira o ID do produto a ser excluido > "))
            delete(prod_id) #Chama a função delete() para excluir o produto com o ID informado
            
        case 5:
            print(">> Programa encerrado!")
            break
