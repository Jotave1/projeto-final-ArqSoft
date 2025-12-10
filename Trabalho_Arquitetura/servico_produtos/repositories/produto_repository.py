from database.database import DatabaseSingleton
from models.produto import Produto

class ProdutoRepository:
    def __init__(self):
        self.db = DatabaseSingleton().get_connection()

    def buscar_todos(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM produtos")
        rows = cursor.fetchall()
        return [Produto(*row) for row in rows]

    def buscar_por_id(self, id):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM produtos WHERE id = ?", (id,))
        row = cursor.fetchone()
        if row:
            return Produto(*row)
        return None

    def atualizar_quantidade(self, id, nova_quantidade):
        cursor = self.db.cursor()
        cursor.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (nova_quantidade, id))
        self.db.commit()