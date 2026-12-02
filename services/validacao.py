def valid_int(descricao:str):
    while True:
        inp = input(descricao)
        
        try:
            result = int(inp)
            break
        except ValueError:
            print("\n[ERRO] Insira um valor valido!")

    return result

def valid_float(descricao:str):
    while True:
        inp = input(descricao)
        
        try:
            result = float(inp.replace(",", "."))
            break
        except ValueError:
            print("\n[ERRO] Insira um valor valido!")
    
    return result

def valid_str_vazia(descricao:str):
    while True:
        entrada = input(descricao)

        if not entrada.strip():
            print("\n[ERRO] Insira um valor valido!")
        else:
            break
    
    return entrada
