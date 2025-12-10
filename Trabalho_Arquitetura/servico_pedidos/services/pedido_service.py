import requests
from repositories.pedido_repository import PedidoRepository
from models.pedido import Pedido

class PedidoService:
    def __init__(self):
        self.repository = PedidoRepository()

    def criar_pedido(self, produto_id, quantidade):
        # 1. COMUNICAÇÃO SÍNCRONA: Tenta baixar o estoque no outro serviço
        # URL do Serviço de Produtos (Porta 5001)
        url = f"http://127.0.0.1:5001/produtos/{produto_id}/reduzir"
        payload = {"quantidade": quantidade}

        try:
            response = requests.post(url, json=payload)
        except requests.exceptions.ConnectionError:
            return {"erro": "Serviço de Produtos indisponível"}, 503

        # 2. Verifica a resposta do outro serviço
        if response.status_code == 200:
            # Se deu certo lá, salva o pedido aqui
            novo_pedido = Pedido(None, produto_id, quantidade)
            pedido_salvo = self.repository.salvar(novo_pedido)
            return pedido_salvo.to_dict(), 201
        else:
            # Se deu erro lá (ex: sem estoque), repassa o erro
            return response.json(), response.status_code

    def listar_pedidos(self):
        pedidos = self.repository.listar_todos()
        return [p.to_dict() for p in pedidos], 200