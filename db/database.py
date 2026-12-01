import sqlite3

createTable = '''
    CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(50) NOT NULL,
    fabricante VARCHAR(25) NOT NULL,
    estoque INTEGER NOT NULL,
    valor DECIMAL(10, 2) NOT NULL
    )
'''

def execSQL(sql:str):
    conn = sqlite3.connect("db/database.db")
    cursor = conn.cursor()

    cursor.execute(sql)

    conn.commit()
    conn.close()

def initDatabase():
    try:
        # busca o arquivo da base de dados, se não existir será criado
        db = open("db/database.db", "x")
        db.close()

        execSQL(createTable)

        print("[Base de dados Criada no primeiro acesso!]")
    except FileExistsError:

        #Se o arquivo existe ele cria as tabelas
        print(">> Arquivo existe!")
        execSQL(createTable)
