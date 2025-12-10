from flask import Blueprint, jsonify, request
from services.produto_service import ProdutoService

produto_bp = Blueprint('produto_bp', __name__)
service = ProdutoService()

@produto_bp.route('/produtos', methods=['GET'])
def listar():
    produtos = service.listar_produtos()
    return jsonify(produtos)

# Rota que será chamada pelo outro microsserviço (Pedidos)
@produto_bp.route('/produtos/<int:id>/reduzir', methods=['POST'])
def reduzir_estoque(id):
    dados = request.json
    quantidade = dados.get('quantidade', 1)
    
    # log visual
    print(f"Async/Sync: Recebi pedido para reduzir produto {id} em {quantidade} unidades.")
    
    resposta, status = service.atualizar_estoque(id, quantidade)
    
    if status == 200:
        print("Sucesso: Estoque atualizado.")
    else:
        print(f"Erro: {resposta.get('erro')}")

    return jsonify(resposta), status