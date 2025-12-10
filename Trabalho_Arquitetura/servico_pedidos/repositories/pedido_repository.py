from database.database import DatabaseSingleton
from models.pedido import Pedido

class PedidoRepository:
    def __init__(self):
        self.db = DatabaseSingleton().get_connection()

    def salvar(self, pedido):
        cursor = self.db.cursor()
        cursor.execute("INSERT INTO pedidos (produto_id, quantidade) VALUES (?, ?)", 
                    (pedido.produto_id, pedido.quantidade))
        self.db.commit()
        pedido.id = cursor.lastrowid
        return pedido
    
    def listar_todos(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM pedidos")
        rows = cursor.fetchall()
        return [Pedido(*row) for row in rows]