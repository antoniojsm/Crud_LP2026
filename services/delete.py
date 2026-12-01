from db.database import execSQL

def delete(prod_id:int):
    # conexão com o banco de dados
    sql = f"""
        DELETE FROM produtos WHERE id = {prod_id}
    """
    execSQL(sql)