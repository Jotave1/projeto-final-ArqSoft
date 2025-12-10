from flask import Blueprint, jsonify, request
from services.pedido_service import PedidoService

pedido_bp = Blueprint('pedido_bp', __name__)
service = PedidoService()

@pedido_bp.route('/pedidos', methods=['POST'])
def criar():
    dados = request.json
    produto_id = dados.get('produto_id')
    quantidade = dados.get('quantidade', 1)
    
    print(f"Processando novo pedido para Produto ID: {produto_id}...")
    
    resposta, status = service.criar_pedido(produto_id, quantidade)
    
    if status == 201:
        print("Pedido aprovado e salvo!")
    else:
        print(f"Falha no pedido: {resposta}")
        
    return jsonify(resposta), status

@pedido_bp.route('/pedidos', methods=['GET'])
def listar():
    resposta, status = service.listar_pedidos()
    return jsonify(resposta), status