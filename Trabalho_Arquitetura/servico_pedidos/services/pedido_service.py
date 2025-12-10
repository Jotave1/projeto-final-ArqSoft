from repositories.pedido_repository import PedidoRepository
from clients.produto_client import ProdutoClient
from models.pedido import Pedido

class PedidoService:
    # APLICAÇÃO DE SOLID (DIP - Dependency Inversion Principle):
    # As dependências (repository e client) são injetadas, permitindo testes e flexibilidade.
    # Definimos valores padrão para manter a facilidade de uso na aplicação real.
    def __init__(self, repository=None, client=None):
        self.repository = repository or PedidoRepository()
        self.client = client or ProdutoClient()

    def criar_pedido(self, produto_id, quantidade):
        # 1. VALIDAÇÃO DE DADOS (Regra de Negócio)
        # O Service deve impedir dados inválidos antes de processar
        if quantidade <= 0:
            return {"erro": "A quantidade deve ser maior que zero."}, 400

        # 2. COMUNICAÇÃO COM OUTRO SERVIÇO
        # Delegamos a chamada HTTP para a camada de Client
        response = self.client.baixar_estoque(produto_id, quantidade)

        # Tratamento de erro de conexão
        if response is None:
            return {"erro": "Serviço de Produtos indisponível ou inoperante."}, 503

        # 3. VERIFICAÇÃO DA RESPOSTA DO ESTOQUE
        if response.status_code == 200:
            # Sucesso lá (estoque baixado) -> Salva o pedido aqui
            novo_pedido = Pedido(None, produto_id, quantidade)
            pedido_salvo = self.repository.salvar(novo_pedido)
            return pedido_salvo.to_dict(), 201
        else:
            # Erro lá (ex: estoque insuficiente, produto não encontrado)
            # Repassa a mensagem de erro original do serviço de produtos
            return response.json(), response.status_code

    def listar_pedidos(self):
        pedidos = self.repository.listar_todos()
        return [p.to_dict() for p in pedidos], 200