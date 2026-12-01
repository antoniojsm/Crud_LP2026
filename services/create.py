from db.database import execSQL

def cadastrar(prod:dict):
    # comando sql novo registro
    # nome, fabricante, estoque, valor
    sql = f"""
        INSERT INTO produtos (nome, fabricante, estoque, valor) VALUES ('{prod["nome"]}', '{prod["fabricante"]}', {prod["estoque"]}, {prod["valor"]})
    """
    execSQL(sql)