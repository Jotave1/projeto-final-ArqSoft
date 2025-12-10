from repositories.produto_repository import ProdutoRepository

class ProdutoService:
    def __init__(self):
        self.repository = ProdutoRepository()

    def listar_produtos(self):
        # Regra de negócio simples: retornar lista convertida para dicionário
        produtos = self.repository.buscar_todos()
        return [p.to_dict() for p in produtos]

    def atualizar_estoque(self, produto_id, quantidade_comprada):
        produto = self.repository.buscar_por_id(produto_id)
        
        if not produto:
            return {"erro": "Produto não encontrado"}, 404
        
        if produto.quantidade < quantidade_comprada:
            return {"erro": "Estoque insuficiente"}, 400
            
        nova_qtd = produto.quantidade - quantidade_comprada
        self.repository.atualizar_quantidade(produto_id, nova_qtd)
        return {"mensagem": "Estoque atualizado com sucesso"}, 200