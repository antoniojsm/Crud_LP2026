def menu(titulo:str, descricao:str):
    tamanho = 100
    centro = int((tamanho-len(titulo))/2)
    print(f"{"="*tamanho}\n{" "*centro}{titulo}\n{"="*tamanho}")

    print(f"\n{descricao}\n") if descricao != "" else ""