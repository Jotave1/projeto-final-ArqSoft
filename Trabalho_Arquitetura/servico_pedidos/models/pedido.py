class Pedido:
    def __init__(self, id, produto_id, quantidade):
        self.id = id
        self.produto_id = produto_id
        self.quantidade = quantidade

    def to_dict(self):
        return {
            "id": self.id,
            "produto_id": self.produto_id,
            "quantidade": self.quantidade
        }