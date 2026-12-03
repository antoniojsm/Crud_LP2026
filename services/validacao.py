def valid_int(descricao:str):
    while True:
        inp = input(descricao)
        
        try:
            valor = int(inp)

            if valor > 0:
                result = valor
                break
            else:
                print("\n[ERRO] Insira um valor positivo")

        except ValueError:
            print("\n[ERRO] Insira um valor valido!")

    return result

def valid_float(descricao:str):
    while True:
        inp = input(descricao)
        
        try:
            valor = float(inp.replace(",", "."))
            if valor >= 0:
                result = valor
                break
            else:
                print("\n[ERRO] Insira um valor positivo")
        except ValueError:
            print("\n[ERRO] Insira um valor valido positivo!")
    
    return result

def valid_str_vazia(descricao:str):
    while True:
        entrada = input(descricao)

        if not entrada.strip():
            print("\n[ERRO] Insira um valor valido!")
        else:
            break
    
    return entrada
